#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Split the surface pass into surfaces, patterns and notes.

The curation UI had one field, so three different kinds of thing came back through
it. Keeping them mixed would put design commentary into a grammar as if it were a
phrase someone might say.

  SURFACE   a literal phrasing            "turn it up", "my blinds"
  PATTERN   a template with alternation   "{this|that} {guy|dude|man}"
  NOTE      commentary about the taxonomy "(inherit all the player mutation
            surfaces)" — not something anyone says

Patterns are expanded into surfaces where the alternation is closed. Where it ends
in "…" or names a class rather than listing it, the pattern is kept as a pattern —
guessing at the tail would invent vocabulary the coder did not supply.

  uv run clean_surfaces.py            # report
  uv run clean_surfaces.py --json     # local/surfaces-clean.json
"""
from __future__ import annotations

import itertools
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
RAW = json.loads((ROOT / "local" / "surfaces2.json").read_text())

# A note is prose about the taxonomy, not a phrasing. Two reliable tells: it opens
# with a parenthesis, or it contains a clause about how the classifier should work.
NOTE_RE = re.compile(r"^\(|\bclassifier\b|\binherit\b|\bapplies to\b|\byou'll probably\b",
                     re.I)
PATTERN_RE = re.compile(r"[{<]")
OPEN_TAIL = re.compile(r"\.\.\.|…|\betc\b|_")


def expand(p: str) -> list[str] | None:
    """{a|b} {c|d} -> four surfaces. None when the alternation is open-ended."""
    if OPEN_TAIL.search(p) or "<" in p:
        return None
    groups = re.findall(r"\{([^}]*)\}", p)
    if not groups:
        return None
    parts = re.split(r"\{[^}]*\}", p)
    outs = []
    for combo in itertools.product(*[g.split("|") for g in groups]):
        s = parts[0]
        for c, nxt in zip(combo, parts[1:]):
            s += c + nxt
        outs.append(" ".join(s.split()))
    return outs


clean, patterns, notes = {}, {}, {}
for leaf, v in RAW["leaves"].items():
    added = set(v.get("added") or [])
    surfaces, pats, nts = [], [], []
    for s in v["surfaces"]:
        # Split "surface (note)" BEFORE testing for a pure note, or a real surface
        # with commentary stapled on is discarded along with the commentary —
        # "an hour (but this applies to all scheduling)" lost "an hour" that way.
        m = re.match(r"^([^(]+?)\s*\((.+)\)$", s)
        if m and NOTE_RE.search("(" + m.group(2)):
            surfaces.append(m.group(1).strip())
            nts.append(m.group(2).strip())
        elif s in added and NOTE_RE.search(s):
            nts.append(s)
        elif PATTERN_RE.search(s):
            ex = expand(s)
            if ex:
                surfaces.extend(ex)
                pats.append({"pattern": s, "expanded": len(ex)})
            else:
                pats.append({"pattern": s, "expanded": 0})
        else:
            surfaces.append(s)
    seen, out = set(), []
    for s in surfaces:
        if s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
    clean[leaf] = {"surfaces": out, "seen": v.get("seen", False),
                   "dropped": v.get("dropped", [])}
    if pats:
        patterns[leaf] = pats
    if nts:
        notes[leaf] = nts

if "--json" in sys.argv:
    (ROOT / "local" / "surfaces-clean.json").write_text(json.dumps(
        {"meta": {"source": "local/surfaces2.json",
                  "note": "surfaces are literal phrasings only; patterns and notes "
                          "are separated so neither reaches a grammar as vocabulary"},
         "surfaces": clean, "patterns": patterns, "notes": notes}, indent=1) + "\n")
    print("wrote local/surfaces-clean.json")
    sys.exit()

n_s = sum(len(v["surfaces"]) for v in clean.values())
print(f"# {n_s} surfaces · {sum(len(v) for v in patterns.values())} patterns · "
      f"{sum(len(v) for v in notes.values())} notes\n")

print("## NOTES pulled out of the surface field\n")
for leaf, ns in notes.items():
    for n in ns:
        print(f"  [{leaf}]\n     {n}\n")

print("## PATTERNS\n")
for leaf, ps in patterns.items():
    for p in ps:
        state = (f"expanded to {p['expanded']}" if p["expanded"]
                 else "kept as a pattern — open-ended")
        print(f"  [{leaf}]  {p['pattern']}\n     {state}")
print()

thin = sorted((len(v["surfaces"]), l) for l, v in clean.items())
print("## thinnest leaves after cleaning\n")
for n, l in thin[:6]:
    print(f"  {n:>3}  {l}")
