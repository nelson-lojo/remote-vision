#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["seaborn>=0.13", "matplotlib>=3.8", "pandas>=2.0", "numpy>=1.26"]
# ///
"""Routing confusion over the FULL goal space. Goal discernment only.

Routing is one job: utterance -> goal. Not binding, not resolution, not acting —
those are a separate system. This scores only the leaf.

The matrix is deliberately asymmetric. **Rows** are the labels the generator built
(only the leaves it has grammars for); **columns** are the entire answer space the
router could have chosen — all 25 leaves plus `no goal`, `can't tell`, `none fit`,
plus a column for a reply that could not be parsed. Restricting the columns to the
rows would hide the interesting failure: choosing a leaf the fixture never generates.

    uv run routing_matrix.py                # every router in local/routed/
    uv run routing_matrix.py gpt-5.5-low
"""
from __future__ import annotations

import json
import pathlib
import sys
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ROOT = pathlib.Path(__file__).resolve().parent
CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
LEAVES = [l["name"] for l in CB["leaves"]]
CATEGORY = {l["name"]: l["category"] for l in CB["leaves"]}
ESCAPES = ["no goal", "can't tell", "none fit"]
UNPARSED = "(unparsed)"

# Column order: leaves grouped by the card-sort category, then the escapes. Grouping
# by category makes a near-miss inside a category visually distinct from one that
# jumps across the taxonomy.
ORDER = sorted(LEAVES, key=lambda l: (CATEGORY[l], l)) + ESCAPES + [UNPARSED]

fx = json.loads((ROOT / "local" / "fixture.json").read_text())
CASES = {c["id"]: c for c in fx["cases"]}


def load(name):
    p = ROOT / "local" / "routed" / f"{name}.jsonl"
    if not p.exists():
        sys.exit(f"no router decisions at {p.relative_to(ROOT)}.\n"
                 f"  routing costs API calls and its output is gitignored. To produce it:\n"
                 f"    python3 router.py {name}      # needs AZURE_OPENAI_API_KEY / GEMINI_API_KEY")
    return {r["id"]: (r.get("goal") or UNPARSED)
            for r in (json.loads(l) for l in p.read_text().splitlines())}


def matrix(routed):
    C = Counter()
    for cid, said in routed.items():
        c = CASES.get(cid)
        if not c:
            continue
        exp = c["goal"]
        C[(exp, said if said in ORDER else UNPARSED)] += 1
    rows = [r for r in ORDER if any(k[0] == r for k in C)]
    M = pd.DataFrame(0, index=rows, columns=ORDER, dtype=int)
    for (e, s), n in C.items():
        M.loc[e, s] += n
    return M


def show(name, M):
    n = int(M.values.sum())
    diag = int(sum(M.loc[r, r] for r in M.index if r in M.columns))
    print(f"\n## {name} — {diag}/{n} exact ({diag / n:.0%})\n")

    used = [c for c in M.columns if M[c].sum() > 0]
    w = max(len(r) for r in M.index) + 2
    print(" " * w + "".join(f"{c[:11]:>13}" for c in used))
    for r in M.index:
        cells = "".join(
            (f"{M.loc[r, c]:>13}" if M.loc[r, c] else f"{'·':>13}") for c in used)
        print(f"{r:{w}}{cells}")

    print("\n  off-diagonal, most common first:")
    off = Counter()
    for r in M.index:
        for c in M.columns:
            if r != c and M.loc[r, c]:
                off[(r, c)] += M.loc[r, c]
    for (r, c), k in off.most_common(10):
        same_cat = CATEGORY.get(r) == CATEGORY.get(c)
        tag = ("same category" if same_cat and c in CATEGORY
               else "ESCAPED" if c in ESCAPES
               else "unparsed" if c == UNPARSED else "ACROSS categories")
        print(f"    {k:>3}  {r}  ->  {c}   [{tag}]")

    # A leaf the fixture never generates but the router still reaches for is a
    # standing false-positive risk in production, invisible in a square matrix.
    phantom = [c for c in M.columns
               if c not in M.index and M[c].sum() and c not in ESCAPES + [UNPARSED]]
    if phantom:
        print("\n  leaves chosen but never generated (phantom draw):")
        for c in phantom:
            print(f"    {int(M[c].sum()):>3}  {c}")
    return diag / n


def main():
    names = sys.argv[1:] or sorted(
        p.stem for p in (ROOT / "local" / "routed").glob("*.jsonl"))
    names = [n for n in names if not n.startswith("-")]
    if not names:
        sys.exit("no routers found in local/routed/. Run `python3 router.py <name>` first;\n"
                 "  `python3 router.py` with no argument lists the available routers.")
    mats = {}
    print(f"# Routing confusion — goal discernment only, {len(CASES)} cases")
    print("  Routing is utterance -> goal. Binding, resolution and fulfilment are a")
    print("  separate system and are not scored here.")
    for n in names:
        M = matrix(load(n))
        mats[n] = M
        show(n, M)

    ASSETS = ROOT / "assets"
    ASSETS.mkdir(exist_ok=True)
    sns.set_theme(style="white")
    fig, axes = plt.subplots(1, len(mats), figsize=(11 * len(mats), 6.4),
                             squeeze=False)
    for ax, (n, M) in zip(axes[0], mats.items()):
        used = [c for c in M.columns if M[c].sum() > 0]
        P = M[used].div(M[used].sum(axis=1), axis=0) * 100
        sns.heatmap(P, annot=M[used], fmt="d", cmap="rocket_r", vmin=0, vmax=100,
                    linewidths=.4, linecolor="white", ax=ax,
                    cbar_kws={"label": "% of that row", "shrink": .6},
                    annot_kws={"size": 8})
        ax.set_title(f"{n} — {sum(M.loc[r, r] for r in M.index if r in M.columns)}"
                     f"/{int(M.values.sum())} exact", fontsize=10)
        ax.set_ylabel("generated label")
        ax.set_xlabel("what the router chose")
        plt.setp(ax.get_xticklabels(), rotation=40, ha="right", fontsize=8)
        plt.setp(ax.get_yticklabels(), rotation=0, fontsize=8)
        M.to_csv(ASSETS / f"routing-confusion-{n}.csv")
    plt.suptitle("Routing = goal discernment. Rows: labels the generator built. "
                 "Columns: the whole answer space.", fontsize=11)
    plt.tight_layout()
    plt.savefig(ASSETS / "routing-confusion.png", dpi=140)
    print(f"\nwrote assets/routing-confusion.png (+ per-router csvs)")


if __name__ == "__main__":
    main()
