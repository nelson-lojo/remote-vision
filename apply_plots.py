#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["seaborn>=0.13", "matplotlib>=3.8", "pandas>=2.0", "numpy>=1.26"]
# ///
"""Stage ⑨ plots: the pairwise triangle at two binnings, and the leaf confusion.

  uv run apply_plots.py
"""
import json, pathlib, re, sys

ASSETS = pathlib.Path("assets"); ASSETS.mkdir(exist_ok=True)
from collections import Counter
from itertools import combinations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ORDER = ["human v1", "human v3",
         "gpt-5.5-low", "gpt-5.5-medium", "gpt-5.5-high", "gpt",
         "gpt-5.4-low", "gpt-5.4-medium", "gpt-5.4-high",
         "gpt-5.4-mini-low", "gpt-5.4-mini-medium", "gpt-5.4-mini-high",
         "gemini", "gemini-flash-high", "gemini-pro"]
BLOCKS = [2, 6, 9, 12]
RATERS = ORDER[2:]

exec(pathlib.Path("consolidate.py").read_text().split("# --- machine-readable")[0])
CAT = {l["name"]: c["name"] for c in VERDICT["categories"] for l in c["leaves"]}
D = json.load(open("revisions/v1-open-coding/labels.json"))
U = {u["id"]: u for u in D["units"]}
valid = {u["id"] for u in D["units"] if len(u["lines"]) == 1 and u["status"]}


def kappa(a, b):
    cats = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


# Round three (codebook v2) is the current run; round two is archived. Both are read,
# and round two's labels are passed through RENAME so the two are comparable.
DIR3, DIR2 = "llm-labels/applyv2", "llm-labels/applyv1"


def loadrun(d, r):
    return {q[0]: rn(q[1]) for q in
            (l.split("\t") for l in pathlib.Path(f"{d}/{r}.tsv").read_text().splitlines())
            if len(q) >= 2}


A = {r: loadrun(DIR3, r) for r in RATERS}
A2 = {r: loadrun(DIR2, r) for r in RATERS}
items = sorted(valid.intersection(*(set(m) for m in A.values()),
                                  *(set(m) for m in A2.values())))

# the author's answer in the raters' vocabulary, at both label versions.
# v1 is the blind open-coding pass; v3 was formed while reading rater output, so
# its agreement is post-reconciliation and must be read as round two (revisions/README.md).
def author(u, v3):
    st, gs = (effective(u) if v3 else (u["status"], [rn(g) for g in u["goals"]]))
    return (gs[0] if st == "goal" and gs else
            "no goal" if st == "nogoal" else "can't tell")


HUM1 = {i: author(U[i], False) for i in items}
HUM3 = {i: author(U[i], True) for i in items}
A["human v1"], A["human v3"] = HUM1, HUM3
A2["human v1"], A2["human v3"] = HUM1, HUM3
HUM = HUM3

leaf = {r: [A[r][i] for i in items] for r in ORDER}
pres = {r: ["nogoal" if v == "no goal" else "cant" if v == "can't tell" else "goal"
            for v in leaf[r]] for r in ORDER}


def load8(r):
    """Stage ⑧ labels, binned to presence, so all three panels share a scale."""
    m = {}
    for l in pathlib.Path(f"llm-labels/presencev4/{r}.tsv").read_text().splitlines():
        q = l.split("\t")
        if len(q) >= 2:
            t = re.sub(r"[^a-z ]", "", q[1].lower())
            m[q[0]] = ("cant" if "can" in t and "tell" in t
                       else "nogoal" if t.startswith("no") else "goal")
    return m


def triangle(cols, ax, title, vmin=0.0, vmax=1.0):
    M = pd.DataFrame(np.nan, index=ORDER, columns=ORDER, dtype=float)
    for a, b in combinations(ORDER, 2):
        M.loc[a, b] = M.loc[b, a] = kappa(cols[a], cols[b])
    for r in ORDER:
        M.loc[r, r] = np.nan          # not measured; do not imply 1.0
    mask = np.triu(np.ones_like(M, dtype=bool))
    sns.heatmap(M, mask=mask, annot=True, fmt=".2f", annot_kws={"size": 7},
                cmap="mako_r", vmin=vmin, vmax=vmax, square=True, linewidths=.4,
                linecolor="white", cbar_kws={"label": "κ", "shrink": .5}, ax=ax)
    for b in BLOCKS:
        ax.axhline(b, color="#c0392b", lw=1.2)
        ax.axvline(b, color="#c0392b", lw=1.2)
    ax.set_title(title, fontsize=10, pad=8)
    ax.tick_params(labelsize=7)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.setp(ax.get_yticklabels(), rotation=0)
    return M


leaf2 = {r: [A2[r][i] for i in items] for r in ORDER}
S8 = {r: load8(r) for r in RATERS}
S8["human v1"] = {i: U[i]["status"] for i in items}
S8["human v3"] = {i: effective(U[i])[0] for i in items}
pres8 = {r: [S8[r][i] for i in items] for r in ORDER}

sns.set_theme(style="white")
fig, axes = plt.subplots(1, 3, figsize=(31, 9.5))
M2 = triangle(leaf2, axes[0], "round 2 leaf — codebook v1")
Ml = triangle(leaf, axes[1], "round 3 leaf — codebook v2 (8 conditions rewritten)")
Mp = triangle(pres, axes[2], "round 3 presence — same run, 3-way binning")
M8 = triangle(pres8, plt.figure(figsize=(11, 9)).add_subplot(111),
              "presence with no codebook (stage 8)")
plt.figure(fig.number)
plt.suptitle(f"κ on one 0–1 scale, {len(items)} entries. Left vs middle: rewriting eight "
             f"conditions. Two author rows — v1 blind, v3 after reading rater output.",
             fontsize=12)
plt.tight_layout()
plt.savefig(ASSETS / "kappa-apply.png", dpi=140)
M8.to_csv(ASSETS / "kappa-apply-presence8.csv", float_format="%.4f")
Ml.to_csv(ASSETS / "kappa-apply-leaf.csv", float_format="%.4f")
Mp.to_csv(ASSETS / "kappa-apply-presence.csv", float_format="%.4f")

# --- confusion at both label versions -----------------------------------------
def confusion(HM, ax, title):
    hn = Counter(HM[i] for i in items)
    rows = [l for l, n in hn.most_common() if n >= 12 and l in CAT]
    C = Counter()
    for i in items:
        if HM[i] in rows:
            for r in RATERS:
                C[(HM[i], A[r][i])] += 1
    colmass = Counter()
    for (h, g), n in C.items():
        colmass[g] += n
    cols = [g for g, n in colmass.most_common() if n >= 0.012 * sum(colmass.values())]
    Cm = pd.DataFrame(0.0, index=rows, columns=cols)
    for (h, g), n in C.items():
        if g in cols:
            Cm.loc[h, g] = n
    Cm = Cm.div(Cm.sum(axis=1), axis=0) * 100
    sns.heatmap(Cm, annot=True, fmt=".0f", annot_kws={"size": 7}, cmap="rocket_r",
                vmin=0, vmax=100, linewidths=.4, linecolor="white",
                cbar_kws={"label": "% of rater choices", "shrink": .6}, ax=ax)
    ax.set_ylabel("the author's leaf")
    ax.set_xlabel("what the 13 raters chose")
    ax.set_title(title, fontsize=10, pad=8)
    plt.setp(ax.get_xticklabels(), rotation=40, ha="right", fontsize=7)
    plt.setp(ax.get_yticklabels(), rotation=0, fontsize=7)
    return Cm


fig, axes = plt.subplots(2, 1, figsize=(14, 13))
C1 = confusion(HUM1, axes[0], "v1 labels — blind open coding")
C3 = confusion(HUM3, axes[1], "v2 labels — after reading rater output")
plt.suptitle("Leaves with n≥12, pooled over 13 raters. Diagonal is agreement.", fontsize=11)
plt.tight_layout()
plt.savefig(ASSETS / "confusion-apply.png", dpi=140)
C1.to_csv(ASSETS / "confusion-apply-v1.csv", float_format="%.1f")
C3.to_csv(ASSETS / "confusion-apply-v3.csv", float_format="%.1f")
Cm = C3

print(f"{len(items)} entries\n")
print(f"{'leaf':42}{'v1 diag':>9}{'v3 diag':>9}")
for l in C3.index:
    a = C1.loc[l, l] if l in C1.index and l in C1.columns else float('nan')
    b = C3.loc[l, l] if l in C3.columns else 0.0
    print(f"  {l:40}{a:>9.1f}{b:>9.1f}")
print("\nκ vs author, median across 13 raters:")
for nm, M in (("leaf", Ml), ("group", None), ("presence ⑨", Mp), ("presence ⑧", M8)):
    if M is None:
        continue
    for h in ("human v1", "human v3"):
        v = sorted(M.loc[h, r] for r in RATERS)
        print(f"  {nm:12} {h}: {v[6]:.3f}")
print("\nwrote kappa-apply.png, confusion-apply.png (+ csvs)")
