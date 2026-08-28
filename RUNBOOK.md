# Runbook

From a fresh clone to the data, in order. Every script is a `uv run` scroll — dependencies
are declared inline, so there is no environment to set up and no lockfile to install.

Verified from a clean clone of this branch: steps 1–4 run with **no API key and no
credentials of any kind**.

---

## 1. Pull the audio-description event streams

```
uv run fetch_ad.py
```

Downloads the public AutoAD-Zero annotations (Apache-2.0) and builds one timecoded event
stream per film.

- **out** `local/events/*.json` — 6,520 AD cues across 10 films, with text. Gitignored: the
  descriptions are a copyrighted derivative.
- **out** `catalogue/ad-index.json` — counts and timing statistics only, no text. Committed.

## 2. Generate the eval corpus

```
uv run generate.py --fixture --world local/events/1026_Legion.json
```

101 cases: positives under composed surface mutation, semantic seeks at four compression
levels, labelled negatives, and leaf flips. Deterministic — the same seed produces the same
case ids on any machine, which is what makes the committed review answers in `reviews/` line
up with a locally regenerated fixture.

- **out** `local/fixture.json` — cases with expected labels and bindings
- **out** `local/fixture-review.md` — the same set, readable

Other entry points: `--round2`, `--round3`, `--pairs`, `--adversarial N`, `--mutations`,
`--world <events>` for semantic seeks. `--help` lists them.

## 3. Run the outcome eval end to end

```
uv run run_eval.py
```

No model in the loop. Runs the fixture through a fake player and two routers — a perfect one
that must score 101/101, and a fault-injected one that must go red. Both numbers are reported
together on purpose: all-green proves nothing unless the same harness can fail.

```
uv run evalspec.py            # how each of the 25 goals gets checked, and what must be bound
uv run run_eval.py --verbose  # per-case verdicts
```

## 4. Build the labelling instruments

```
uv run build_leafsurf.py      # per-goal surface review, phrases shown inside utterances
uv run build_sort.py          # leaf-wise surface sort over a shared pool
uv run build_picker.py        # one-keystroke picker for contested surfaces
uv run build_review.py        # BLIND router review over a generated fixture
```

Each writes a self-contained HTML file to `local/`. `build_review.py` also writes the answer
key to a file the page never loads, so blindness is a property of the payload rather than of
the reviewer's restraint.

## 5. Score a completed review

A review is scored against the key of the fixture it was **taken on**. Keys committed under
`reviews/keys/` are frozen at build time and are found automatically:

```
uv run score_review.py reviews/router-review-r3.json     # -> reviews/keys/r3-n24.json
```

For the surface pass:

```
cp reviews/surface-pass.json local/surfaces2.json && uv run clean_surfaces.py
```

**Rounds 1 and 2 have no frozen key and their reported numbers cannot be reproduced here.**
The generator improved *because of* those rounds — six defects and one codebook boundary came
out of them — so the expected labels moved underneath the answers. Their keys existed only in
gitignored `local/` and were overwritten by a later rebuild. Scoring them today compares the
current generator against old answers and reports nonsense: r1 gives 55% where the round
reported 85%, and r2's fixture is now a different size entirely (68 cases against 72 answers).

What survives for those two rounds is in the documents, not the data:
`methodology.md` §6 and errata E14–E18 record what each round found. The answer files are kept
because the raw judgments are still the evidence for those findings, and
`catalogue/instruments.md` records which rounds are re-scorable.

Round 3 reproduces exactly — 83%, matching the 6/6 · 3/6 · 3/3 · 8/9 breakdown in the
methodology. Every round from here on freezes its key automatically.

`score_review.py` scores the generator, not the person: a disagreement means the case is
suspect, and the output is a bug list.

## Steps that need credentials

| | needs | notes |
|---|---|---|
| `python3 router.py <name>` | `AZURE_OPENAI_API_KEY` or `GEMINI_API_KEY`, plus `AZURE_HOST` | ~100 calls per router over the fixture. Resumable — rerun to fill only what is missing |
| `uv run routing_matrix.py` | nothing, but needs router output from above | fails with instructions if none exists |
| `uv run catalogue.py --mad` | `RAPID_API_KEY` via `MOTN_ENV_FILE` | streaming availability; `--cc` and `--findings` need nothing |

Put keys in `.env` at the repo root. It is gitignored and must stay that way.

## What cannot be reproduced

**The human judgments.** Four files in `reviews/` are one person's labelling passes — three
blind router-review rounds and one surface-elicitation pass. They are committed because they
are irreplaceable: rerunning the generator reproduces the *corpus*, not the judgments about
it, and most of what the results claim rests on those judgments.

**Label v1.** `revisions/v1-open-coding/labels.json` is a blind pass over 505 units by one
coder and is never edited. The instrument that produced it is not in this repo
(`catalogue/instruments.md` records that gap).

**The audio-description text.** Regenerable via step 1, never committed.

## What is deliberately absent

`local/` is gitignored in full: AD text, generated fixtures, HTML instruments, exported
answers. Everything in it is either regenerable from the steps above or copied into `reviews/`.
The one exception is any *new* labelling you do — export it and put it somewhere tracked, or it
exists only on your machine.
