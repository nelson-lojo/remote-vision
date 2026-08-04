#!/usr/bin/env python3
"""Inter-rater agreement on goal-presence.

Step 1: the two blind agent labelers of in-session-pair.md and the human
open-coding pass all judged the same 70 numbered lines with the same three
categories, so Cohen's kappa applies without reinterpretation.

Usage:
  python3 agreement.py            # step 1: pair, 70 lines, 3 raters
  python3 agreement.py --llm      # step 2: all 505 units, human vs LLM raters
"""
import json, re, sys, glob, pathlib
from collections import Counter
from itertools import combinations

CATS = ["goal", "nogoal", "cant"]


def norm(label):
    s = re.sub(r"[*`]", "", label).strip().lower()
    if "can't" in s or "cant" in s or "can not tell" in s:
        return "cant"
    if s.startswith("no goal") or s.startswith("nogoal") or s.startswith("no-goal"):
        return "nogoal"
    if s.startswith("goal"):
        return "goal"
    return None


def parse_agent(path):
    """Stage-1 table rows -> {line_no: category}. Column position varies by file."""
    out = {}
    for raw in pathlib.Path(path).read_text().splitlines():
        if not raw.startswith("|"):
            continue
        cells = [c.strip() for c in raw.strip().strip("|").split("|")]
        if len(cells) < 3 or not re.fullmatch(r"\d+", cells[0]):
            continue
        for c in cells[1:]:
            lab = norm(c)
            if lab:
                out[int(cells[0])] = lab
                break
    return out


def human(src):
    d = json.load(open("revisions/v1-open-coding/labels.json"))
    out = {}
    for u in d["units"]:
        if u["src"] == src and u["status"]:
            out[u["ord"]] = {"goal": "goal", "nogoal": "nogoal", "cant": "cant"}[u["status"]]
    return out


def kappa(a, b):
    """Cohen's kappa on paired category lists."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in CATS)
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def fleiss(cols):
    """Fleiss' kappa over k raters on the same items."""
    n_items = len(cols[0])
    k = len(cols)
    counts = [[sum(1 for c in cols if c[i] == cat) for cat in CATS] for i in range(n_items)]
    pbar = sum((sum(r[j] ** 2 for j in range(len(CATS))) - k) / (k * (k - 1))
               for r in counts) / n_items
    pj = [sum(r[j] for r in counts) / (n_items * k) for j in range(len(CATS))]
    pe = sum(p * p for p in pj)
    return (pbar - pe) / (1 - pe) if pe < 1 else float("nan")


def report(raters, items, title):
    print(f"\n## {title}\n")
    print(f"{len(items)} items · {len(raters)} raters · categories {CATS}\n")
    print(f"{'rater':22} " + " ".join(f"{c:>7}" for c in CATS) + "   density")
    cols = {}
    for name, m in raters.items():
        col = [m[i] for i in items]
        cols[name] = col
        c = Counter(col)
        print(f"{name:22} " + " ".join(f"{c[x]:>7}" for x in CATS) +
              f"   {100*c['goal']//len(col):>4}%")

    print(f"\n{'pair':34} {'raw':>7} {'kappa':>7}")
    for x, y in combinations(cols, 2):
        po, k = kappa(cols[x], cols[y])
        print(f"{x + ' vs ' + y:34} {po:>6.0%} {k:>7.3f}")
    if len(cols) > 2:
        print(f"\nFleiss' kappa, all {len(cols)} raters: {fleiss(list(cols.values())):.3f}")

    names = list(cols)
    pats = Counter()
    dis = []
    for pos, i in enumerate(items):
        vals = tuple(cols[n][pos] for n in names)
        if len(set(vals)) > 1:
            pats[vals] += 1
            dis.append((i, vals))
    print(f"\n{len(dis)} of {len(items)} items have at least one disagreement "
          f"({100*len(dis)//len(items)}%)")
    print("\nmost common patterns (" + " / ".join(names) + ")")
    for vals, c in pats.most_common(12):
        print(f"  {c:4d}  {' / '.join(vals)}")
    if len(dis) <= 40:
        print("\nitems")
        for i, vals in dis:
            print(f"  {i}: {' / '.join(vals)}")


if "--llm" in sys.argv:
    h = human_all = None
    d = json.load(open("revisions/v1-open-coding/labels.json"))
    h = {u["id"]: u["status"] for u in d["units"] if u["status"]}
    raters = {"human": h}

    def load(paths):
        m = {}
        for f in paths:
            for line in pathlib.Path(f).read_text().splitlines():
                parts = line.split("\t")
                if len(parts) >= 2 and (lab := norm(parts[1])):
                    m[parts[0]] = lab
        return m

    for f in sorted(glob.glob("llm-labels/presencev4/*.tsv")):
        stem = pathlib.Path(f).stem
        if stem == "units":
            continue
        raters[stem] = load([f])

    n_all = len(pathlib.Path("llm-labels/units.tsv").read_text().strip().split("\n"))
    for k, v in raters.items():
        if len(v) < n_all:
            print(f"note: {k} has {len(v)}/{n_all} — {n_all - len(v)} missing")
    if len(raters) < 2:
        sys.exit("no llm-labels/presencev4/*.tsv yet")
    items = sorted(set.intersection(*(set(m) for m in raters.values())))
    report(raters, items, "Step 2 — goal-presence, all units, human vs LLM raters")
else:
    raters = {"agent pair-A": parse_agent("corpus-raw/labels/pair-A.md"),
              "agent pair-B": parse_agent("corpus-raw/labels/pair-B.md"),
              "human": human("in-session-pair")}
    items = sorted(set.intersection(*(set(m) for m in raters.values())))
    missing = {k: sorted(set(range(1, 71)) - set(v)) for k, v in raters.items()}
    for k, v in missing.items():
        if v:
            print(f"note: {k} has no label for lines {v}")
    report(raters, items, "Step 1 — goal-presence on in-session-pair, 70 lines")
