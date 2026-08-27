#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx>=0.27"]
# ///
"""Pull the public AD annotations and build the timeline event stream.

THE FIND: MAD's annotations are NDA-gated, but AutoAD-Zero (Apache-2.0) publishes
`madeval_anno.csv` — the actual AD sentences WITH timestamps for MAD's 10-film eval
split. So the event stream `timeline nav` needs exists today, with no NDA, no audio,
and no ASR pass. `ad_pipeline.py` is for titles this does not cover.

Not everything published is usable:
  madeval_anno.csv  6,520 cues, 10 films, HAS the `sentence` text     <- what we want
  tvad_anno.csv     2,983 cues, 2 series, HAS `text`
  cmdad_anno.csv    7,316 cues, 98 films, NO text column — only num_words /
                    num_string. The timings are public; the descriptions are not.

WHERE THINGS LAND. AD sentences are copyrighted derivative text, so the rule from
DATA.md applies: text stays in `local/` (gitignored), and only the derived index —
counts, timing statistics, provenance — is committed. That keeps the repo publishable
without deciding anyone's licensing question for them.

    uv run fetch_ad.py              # fetch + build
    uv run fetch_ad.py --stats      # report on what is already local
"""
from __future__ import annotations

import csv
import io
import json
import pathlib
import statistics as st
import sys
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent
LOCAL = ROOT / "local" / "ad-corpora"          # gitignored: raw text lives here
EVENTS = ROOT / "local" / "events"             # gitignored: per-film event streams
INDEX = ROOT / "catalogue" / "ad-index.json"   # committed: derived, no text

BASE = ("https://raw.githubusercontent.com/Jyxarthur/AutoAD-Zero/main/"
        "resources/annotations")
FILES = {
    "madeval_anno.csv": {"text_col": "sentence", "has_text": True},
    "tvad_anno.csv":    {"text_col": "text",     "has_text": True},
    "cmdad_anno.csv":   {"text_col": None,       "has_text": False},
}


def fetch() -> None:
    import httpx
    LOCAL.mkdir(parents=True, exist_ok=True)
    with httpx.Client(follow_redirects=True, timeout=60) as c:
        for name in FILES:
            dest = LOCAL / name
            if dest.exists():
                print(f"  have  {name}  ({dest.stat().st_size:,} bytes)")
                continue
            r = c.get(f"{BASE}/{name}")
            r.raise_for_status()
            dest.write_bytes(r.content)
            print(f"  got   {name}  ({len(r.content):,} bytes)")


def rows(name: str) -> list[dict]:
    # errors="replace": these CSVs are not clean UTF-8 (a stray 0x80 in cmdad).
    txt = (LOCAL / name).read_text(encoding="utf-8", errors="replace")
    return list(csv.DictReader(io.StringIO(txt)))


def build_events() -> dict:
    """MAD-eval -> one event stream per film, in ad_pipeline.py's Event shape."""
    EVENTS.mkdir(parents=True, exist_ok=True)
    me = rows("madeval_anno.csv")
    by_film = defaultdict(list)
    for r in me:
        by_film[r["movie"]].append(r)

    index = {}
    for film, rs in sorted(by_film.items()):
        rs.sort(key=lambda r: float(r["start"]))
        evs = [{"kind": "visual", "start": float(r["start"]), "end": float(r["end"]),
                "text": r["sentence"], "source": "madeval/autoad-zero"} for r in rs]
        dur = float(rs[0]["movie_duration"])
        imdb = rs[0]["imdb"]
        (EVENTS / f"{film}.json").write_text(json.dumps(
            {"film": film, "imdb_id": imdb, "duration_s": dur,
             "note": "AD text — copyrighted derivative, keep out of git",
             "events": evs}, indent=1) + "\n")

        gaps = [evs[i + 1]["start"] - evs[i]["end"] for i in range(len(evs) - 1)]
        index[film] = {
            "imdb_id": imdb,
            "duration_s": round(dur, 1),
            "cues": len(evs),
            "cue_len_median_s": round(st.median(e["end"] - e["start"] for e in evs), 2),
            "gap_median_s": round(st.median(gaps), 2) if gaps else None,
            "words_median": round(st.median(len(e["text"].split()) for e in evs)),
            "coverage_pct": round(100 * sum(e["end"] - e["start"] for e in evs) / dur, 1),
            "first_cue_s": round(evs[0]["start"], 1),
            "last_cue_s": round(evs[-1]["end"], 1),
        }
    return index


def main() -> None:
    if "--stats" not in sys.argv:
        print("fetching AutoAD-Zero annotations (Apache-2.0)\n")
        fetch()

    print("\nbuilding event streams -> local/events/\n")
    index = build_events()

    print(f"{'film':40}{'cues':>6}{'min':>7}{'1 per':>8}{'cue':>7}{'cov%':>7}")
    for f, d in sorted(index.items(), key=lambda kv: -kv[1]["cues"]):
        print(f"  {f[:38]:38}{d['cues']:>6}{d['duration_s']/60:>7.0f}"
              f"{d['duration_s']/d['cues']:>8.1f}{d['cue_len_median_s']:>7.1f}"
              f"{d['coverage_pct']:>7.1f}")

    tot = sum(d["cues"] for d in index.values())
    INDEX.parent.mkdir(exist_ok=True)
    INDEX.write_text(json.dumps({
        "meta": {
            "what": "Derived index over the MAD-eval audio-description annotations. "
                    "Counts and timing statistics only — NO description text.",
            "why_no_text": "AD sentences are a copyrighted derivative work. Text stays "
                           "in local/ (gitignored) per DATA.md; this index is what is "
                           "safe to publish.",
            "source": "github.com/Jyxarthur/AutoAD-Zero (Apache-2.0), "
                      "resources/annotations/madeval_anno.csv",
            "upstream": "MAD (Soldan et al., CVPR 2022) — annotations themselves are "
                        "NDA-gated at github.com/Soldelli/MAD; this subset is not.",
            "retrieved": "2026-08-11",
            "films": len(index), "cues": tot,
            "also_available": {
                "tvad_anno.csv": "2,983 cues, 2 series, has text",
                "cmdad_anno.csv": "7,316 cues, 98 films, TIMINGS ONLY — no text column"},
            "caveat": "A cue's timestamp is when the description was SPOKEN, not when "
                      "the event happened; AD is written into dialogue gaps. Anchor "
                      "backwards to a shot boundary — see ad_pipeline.py.",
        },
        "films": index}, indent=1) + "\n")

    print(f"\n  {tot:,} cues across {len(index)} films")
    print(f"  text     -> local/events/*.json   (gitignored)")
    print(f"  index    -> {INDEX.relative_to(ROOT)}   (committed, no text)")

    on_netflix = {"3032_HOW_DO_YOU_KNOW", "1026_Legion"}
    print(f"\n  of these, on Netflix US today: "
          f"{', '.join(sorted(on_netflix & set(index)))}")


if __name__ == "__main__":
    main()
