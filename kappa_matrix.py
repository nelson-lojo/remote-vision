#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["seaborn>=0.13", "matplotlib>=3.8", "pandas>=2.0", "numpy>=1.26"]
# ///
"""Full pairwise Cohen's kappa across every party, as a heatmap.

The human is included as a column but is the codebook *author*, not a party — read
their row as "how close is this rater to the answer being checked", not as a vote.

  uv run kappa_matrix.py
"""
import json, pathlib, re

ASSETS = pathlib.Path("assets"); ASSETS.mkdir(exist_ok=True)
from collections import Counter
from itertools import combinations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

CATS = ["goal", "nogoal", "cant"]
# Ordered so family and tier form visible blocks.
ORDER = ["human",
         "gpt-5.5-low", "gpt-5.5-medium", "gpt-5.5-high", "gpt",
         "gpt-5.4-low", "gpt-5.4-medium", "gpt-5.4-high",
         "gpt-5.4-mini-low", "gpt-5.4-mini-medium", "gpt-5.4-mini-high",
         "gemini", "gemini-flash-high", "gemini-pro"]
BLOCKS = [1, 5, 8, 11]   # rule lines after human, 5.5, 5.4, mini


def norm(s):
    s = re.sub(r"[*`.\"']", "", s).strip().lower()
    if "can" in s and "tell" in s:
        return "cant"
    if s.startswith("no"):
        return "nogoal"
    if s.startswith("goal"):
        return "goal"
    return None


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in CATS)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


D = json.load(open("revisions/v1-open-coding/labels.json"))
U = {u["id"]: u for u in D["units"]}
valid = {u["id"] for u in D["units"] if len(u["lines"]) == 1 and u["status"]}

parties = {"human": {i: U[i]["status"] for i in valid}}
for r in ORDER[1:]:
    p = pathlib.Path(f"llm-labels/presencev4/{r}.tsv")
    m = {}
    for line in p.read_text().splitlines():
        q = line.split("\t")
        if len(q) >= 2 and (lab := norm(q[1])):
            m[q[0]] = lab
    parties[r] = m

items = sorted(valid.intersection(*(set(m) for m in parties.values())))
cols = {k: [v[i] for i in items] for k, v in parties.items()}

M = pd.DataFrame(np.nan, index=ORDER, columns=ORDER, dtype=float)
for a, b in combinations(ORDER, 2):
    k = kappa(cols[a], cols[b])
    M.loc[a, b] = M.loc[b, a] = k
for r in ORDER:
    M.loc[r, r] = 1.0
M.to_csv(ASSETS / "kappa-matrix.csv", float_format="%.4f")

mask = np.triu(np.ones_like(M, dtype=bool))          # keep the lower triangle
sns.set_theme(style="white")
fig, ax = plt.subplots(figsize=(11.5, 9.5))
sns.heatmap(M, mask=mask, annot=True, fmt=".2f", annot_kws={"size": 8},
            cmap="mako_r", vmin=0.0, vmax=1.0, square=True,
            linewidths=.5, linecolor="white",
            cbar_kws={"label": "Cohen's κ", "shrink": .6}, ax=ax)
for b in BLOCKS:
    ax.axhline(b, color="#c0392b", lw=1.4)
    ax.axvline(b, color="#c0392b", lw=1.4)
ax.set_title(f"Pairwise agreement on goal presence — {len(items)} entries, "
             f"round one\nred rules separate human / GPT-5.5 / GPT-5.4 / "
             f"GPT-5.4-mini / Gemini", fontsize=11, pad=14)
plt.xticks(rotation=45, ha="right", fontsize=9)
plt.yticks(rotation=0, fontsize=9)
plt.tight_layout()
plt.savefig(ASSETS / "kappa-matrix.png", dpi=170)

# summary that the picture is meant to show
def med(pairs):
    v = sorted(M.loc[a, b] for a, b in pairs)
    return v[len(v) // 2]

fam = lambda r: "gemini" if r.startswith("gemini") else "gpt"
raters = ORDER[1:]
print(f"{len(items)} entries, {len(raters)} raters + author\n")
print(f"median kappa, same family   : {med([(a,b) for a,b in combinations(raters,2) if fam(a)==fam(b)]):.3f}")
print(f"median kappa, cross family  : {med([(a,b) for a,b in combinations(raters,2) if fam(a)!=fam(b)]):.3f}")
print(f"median kappa vs the author  : {med([('human',r) for r in raters]):.3f}")
print(f"\nhighest pair : ", end="")
hi = max(((M.loc[a,b],a,b) for a,b in combinations(ORDER,2)))
lo = min(((M.loc[a,b],a,b) for a,b in combinations(ORDER,2)))
print(f"{hi[1]} / {hi[2]}  {hi[0]:.3f}")
print(f"lowest pair  : {lo[1]} / {lo[2]}  {lo[0]:.3f}")
print("\nwrote kappa-matrix.png and kappa-matrix.csv")
