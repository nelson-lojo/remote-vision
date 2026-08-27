#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26"]
# ///
"""Audio description -> typed, timecoded event stream.

The event stream that `timeline nav` needs (timeline-sources.md). Two ideas do the
work, and neither needs a forced aligner or a diarizer.

──────────────────────────────────────────────────────────────────────────────
IDEA 1.  Word timestamps are FREE. Do not run MFA.

Parakeet is a Token-and-Duration Transducer: it predicts a duration jointly with
each token during decoding, so timing is a byproduct of the single ASR pass.
`parakeet_mlx.AlignedToken` already carries (text, start, duration, end,
confidence), grouped into `AlignedSentence`.

The in-house podcast pipeline (agentic-workflow/poc-apps/sts-service,
design/foundation-model/data-sources/podcast-pipeline.md step 5) follows Parakeet
with MFA — but that is to get *phone*-level alignment for TTS training. We need
word/line level. Skipping MFA removes the entire second pass.

──────────────────────────────────────────────────────────────────────────────
IDEA 2.  The primary audio track is the negative control.

An AD track is not narration — it is the WHOLE FILM MIX with narration ducked in.
Run ASR on it naively and you transcribe dialogue and description together with no
way to tell them apart. So separate them by difference, cheapest first:

  L0  transcript diff     ASR both tracks; spans in AD but not in primary are
                          narration. No DSP, no diarization, no model. Start here.
  L1  track subtraction   cross-correlate for the sample offset, subtract, ASR the
                          residual. Better when narration overlaps dialogue tails.
  L2  speaker embedding   the narrator is one voice across the whole film, so an
                          ECAPA/resemblyzer d-vector clusters it out. Only if L0/L1
                          leave ambiguity. (sts-service already does this at
                          curriculum step 6.)

──────────────────────────────────────────────────────────────────────────────
CAVEAT that limits resolution, and the fix.

A narration cue's timestamp is when the DESCRIPTION WAS SPOKEN, not when the event
happened. AD is written to fit the gaps between dialogue, so the narrator describes
an action a beat late (occasionally early). MAD's 4.1s mean grounded moment reflects
exactly this. Treat a narration span as an anchor with a few seconds of one-sided
uncertainty, and recover precision by snapping to the nearest preceding SHOT
BOUNDARY — we have TransNetV2 prior art on DEPRECATED/kolo-description.

    uv run ad_pipeline.py --primary a.wav --ad b.wav -o events.json
    uv run ad_pipeline.py --demo          # the diff logic on canned transcripts
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass, asdict, field

# ═══════════════════════════════════════════════════════════════════════════
# The output schema — one row per event, typed per timeline-sources.md
# ═══════════════════════════════════════════════════════════════════════════

@dataclass
class Event:
    kind: str              # dialogue | visual | sound | scene
    start: float
    end: float
    text: str
    confidence: float = 1.0
    source: str = ""       # which track/technique produced it
    words: list = field(default_factory=list)   # [(word, start, end)] — the resolution win

    @property
    def dur(self) -> float:
        return self.end - self.start


# ═══════════════════════════════════════════════════════════════════════════
# ASR — one pass, timestamps included
# ═══════════════════════════════════════════════════════════════════════════

_MODEL = "mlx-community/parakeet-tdt-0.6b-v2"   # same repo sts-service pins


def transcribe(path: str):
    """-> list[AlignedSentence]. Imported inside the function like sts-service does,
    so this file stays importable on a machine with no MLX."""
    from parakeet_mlx.utils import from_pretrained
    model = from_pretrained(_MODEL)
    return model.transcribe(path).sentences


def to_events(sentences, kind: str, source: str) -> list[Event]:
    return [Event(kind=kind, start=s.start, end=s.end, text=s.text.strip(),
                  confidence=s.confidence, source=source,
                  words=[(t.text, round(t.start, 3), round(t.end, 3))
                         for t in s.tokens])
            for s in sentences]


# ═══════════════════════════════════════════════════════════════════════════
# L0 — transcript diff. The primary track tells us what is NOT narration.
# ═══════════════════════════════════════════════════════════════════════════

def norm(t: str) -> str:
    return "".join(c for c in t.lower() if c.isalnum() or c == " ").strip()


def overlaps(a: Event, b: Event, pad: float) -> bool:
    return a.start < b.end + pad and b.start < a.end + pad


def diff_narration(ad: list[Event], primary: list[Event],
                   pad: float = 0.35, sim: float = 0.6) -> tuple[list[Event], list[Event]]:
    """Split the AD track's transcript into (narration, dialogue-echo).

    A cue is dialogue if some primary-track cue overlaps it in time AND shares
    enough words. Both tests are required: time alone misfires when narration sits
    in a dialogue tail, and text alone misfires on repeated lines.
    """
    narration, echo = [], []
    for cue in ad:
        words = set(norm(cue.text).split())
        hit = False
        for p in primary:
            if not overlaps(cue, p, pad):
                continue
            pw = set(norm(p.text).split())
            if not words or not pw:
                continue
            jacc = len(words & pw) / len(words | pw)
            contained = len(words & pw) / len(words)
            if jacc >= sim or contained >= 0.8:
                hit = True
                break
        (echo if hit else narration).append(cue)
    return narration, echo


# ═══════════════════════════════════════════════════════════════════════════
# L1 — track offset by cross-correlation, so subtraction is possible.
#      NOT the separation itself; this only finds the alignment.
# ═══════════════════════════════════════════════════════════════════════════

def track_offset(a, b, sr: int, max_shift_s: float = 5.0) -> float:
    """Sample offset of b relative to a, via FFT cross-correlation on an envelope.

    Envelope rather than raw samples because the two mixes differ in level and
    the narration itself is new signal — we only need coarse sync, and the envelope
    is robust to both.
    """
    import numpy as np
    env = lambda x: np.abs(x[: sr * 600]).astype(np.float32)   # first 10 min
    ea, eb = env(a), env(b)
    n = 1 << (max(len(ea), len(eb)) - 1).bit_length() + 1
    A = np.fft.rfft(ea - ea.mean(), n)
    B = np.fft.rfft(eb - eb.mean(), n)
    xc = np.fft.irfft(A * np.conj(B), n)
    lim = int(max_shift_s * sr)
    cand = np.concatenate([xc[:lim], xc[-lim:]])
    k = int(np.argmax(cand))
    lag = k if k < lim else k - 2 * lim
    return lag / sr


# ═══════════════════════════════════════════════════════════════════════════
# Snap to shot boundaries, recovering the precision the narration lag costs
# ═══════════════════════════════════════════════════════════════════════════

def snap_to_shots(events: list[Event], shots: list[float],
                  look_back: float = 6.0) -> list[Event]:
    """Attach the nearest shot boundary at or before each visual cue.

    Rationale in the header: the narrator speaks AFTER the thing happens, so the
    correct anchor is backwards, never forwards. `look_back` bounds how far.
    Recorded as a field, never used to overwrite `start` — the ASR time is real
    evidence and the snapped time is an inference.
    """
    for e in events:
        if e.kind != "visual":
            continue
        prior = [s for s in shots if e.start - look_back <= s <= e.start]
        e.__dict__["shot_anchor"] = max(prior) if prior else None
    return events


# ═══════════════════════════════════════════════════════════════════════════
# Demo — the diff logic on canned transcripts, so the idea is checkable with no
# audio, no model download, and no copyrighted material.
# ═══════════════════════════════════════════════════════════════════════════

DEMO_PRIMARY = [
    Event("dialogue", 10.0, 12.4, "Who plays the man in the grey coat?"),
    Event("dialogue", 13.0, 14.2, "Wilkins or Wilkinson, something."),
    Event("dialogue", 30.5, 32.0, "You said you'd be here at six."),
]
DEMO_AD = [
    Event("dialogue", 10.0, 12.4, "Who plays the man in the grey coat"),
    Event("dialogue", 13.0, 14.2, "Wilkins or Wilkinson something"),
    Event("dialogue", 16.5, 20.1, "He crosses the platform and picks up the envelope"),
    Event("dialogue", 30.4, 32.0, "You said you'd be here at six"),
    Event("dialogue", 33.0, 35.6, "She turns away, still holding the letter"),
]


def demo() -> None:
    narration, echo = diff_narration(DEMO_AD, DEMO_PRIMARY)
    for e in narration:
        e.kind, e.source = "visual", "ad-track/L0-diff"
    for e in echo:
        e.source = "primary"

    print("L0 transcript diff — AD track split against the primary track\n")
    for e in sorted(narration + echo, key=lambda x: x.start):
        tag = "VISUAL " if e.kind == "visual" else "dialogue"
        print(f"  {e.start:7.1f}–{e.end:5.1f}  {tag}  {e.text}")
    print(f"\n  {len(narration)} narration cues recovered, "
          f"{len(echo)} discarded as dialogue echo")

    shots = [15.9, 22.0, 29.8, 32.6]
    snap_to_shots(narration, shots)
    print("\nshot-boundary snap (narrator speaks after the event, so anchor backwards)\n")
    for e in narration:
        print(f"  spoken at {e.start:6.1f}   anchor "
              f"{e.__dict__.get('shot_anchor')}   {e.text[:52]}")
    print("\n`start` is never overwritten: ASR time is evidence, the anchor is an "
          "inference.")


# ═══════════════════════════════════════════════════════════════════════════

USAGE = """ad_pipeline.py — audio description -> typed timecoded event stream

  uv run ad_pipeline.py --demo                        diff logic, no audio needed
  uv run ad_pipeline.py --primary A --ad B [-o out.json]
  uv run ad_pipeline.py --offset  A B                 just report track sync

Word timestamps come from Parakeet TDT's own duration head — there is no
forced-alignment pass. See the module docstring for why, and for the narration-lag
caveat that bounds achievable resolution.
"""


def main() -> None:
    a = sys.argv
    if "--demo" in a:
        return demo()
    if "--primary" not in a or "--ad" not in a:
        return print(USAGE, end="")

    primary_path = a[a.index("--primary") + 1]
    ad_path = a[a.index("--ad") + 1]

    primary = to_events(transcribe(primary_path), "dialogue", "primary")
    ad_all = to_events(transcribe(ad_path), "dialogue", "ad-track")
    narration, echo = diff_narration(ad_all, primary)
    for e in narration:
        e.kind, e.source = "visual", "ad-track/L0-diff"

    events = sorted(primary + narration, key=lambda e: e.start)
    out = {"events": [asdict(e) for e in events],
           "counts": {"dialogue": len(primary), "visual": len(narration),
                      "discarded_echo": len(echo)},
           "provenance": {"asr": _MODEL, "word_timing": "parakeet-tdt duration head",
                          "separation": "L0 transcript diff vs primary track",
                          "forced_aligner": None}}
    if "-o" in a:
        open(a[a.index("-o") + 1], "w").write(json.dumps(out, indent=1))
        print(f"wrote {a[a.index('-o') + 1]}: {out['counts']}")
    else:
        print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
