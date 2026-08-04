# Data

What is in this repo, which document depends on it, and whether it can be regenerated.

**The rule for what gets committed: keep what costs money to regenerate, script what costs
seconds.** Model outputs are irreplaceable without paying for them again; figures are a
`uv run` away.

Three trees:

| tree | holds |
|---|---|
| [`revisions/`](revisions/) | everything the coder labelled or sorted, versioned |
| [`llm-labels/`](llm-labels/) | everything a model produced, one directory per run |
| [`assets/`](assets/) · [`explorer/`](explorer/) | figures the documents cite · the workbench |

---

## Sources — nothing derives these

| artifact | what it is | who depends on it |
|---|---|---|
| `corpus-raw/` | unedited agent output: six situation files, eight blind agent labelings, two superseded first-register sets | `methodology.md` §3, §4 |
| `corpus/` | the same corpus made readable, plus persona specs and the goal-candidate clustering | `methodology.md` §3 |
| `revisions/v1-open-coding/labels.json` | **label v1** — one human's blind pass over 505 units. Never edited. | everything |
| `revisions/v*/labels.json` | the deltas that turn v1 into the current set, each stamped with its instrument | `results.md` §4 |
| `revisions/v2-card-sort/grouping.json` | the open card sort that produced the five categories | the codebook |
| `revisions/v5-codebook-lock/codebook.json` | the locked codebook given to the `applyv2` raters | `results.md` §5 |
| `prompt.md` | the labelling question, shared by the human tagger and every model rater | `methodology.md` ⑥, ⑧ |
| `.env` | **never committed.** Provider credentials. | — |

`revisions/README.md` has the version table. The short version: the version number is shared
across artifacts, and v3 onward are **not independent of the raters** — those labels were
formed while reading model output.

## Model output — committed because re-deriving costs money

Several claims quote these verbatim, and a parser bug of mine was repaired from the traces
rather than by re-running. A reader who can't open them can't check those claims.

| run | cited by |
|---|---|
| `llm-labels/presencev4/` | `results.md` §2 — presence, one call per entry, traced |
| `llm-labels/applyv2/` | `results.md` §5, §6 — applicability under the locked codebook |
| `llm-labels/applyv1/` | `results.md` §3, §5; the Gemini reasoning quotes in `methodology.md` §4 |
| `llm-labels/presencev2/` | `results.md` — the other half of every replication figure |
| `llm-labels/presencev3/` | `methodology.md` E13 — this *is* the evidence for the batching defect |
| `llm-labels/presencev1/` | `methodology.md` E11 — the earliest run, no context window |

`llm-labels/units-win.txt` is the exact rater input, one block per entry.
`llm-labels/void-multiturn.txt` lists the 55 entries excluded from every measurement.
`llm-labels/README.md` indexes the runs.

## Derived and cheap — regenerable

| artifact | rebuild with |
|---|---|
| `assets/*.png`, `assets/*.csv` | `uv run kappa_matrix.py`, `uv run apply_plots.py` |
| `explorer/app.html` | `uv run explorer/build_app.py` — **not committed**, build it |
| the merged label set | `python3 consolidate.py --labels` — **not committed**, so the layers stay the single authority |

## Not on the remote

`local/` holds the three superseded standalone tools and the builder they used. Two of them
render pre-rename leaf names and pre-v3 labels, so opening one misrepresents the study; they
stay on disk only until the single-file workbench is signed off. `local/standalone-apps/tagger.html`
is the original instrument that produced label v1 and is **not regenerable** — worth publishing
under a discoverable name if the workbench replaces it for good.

## Scripts

| script | does |
|---|---|
| `consolidate.py` | the single authority on labels and codebook: applies revision layers, renames, struck leaves, condition rewrites. `--labels` materialises the merged set. |
| `rate.py` | presence raters — no codebook, one call per entry |
| `apply.py` | applicability raters — codebook handed over |
| `recover.py` | re-parses traces into labels when a parser bug discarded good answers. No API calls. |
| `agreement.py` | presence agreement, including the free two-agent measurement |
| `reconcile.py` | round-one reconciliation and the disagreement agenda |
| `kappa_matrix.py`, `apply_plots.py` | the heatmaps and their CSVs |
| `explorer/build_app.py` | assembles the workbench from one payload |
| `slim_traces.py` | normalises traces to readable fields |

## Two things to know before quoting a number

**Label version matters more than anything else here.** v1 is blind; v3 onward were formed
while reading rater output. Agreement against those is post-reconciliation — round two of the
coding loop, not a reliability estimate. Every figure in `results.md` says which version it
used, and the two are never merged.

**The corpus is entirely synthetic.** No human said any of it. `methodology.md` §5 lists what
should survive a re-run and what is single-source.
