#!/usr/bin/env python3
"""Round-one reconciliation on goal-presence.

Not a reliability verdict. Under the coding discipline this sits inside (see
methodology §3), round one produces an *agenda*: each party labels independently,
disagreements are discussed, everyone re-attempts, and agreement is recomputed. The
last table here is that agenda.

Scope: the 450 single-line entries. The 55 multi-line entries are void — the tagger
presented a whole exchange, so the human answered "is there a goal anywhere in this
block", which is a different question (llm-labels/void-multiturn.txt).

  python3 reconcile.py
  python3 reconcile.py --agenda 40      # longest disagreement list
"""
import json, pathlib, re, sys
from collections import Counter, defaultdict
from itertools import combinations

CATS = ["goal", "nogoal", "cant"]
RATERS = ["gpt-5.5-low", "gpt-5.5-medium", "gpt-5.5-high", "gpt",
          "gpt-5.4-low", "gpt-5.4-medium", "gpt-5.4-high",
          "gpt-5.4-mini-low", "gpt-5.4-mini-medium", "gpt-5.4-mini-high",
          "gemini", "gemini-flash-high", "gemini-pro"]
FAMILY = {r: ("gemini" if r.startswith("gemini") else "gpt") for r in RATERS}


def norm(s):
    s = re.sub(r"[*`.\"']", "", s).strip().lower()
    if "can" in s and "tell" in s:
        return "cant"
    if s.startswith("no"):
        return "nogoal"
    if s.startswith("goal"):
        return "goal"
    return None


def load(path):
    m = {}
    for line in pathlib.Path(path).read_text().splitlines():
        p = line.split("\t")
        if len(p) >= 2 and (lab := norm(p[1])):
            m[p[0]] = lab
    return m


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in CATS)
    return po, ((po - pe) / (1 - pe) if pe < 1 else float("nan"))


def fleiss(cols):
    n, k = len(cols[0]), len(cols)
    counts = [[sum(1 for c in cols if c[i] == cat) for cat in CATS] for i in range(n)]
    pbar = sum((sum(x * x for x in r) - k) / (k * (k - 1)) for r in counts) / n
    pj = [sum(r[j] for r in counts) / (n * k) for j in range(len(CATS))]
    pe = sum(p * p for p in pj)
    return (pbar - pe) / (1 - pe) if pe < 1 else float("nan")


D = json.load(open("revisions/v1-open-coding/labels.json"))
U = {u["id"]: u for u in D["units"]}
valid = {u["id"] for u in D["units"] if len(u["lines"]) == 1 and u["status"]}
human = {i: U[i]["status"] for i in valid}

cols = {}
missing = {}
for r in RATERS:
    p = pathlib.Path(f"llm-labels/presencev4/{r}.tsv")
    if not p.exists():
        continue
    m = load(p)
    cols[r] = m
    gaps = valid - set(m)
    if gaps:
        missing[r] = gaps

items = sorted(valid.intersection(*(set(m) for m in cols.values())))
print(f"# Round one — goal presence\n")
print(f"{len(valid)} valid entries · {len(cols)} raters · "
      f"{len(items)} answered by every rater")
if missing:
    for r, g in missing.items():
        print(f"  note: {r} did not answer {len(g)} "
              f"({', '.join(sorted(g)[:4])}{'…' if len(g) > 4 else ''})")
print()

dens = lambda m: 100 * sum(1 for i in items if m[i] == "goal") // len(items)
print(f"{'rater':22}{'goal':>6}{'no':>6}{'cant':>6}{'dens':>7}{'raw':>7}{'kappa':>8}")
c = Counter(human[i] for i in items)
print(f"{'human (author)':22}{c['goal']:>6}{c['nogoal']:>6}{c['cant']:>6}"
      f"{dens(human):>6}%")
for r in RATERS:
    if r not in cols:
        continue
    col = [cols[r][i] for i in items]
    cc = Counter(col)
    po, k = kappa([human[i] for i in items], col)
    print(f"{r:22}{cc['goal']:>6}{cc['nogoal']:>6}{cc['cant']:>6}"
          f"{dens(cols[r]):>6}%{po:>6.0%}{k:>8.3f}")

print(f"\nFleiss across the {len(cols)} raters (human excluded — the author is not a "
      f"party): {fleiss([[cols[r][i] for i in items] for r in cols]):.3f}")

print("\n## Within family vs across family\n")
for a, b in combinations(cols, 2):
    pass
same = [kappa([cols[a][i] for i in items], [cols[b][i] for i in items])[1]
        for a, b in combinations(cols, 2) if FAMILY[a] == FAMILY[b]]
diff = [kappa([cols[a][i] for i in items], [cols[b][i] for i in items])[1]
        for a, b in combinations(cols, 2) if FAMILY[a] != FAMILY[b]]
print(f"  same family  ({len(same):>2} pairs): median kappa {sorted(same)[len(same)//2]:.3f}")
print(f"  cross family ({len(diff):>2} pairs): median kappa {sorted(diff)[len(diff)//2]:.3f}")
print("  If same-family exceeds cross-family, shared priors are inflating agreement (E8)\n"
      "  and extra cells from one family buy little.")

print("\n## Per source\n")
src = {i: U[i]["src"] for i in items}
print(f"{'source':26}{'n':>4}{'human':>7}" + "".join(f"{r.split('-')[0][:6]:>8}" for r in
      ("gpt", "gemini")) + f"{'k(h,gpt)':>10}{'k(h,gem)':>10}")
for s in sorted(set(src.values())):
    ss = [i for i in items if src[i] == s]
    kg = kappa([human[i] for i in ss], [cols["gpt"][i] for i in ss])[1]
    km = kappa([human[i] for i in ss], [cols["gemini"][i] for i in ss])[1]
    d = lambda m: 100 * sum(1 for i in ss if m[i] == "goal") // len(ss)
    print(f"{s.replace('in-session-','').replace('unanchored-',''):26}{len(ss):>4}"
          f"{d(human):>6}%{d(cols['gpt']):>7}%{d(cols['gemini']):>7}%{kg:>10.2f}{km:>10.2f}")

print("\n## Agenda — where the parties split, most contested first\n")
print("Each row: how many raters said goal, what the human said, and the entry.\n"
      "These are the items to discuss before round two.\n")
rows = []
for i in items:
    votes = Counter(cols[r][i] for r in cols)
    n = len(cols)
    agree_with_human = votes[human[i]]
    rows.append((abs(agree_with_human - n / 2) if agree_with_human else -1,
                 agree_with_human, i, votes))
# most contested = closest to an even split
rows.sort(key=lambda t: (t[1] / len(cols), t[0]))
limit = int(sys.argv[sys.argv.index("--agenda") + 1]) if "--agenda" in sys.argv else 20
shown = 0
for _, agree, i, votes in rows:
    if agree == len(cols):
        continue
    u = U[i]
    print(f"  human {human[i]:6} · raters {votes['goal']}g/{votes['nogoal']}n/"
          f"{votes['cant']}? · {u['src']}:{u['ord']}")
    print(f"      {' / '.join(u['lines'])[:96]}"
          + (f"   [{'+'.join(u['goals'])}]" if u["goals"] else ""))
    shown += 1
    if shown >= limit:
        break
n_unanimous = sum(1 for _, a, _, _ in rows if a == len(cols))
print(f"\n  {n_unanimous}/{len(items)} entries: every rater agrees with the human.")
print(f"  {len(items) - n_unanimous} entries have at least one dissent.")
