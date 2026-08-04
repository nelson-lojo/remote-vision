# Results

What was measured, and what came out. Method is in [`methodology.md`](methodology.md).
This document reports measurements; it does not interpret them.

Every figure below is regenerated from the committed data by
[`agreement.py`](agreement.py), [`reconcile.py`](reconcile.py),
[`apply_plots.py`](apply_plots.py) and [`kappa_matrix.py`](kappa_matrix.py). Nothing is
transcribed by hand.

**Read κ against two thresholds:** ~0.60 is the bar for usable agreement, and ~0.85 is
where you start suspecting two parties are not independent.

---

## What was run

| | |
|---|---|
| corpus | 505 synthetic units; **450** are single-line and carry the measurements |
| excluded | 55 multi-line entries — the coding tool presented a whole exchange, so the coder answered a different question ([`llm-labels/void-multiturn.txt`](llm-labels/void-multiturn.txt)) |
| author | one human coder, blind open coding, then two revision rounds |
| raters | 13 configurations: 2 model families × 3 sizes × 3 reasoning levels, plus one duplicate as a null control |
| calls | ~17,500, one per entry per rater per round; traces committed |

**Label versions.** v1 is the blind pass and is never edited. v2 is v1 plus 64 revisions
across three layers in [`revisions/`](revisions/). **v2 is not independent of the raters** —
45 of those revisions were made while reading rater output. Agreement against v2 is
post-reconciliation and is reported separately throughout.

**Codebook versions.** v1 came out of open coding and the card sort. v2
([`revisions/v5-codebook-lock/codebook.json`](revisions/v5-codebook-lock/codebook.json)) strikes one leaf, renames two for consistency, and
rewrites eight conditions. 25 leaves in 5 categories.

---

## 1. Two agent labelers on one file — free, from existing labels

The two blind agent labelers of `in-session-pair` and the human all judged the same 70
lines with the same three categories.

| pair | raw | κ |
|---|---|---|
| agent A vs agent B | 94% | **0.881** |
| agent A vs human | 64% | 0.372 |
| agent B vs human | 64% | 0.396 |

The agents agree with each other and not with the human. **This was an instrument defect,
not a judgment difference:** the coding tool stripped the inline addressee tags
(`(voice)` / `(each other)` / `(unclear)`) that the agents could see, so the two parties
were answering different questions. All 25 disagreements fell on non-`voice` lines. See
E11.

## 2. Goal presence, no codebook — 13 raters × 450

Raters got the definition and **not** the category list.

| | κ vs v1 labels | κ vs v2 labels |
|---|---|---|
| median across 13 raters | **0.532** | 0.609 |
| GPT family | 0.501 – 0.580 | |
| Gemini family | **0.399 – 0.429** | |

The family gap is ~0.15 and does not track capability: `gemini-flash-high` and
`gemini-pro` sit at the same level as `gemini` at its default.

## 3. Applicability, codebook handed over — round 2, codebook v1

Same 450 entries, one call each. Answer set: the leaves plus `no goal`, `can't tell`, and
`none fit`.

| binning | κ vs v1 | κ vs v2 |
|---|---|---|
| leaf | **0.525** (0.485 – 0.571) | 0.630 |
| presence, rebinned from the same run | **0.562** | — |

**`none fit`: 4.2%** of all choices. Coverage is not the problem.

**The Gemini gap closes when the codebook is supplied.** Presence κ for the three Gemini
cells goes from 0.399–0.429 without the codebook to a family median of 0.594 with it — a
jump of 0.13–0.20 — while all ten GPT cells move within ±0.09 and scatter both ways. The
two families land on top of each other.

## 4. Author revision — round two of the coding loop

The author reviewed rater disagreements in [`explorer/app.html`](explorer/) tab **Traces** and revised 47
entries; 17 earlier adjudications bring the total to 64.

| | κ |
|---|---|
| author v1 ↔ author v2, leaf binning | **0.869** |
| author v1 ↔ author v2, presence binning | **0.890** |

Both above the independence line, correctly: this is one annotator, twice.

Presence barely moved (313 goals before and after); this was a leaf-reassignment round.
`speech style` fell to zero instances and was struck.

## 5. Applicability, codebook v2 — round 3

Same raters, same entries, rewritten conditions.

| | round 2 (cb v1) | round 3 (cb v2) |
|---|---|---|
| median κ vs v1 labels, leaf | 0.525 | **0.530** |
| median κ vs v2 labels, leaf | 0.630 | 0.626 |
| median κ vs v1 labels, presence | 0.562 | 0.550 |
| `none fit` rate | 4.2% | 3.7% |
| **answers identical to round 2** | — | **85%** |

**Eight rewritten conditions changed nothing measurable.** The median rater changed 15% of
its answers and landed on the same agreement, so the changes were lateral rather than
convergent.

### Per-leaf, round 3, pooled over 13 raters

Leaves with n ≥ 12 in the measured set. "Diagonal" is how often raters picked the leaf the
author did.

| leaf | vs v1 labels | vs v2 labels |
|---|---|---|
| adjust volume | 85.8% | 93.6% |
| subtitles setting | — | 94.9% |
| shut up | — | 85.8% |
| timeline nav | 72.8% | 74.7% |
| recap or explanation | 70.9% | 86.0% |
| story factual query | 61.5% | 72.7% |
| **viewpoint query** | **11.5%** | **15.4%** |

`viewpoint query` was 4.4% under codebook v1 and 10.7% under v2 against the same labels.
The rewrite more than doubled its use and it remains the worst leaf by a wide margin.

## 6. Independence check

Pairs at or above κ 0.85, leaf binning, round 3 — **9 of 9 are the same model at a
different reasoning level, the same small model twice, or the author's two label
versions.** No cross-family pair reaches it.

At presence binning the same check finds 6 pairs, of which **2 are cross-family**
(`gpt` / `gpt-5.4-medium` at 0.858, `gpt-5.5-medium` / `gpt-5.4-medium` at 0.857). With
three categories the threshold is easier to reach, so it discriminates less well.

---

## What did not reach the bar

- **No rater reaches κ 0.60 against blind labels**, in any round, at any binning. The
  ceiling is ~0.58.
- **Criterion 2 is unmet.** It asks for two independent annotators without the category
  list. There is one human coder; the 13 model raters share priors (E8) and demonstrably
  agree with each other more than with the author at every binning.
- **12 of 25 leaves have n ≤ 8** in the measured set, below any threshold at which a
  per-leaf figure means anything. The applicability result covers roughly nine leaves.
- **`cross-device nav` has 0 instances** in the measured set and was chosen 0 times in
  5,850 rater choices.

## Where the numbers came from

| artifact | what it holds |
|---|---|
| [`revisions/v1-open-coding/labels.json`](revisions/v1-open-coding/labels.json) | v1, the blind pass, never edited |
| [`revisions/`](revisions/) | the three revision layers, each with its instrument |
| `consolidate.py --labels` | v1 + all layers, materialised |
| [`revisions/v5-codebook-lock/codebook.json`](revisions/v5-codebook-lock/codebook.json) | the locked codebook |
| `llm-labels/presencev4/` | the presence run, 13 raters |
| `llm-labels/applyv2/` | the round-3 applicability run, 13 raters |
| `llm-labels/applyv1/`, `presencev1`–`v3` | earlier runs; see `llm-labels/README.md` |
| `llm-labels/*/traces/*.jsonl` | every reply verbatim, with reasoning where the provider returns it |
| `assets/*.csv` | every matrix in numeric form |
