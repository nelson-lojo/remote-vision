# Revisions — everything the coder labelled or sorted

One folder per version. **The version number is shared across artifacts**: `v2-card-sort`
holds the labels, grouping and codebook as they stood at v2. Not every version touches every
artifact; anything absent from a folder carried forward unchanged.

| v | folder | labels | grouping | codebook | instrument |
|---|---|---|---|---|---|
| 1 | `v1-open-coding` | full pass, 505 units | — | classes only, ungrouped | tagger, blind, no category list |
| 2 | `v2-card-sort` | delta, 19 entries | the 5-category verdict | 26 leaves, conditions as coded | open card sort; chat review with the thread visible |
| 3 | `v3-trace-review` | delta, 45 entries | — | — | rater answers and reasoning visible |
| 4 | `v4-split-review` | delta, 2 entries | — | — | same, filtered to entries where raters split |
| 5 | `v5-codebook-lock` | — | — | 25 leaves, locked | one struck leaf, two renames, eight rewritten conditions |

`v1-open-coding/labels.json` is the base and is **never edited**. Every later `labels.json`
is a delta keyed by entry id; `consolidate.py` applies them in version order, latest wins.
`python3 consolidate.py --labels` materialises the merged set — deliberately not committed,
because a snapshot sitting beside the layers is a second authority waiting to disagree.

`v2-card-sort/grouping-leaf-sort.json` is a superseded first sort, kept because it is a
different verdict on the same cards.

## v3 and later are not independent of the raters

Those labels were formed while reading model output. Agreement measured against them is
**post-reconciliation** — round two of the coding loop, not a reliability estimate. Report
v1/v2 figures and v3+ figures separately and never merge them.

Codebook edits are a separate axis from label edits: they change what a leaf *means*, not
which leaf an entry got. `consolidate.py` holds the edits (`DROP_LEAVES`, `RENAME`,
`COND_FIX`) that turn the v2 codebook into the v5 one.
