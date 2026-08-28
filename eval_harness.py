#!/usr/bin/env python3
"""PROTOTYPE outcome-eval harness. Structure only — read it, don't trust it.

The shape being proposed, in one sentence:

    a CASE pins a goal and its bound parameters to a moment;
    the harness replays that moment, collects an OBSERVATION of the world;
    the CHECKER for that goal's class turns the observation into a VERDICT.

Three things are deliberately visible rather than hidden, because they are the
parts worth arguing about:

  1. The checker is looked up from the codebook (evalspec.py), never hand-wired
     per case. Add a leaf to the codebook and you get a checker slot, not a bug.
  2. Binding is a separate field from the condition. Every condition says "the
     DESIRED loudness"; the case has to say what "desired" was.
  3. A verdict is a four-way union, never a bool. "We could not tell" is a real
     outcome and must never be silently scored as a failure.

Three holes are deliberately left open and marked NOT BUILT:
  - cost of recovery (see evals.md — needs its own hand-assigned scale)
  - the real judge (stubbed; returns UNDECIDABLE rather than faking a pass)
  - segmentation (cases carry a pre-cut moment; see ACHIEVABLE.md)

    python3 eval_harness.py          # runs the fixture below
"""
from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Protocol

# The codebook says, per leaf, how its outcome is checked and what must be bound.
SPEC = json.loads(subprocess.run(["python3", "evalspec.py", "--json"],
                                 capture_output=True, text=True).stdout)


# ═══════════════════════════════════════════════════════════════════════════
# 1. WHAT AN EVAL CASE IS
# ═══════════════════════════════════════════════════════════════════════════

@dataclass
class Case:
    """One thing we expect the system to achieve, at one moment."""

    id: str
    utterance: str            # what the user said (the unit — see segmentation)
    context: list[str]        # the turns before it that the labeler could read
    goal: str                 # a leaf name from the locked codebook

    # What "the DESIRED x" in the condition binds to. Shape differs per checker;
    # the checker is the only thing that reads it.
    binding: dict

    # How long after the utterance the check is allowed to conclude. Absence and
    # scheduled goals need this; everything else concludes on the turn.
    window_s: float | None = None

    def condition(self) -> str:
        return SPEC[self.goal]["condition"]

    def checker(self) -> str:
        return SPEC[self.goal]["checker"]


# ═══════════════════════════════════════════════════════════════════════════
# 2. WHAT THE RUN GIVES BACK
# ═══════════════════════════════════════════════════════════════════════════

@dataclass
class Observation:
    """Everything the harness saw. Produced by replay, or by a live prod run.

    This is the seam with the product: swap how Observation gets filled and the
    checkers do not change.
    """

    player_before: dict = field(default_factory=dict)   # volume, subtitles, timecode…
    player_after: dict = field(default_factory=dict)
    external_before: dict = field(default_factory=dict)  # blinds, lights…
    external_after: dict = field(default_factory=dict)
    said: str = ""                                       # what Rumi said back
    speech_events: list[float] = field(default_factory=list)   # when Rumi spoke
    mutation_events: list[float] = field(default_factory=list)  # when the TV changed
    truncated: bool = False    # the window closed before the run finished


# ═══════════════════════════════════════════════════════════════════════════
# 3. VERDICTS  (never a bool)
# ═══════════════════════════════════════════════════════════════════════════

class V(Enum):
    MET = "met"
    UNMET = "unmet"
    UNDECIDABLE = "undecidable"   # we lacked the evidence — NOT a failure
    DEFERRED = "deferred"         # correct so far; window still open


@dataclass
class Verdict:
    v: V
    why: str
    case: str = ""


# ═══════════════════════════════════════════════════════════════════════════
# 4. THE FOUR CHECKERS
#    One per class in evals.md. Each takes (Case, Observation) -> Verdict.
# ═══════════════════════════════════════════════════════════════════════════

def assert_state(c: Case, o: Observation) -> Verdict:
    """📺 and external: did the named property reach the named value?

    binding = {"surface": "player"|"external", "prop": str, "want": value}
    """
    b = c.binding
    # A checker must never crash on a malformed binding. It is handed one whenever a
    # router emits something incomplete, which is normal, not exceptional.
    if not b.get("surface") or not b.get("prop"):
        return Verdict(V.UNDECIDABLE, "binding lacks surface/prop — nothing to check")
    before, after = ((o.player_before, o.player_after) if b["surface"] == "player"
                     else (o.external_before, o.external_after))

    if b["prop"] not in after:
        return Verdict(V.UNDECIDABLE, f"{b['prop']!r} not reported by the run")

    got = after[b["prop"]]
    want = b["want"]

    # Relative asks ("turn it up") bind to a direction, not a value.
    if isinstance(want, str) and want in ("increase", "decrease"):
        old = before.get(b["prop"])
        if old is None:
            return Verdict(V.UNDECIDABLE, f"no before-value for {b['prop']!r}")
        ok = got > old if want == "increase" else got < old
        return Verdict(V.MET if ok else V.UNMET, f"{b['prop']}: {old} -> {got} ({want})")

    tol = b.get("tolerance", 0)
    if isinstance(want, (int, float)):
        # `got` is whatever actually landed in the state, which is not guaranteed to
        # be the type the target is. Never arithmetic on an unchecked pair.
        if not isinstance(got, (int, float)):
            return Verdict(V.UNMET, f"{b['prop']}: state is {got!r}, "
                                    f"target is numeric {want!r}")
        ok = abs(got - want) <= tol
    else:
        ok = got == want
    return Verdict(V.MET if ok else V.UNMET, f"{b['prop']}: got {got!r}, want {want!r}")


def assert_absence(c: Case, o: Observation) -> Verdict:
    """`shut up` / `don't mutate tv`: did nothing happen, for long enough?

    binding = {"kind": "speech"|"mutation"}
    NOTE: window_s is the whole predicate and the codebook does not supply it.
    A case with no window_s is not a strict eval — it is a missing spec.
    """
    if c.window_s is None:
        return Verdict(V.UNDECIDABLE, "no duration bound; the condition omits it")

    events = o.speech_events if c.binding["kind"] == "speech" else o.mutation_events
    offenders = [t for t in events if 0 <= t <= c.window_s]
    if offenders:
        return Verdict(V.UNMET, f"{c.binding['kind']} at t={offenders[0]:.1f}s "
                                f"inside a {c.window_s:.0f}s window")
    if o.truncated:
        return Verdict(V.DEFERRED, f"quiet so far; window {c.window_s:.0f}s still open")
    return Verdict(V.MET, f"no {c.binding['kind']} for {c.window_s:.0f}s")


def judge_reference(c: Case, o: Observation, judge: "Judge") -> Verdict:
    """ℹ️ with a referent: is what Rumi said faithful to a known answer?

    binding = {"asked_for": str, "reference": str|None}

    `reference` may be machine-read (player info) or fixture-supplied. With no
    reference we cannot grade truth, only relevance — say so instead of guessing.
    """
    if not o.said.strip():
        return Verdict(V.UNMET, "Rumi said nothing")
    ref = c.binding.get("reference")
    if ref is None:
        return Verdict(V.UNDECIDABLE, "no reference answer supplied")
    return judge.ask(question=c.condition(), asked_for=c.binding["asked_for"],
                     reference=ref, reply=o.said)


def judge_sufficiency(c: Case, o: Observation, judge: "Judge") -> Verdict:
    """ℹ️ with no referent — the condition is a state of the user.

    Held closed on purpose. See evals.md: this class sits at a 43% labelling
    diagonal and the conditions are unbound, so a score here cannot be told apart
    from disagreement. Opening it before the conditions are rewritten manufactures
    numbers.
    """
    return Verdict(V.UNDECIDABLE,
                   "sufficiency class is not evaluable yet (condition unbound)")


# ═══════════════════════════════════════════════════════════════════════════
# 5. THE JUDGE SEAM
# ═══════════════════════════════════════════════════════════════════════════

class Judge(Protocol):
    def ask(self, question: str, asked_for: str, reference: str,
            reply: str) -> Verdict: ...


class StubJudge:
    """No API. Returns UNDECIDABLE so a prototype run never reads as a pass."""

    def ask(self, question, asked_for, reference, reply) -> Verdict:
        return Verdict(V.UNDECIDABLE, "stub judge — no model called")


# ═══════════════════════════════════════════════════════════════════════════
# 6. DISPATCH
# ═══════════════════════════════════════════════════════════════════════════

def run_case(c: Case, o: Observation, judge: Judge) -> Verdict:
    table: dict[str, Callable[[], Verdict]] = {
        "assert-state":      lambda: assert_state(c, o),
        "assert-absence":    lambda: assert_absence(c, o),
        "judge-reference":   lambda: judge_reference(c, o, judge),
        "judge-sufficiency": lambda: judge_sufficiency(c, o, judge),
    }
    v = table[c.checker()]()
    v.case = c.id
    return v


# ═══════════════════════════════════════════════════════════════════════════
# 7. SCORING  —  NOT BUILT
# ═══════════════════════════════════════════════════════════════════════════

def score(verdicts: list[Verdict]) -> dict:
    """Counts only.

    The metric we want is average recovery cost weighted by occurrence, and the
    cost term does not exist yet: it attaches to an (intended, delivered) pair, is
    asymmetric, and needs a hand-assigned scale finer than the 25 leaves (evals.md).
    Until then this reports tallies and refuses to produce a single number, because
    a single number here would be an invented weighting.

    UNDECIDABLE is reported separately and never folded into UNMET.
    """
    n = {v: sum(1 for x in verdicts if x.v is v) for v in V}
    decided = n[V.MET] + n[V.UNMET]
    return {**{v.value: n[v] for v in V},
            "decided": decided,
            "met_rate_of_decided": (n[V.MET] / decided) if decided else None,
            "coverage": decided / len(verdicts) if verdicts else 0.0}


# ═══════════════════════════════════════════════════════════════════════════
# 8. FIXTURE — one case per checker class, so the shape is visible
# ═══════════════════════════════════════════════════════════════════════════

FIXTURE: list[tuple[Case, Observation]] = [
    (Case(id="vol-relative",
          utterance="can you bump that up a bit",
          context=["I can barely hear them."],
          goal="adjust volume",
          binding={"surface": "player", "prop": "volume", "want": "increase"}),
     Observation(player_before={"volume": 12}, player_after={"volume": 18})),

    (Case(id="subs-lang",
          utterance="put the subtitles in spanish",
          context=[],
          goal="subtitles setting (player state edit)",
          binding={"surface": "player", "prop": "subtitles", "want": "es"}),
     Observation(player_before={"subtitles": "off"}, player_after={"subtitles": "en"})),

    (Case(id="quiet-scene",
          utterance="shh, not now",
          context=["This is the bit I wanted to see."],
          goal="shut up",
          binding={"kind": "speech"},
          window_s=30),
     Observation(speech_events=[4.2])),

    (Case(id="quiet-no-duration",
          utterance="be quiet",
          context=[],
          goal="shut up",
          binding={"kind": "speech"}),          # window_s omitted on purpose
     Observation(speech_events=[])),

    (Case(id="player-state",
          utterance="what language is this dub",
          context=[],
          goal="player info",
          binding={"asked_for": "dub language", "reference": "Italian"}),
     Observation(player_after={"dub": "it"}, said="This one's the Italian dub.")),

    (Case(id="why-did-she",
          utterance="why would she even do that",
          context=["She just walked out.", "After all that?"],
          goal="viewpoint query",
          binding={"asked_for": "an opinion on the character's choice"}),
     Observation(said="Hard to say — maybe she'd stopped believing him.")),
]


def main() -> None:
    judge = StubJudge()
    verdicts = [run_case(c, o, judge) for c, o in FIXTURE]

    print(f"{'case':22}{'checker':20}{'verdict':14}why")
    for (c, _), v in zip(FIXTURE, verdicts):
        print(f"{c.id:22}{c.checker():20}{v.v.value:14}{v.why}")

    s = score(verdicts)
    print(f"\nmet {s['met']}  unmet {s['unmet']}  undecidable {s['undecidable']}  "
          f"deferred {s['deferred']}")
    print(f"coverage (decided / total): {s['coverage']:.0%}")
    print(f"met rate, of decided only:  "
          f"{s['met_rate_of_decided']:.0%}" if s["met_rate_of_decided"] is not None
          else "met rate: n/a")
    print("\nNo single score is emitted — the cost term is NOT BUILT (evals.md).")


if __name__ == "__main__":
    main()
