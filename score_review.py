#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Score a blind router review against the generator's ground truth.

Two different things are being measured and they must not be pooled:

  GENERATOR VALIDITY   Where the human disagrees, the case is suspect — either the
                       utterance does not express the goal it was built from, or the
                       label is wrong. This is a bug list, not a human error rate.

  ROUTING DIFFICULTY   Where the human agrees, we learn the case is well-formed and
                       the label is recoverable, so a model that misses it is wrong
                       rather than unlucky. That is what makes this a usable eval.

The human is not being graded. The generator is.

    uv run score_review.py local/answers.json
    uv run score_review.py local/answers.json --disagreements
"""
from __future__ import annotations

import json
import pathlib
import sys
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent
KEYF = ROOT / "local" / "fixture-key.json"
CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
FACET = {l["name"]: ("tv" if l["tv"] else "info" if l["info"] else "neither")
         for l in CB["leaves"]}
ESCAPES = {"no goal", "can't tell", "none fit"}

ans_path = next((a for a in sys.argv[1:] if not a.startswith("-")), None)
if not ans_path:
    sys.exit(__doc__)

# Prefer a FROZEN key committed beside the answers. Scoring against a regenerated key
# silently measures the current generator against old answers — which is how rounds 1
# and 2 became unreproducible. A frozen key is the only honest denominator.
_m = re.search(r"-r(\d+)", ans_path) if (re := __import__("re")) else None
if _m:
    n_ans = len(json.loads(pathlib.Path(ans_path).read_text())["answers"])
    cand = [c for c in sorted((ROOT / "reviews" / "keys").glob(f"r{_m.group(1)}-*.json"))
            if f"-n{n_ans}-" in c.name]
    if len(cand) == 1:
        KEYF = cand[0]
        print(f"# key: {KEYF.relative_to(ROOT)} (frozen at build time)\n")
    elif len(cand) > 1:
        sys.exit(f"{len(cand)} frozen keys match round {_m.group(1)} at n={n_ans}:\n  "
                 + "\n  ".join(str(c.relative_to(ROOT)) for c in cand)
                 + "\nPass one explicitly; guessing would pick a denominator at random.")
    else:
        sys.exit(f"no frozen key for round {_m.group(1)} at n={n_ans}.\n"
                 f"  This round predates key freezing, so its reported numbers cannot be\n"
                 f"  reproduced — the generator changed on the strength of its own findings.\n"
                 f"  See RUNBOOK.md 'Score a completed review'. Findings: methodology.md §6.")

if not KEYF.exists():
    sys.exit(f"no answer key at {KEYF.relative_to(ROOT)}.\n"
             f"  A review is scored against the key of the fixture it was taken on, so\n"
             f"  rebuild that fixture and its key first:\n"
             f"    uv run generate.py --fixture --world local/events/1026_Legion.json\n"
             f"    uv run build_review.py\n"
             f"  Generation is deterministic, so the ids will line up with the answers.")
key = {k["id"]: k for k in json.loads(KEYF.read_text())["key"]}
answers = json.loads(pathlib.Path(ans_path).read_text())["answers"]

rows, contested = [], []
for a in answers:
    k = key.get(a["id"])
    if not k or not a["answer"]:
        continue
    r = {**k, "said": a["answer"], "unnatural": a["unnatural"],
         "ok": a["answer"] == k["expected"]}
    # A contested case has no known label. Scoring it would manufacture agreement
    # or disagreement that is not there — report the split instead.
    (contested if k["expected"] == "__contested__" else rows).append(r)

if not rows:
    sys.exit("no answered cases in that file")

n = len(rows)
unanswered = len(key) - n
print(f"# Blind router review — {n} answered"
      f"{f', {unanswered} skipped' if unanswered else ''}\n")

if contested:
    from collections import Counter as _C
    print(f"contested ({len(contested)}) — no known label, excluded from accuracy")
    for v, n in _C(r["said"] for r in contested).most_common():
        print(f"    {v:34}{n:>3}")
    print()

# ---- by group ---------------------------------------------------------------
print(f"{'group':14}{'n':>4}{'recovered':>11}{'flagged':>9}")
by = defaultdict(list)
for r in rows:
    by[r["group"]].append(r)
for g, rs in sorted(by.items()):
    ok = sum(r["ok"] for r in rs)
    fl = sum(r["unnatural"] for r in rs)
    print(f"{g:14}{len(rs):>4}{ok/len(rs):>10.0%}{fl:>9}")
ok_all = sum(r["ok"] for r in rows)
print(f"{'ALL':14}{n:>4}{ok_all/n:>10.0%}{sum(r['unnatural'] for r in rows):>9}")

# ---- what kind of disagreement ---------------------------------------------
# A wrong leaf inside the same facet is a much smaller problem than one that
# crosses it, because crossing changes the CHECKER (evals.md).
kinds = Counter()
for r in rows:
    if r["ok"]:
        kinds["exact"] += 1
    elif r["said"] in ESCAPES and r["expected"] not in ESCAPES:
        kinds[f"human escaped ({r['said']})"] += 1
    elif r["expected"] in ESCAPES and r["said"] not in ESCAPES:
        kinds["human found a goal where none was built"] += 1
    elif FACET.get(r["said"]) == FACET.get(r["expected"]):
        kinds["wrong leaf, same facet"] += 1
    else:
        kinds["wrong leaf, CROSSES facet"] += 1
print("\ndisagreement kinds")
for k, v in kinds.most_common():
    print(f"  {k:44}{v:>4}  {v/n:>5.0%}")

# ---- mutations implicated ---------------------------------------------------
mut_tot, mut_bad = Counter(), Counter()
for r in rows:
    for m in r["mutations"] or ["(none)"]:
        m = m.split(":")[0]
        mut_tot[m] += 1
        if not r["ok"]:
            mut_bad[m] += 1
print("\nmutations by miss rate (which transforms break the case)")
for m, t in mut_tot.most_common():
    print(f"  {m:22}{mut_bad[m]:>3}/{t:<4}{mut_bad[m]/t:>6.0%}")

# ---- seek ladder -----------------------------------------------------------
seeks = [r for r in rows if r["group"] == "seeks" and "level" in (r["diag"] or {})]
if seeks:
    print("\nseek compression ladder")
    for lv in sorted({r["diag"]["level"] for r in seeks}):
        rs = [r for r in seeks if r["diag"]["level"] == lv]
        print(f"  L{lv}  {sum(r['ok'] for r in rs)}/{len(rs)} recovered"
              f"   {sum(r['unnatural'] for r in rs)} flagged unnatural")

# ---- the actionable list ---------------------------------------------------
print("\n## Suspect cases — generator bugs, not human errors\n")
bad = [r for r in rows if not r["ok"] or r["unnatural"]]
show = "--disagreements" in sys.argv
for r in sorted(bad, key=lambda r: (r["group"], r["src_id"]))[: (999 if show else 15)]:
    why = []
    if not r["ok"]:
        why.append(f"expected {r['expected']!r}, human said {r['said']!r}")
    if r["unnatural"]:
        why.append("flagged unnatural")
    print(f"  [{r['group']}] {r['src_id']}  {'; '.join(why)}")
    if r["mutations"]:
        print(f"      mutations {'+'.join(r['mutations'])}")
if len(bad) > 15 and not show:
    print(f"  … {len(bad) - 15} more — pass --disagreements")
print(f"\n  {len(bad)}/{n} cases to look at. "
      f"Every one is a candidate fix in generate.py, not a scoring loss.")
