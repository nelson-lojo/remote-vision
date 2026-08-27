# Instrument register

Every interface a human labelled through, what it asked, and where the raw answers
went. Kept for the metrology writeup: **an agreement figure is only interpretable
against the instrument that produced it**, and two of this study's findings were
instrument defects rather than rater differences (E11, E13).

The rule this register enforces: *if a number came out of a UI, the UI is part of
the method.* Rebuilding a tool without recording that you did makes every figure it
produced unreproducible, and we have already lost one instrument's exact state that
way (see `tagger.html`, below).

---

## Measurement instruments — blind, scored

| # | instrument | asked | n | raw answers | produced |
|---|---|---|---|---|---|
| I1 | `local/standalone-apps/tagger.html` | goal presence + open-coded name, per unit, shuffled, blind to persona and thread | 505 | — | [`revisions/v1-open-coding/labels.json`](../revisions/v1-open-coding/labels.json) |
| I5 | `local/router-review.html` r1 | which leaf is the goal of the last line? blind to label, binding, group | 101 | [`reviews/router-review-r1.json`](../reviews/router-review-r1.json) | 6 generator fixes |
| I6 | `local/router-review.html` r2 | same, targeted at r1's fixes | 72 | [`reviews/router-review-r2.json`](../reviews/router-review-r2.json) | agent-neutrality finding; `can't tell` generator |
| I7 | `local/router-review.html` r3 | same, matched vocative design | 24 | [`reviews/router-review-r3.json`](../reviews/router-review-r3.json) | kinship 8/9; `CONTESTED` category |

**I1 is not regenerable.** The tagger that produced label v1 exists only as a file on
disk; the payload it was built from is gone. Every κ in `results.md` is against v1, so
the instrument that made it should be published under a discoverable name before the
workbench replaces it for good ([`../DATA.md`](../DATA.md)).

**Re-scorable: I7 only.** A review is scorable only against the key of the fixture it was
taken on. I7's key is frozen at `reviews/keys/r3-n24.json` and reproduces 83%. **I5 and I6
are not re-scorable** — their keys lived only in gitignored `local/` and were overwritten
once the generator was improved on the strength of their own findings, so the labels moved
underneath the answers. Their raw answers are still committed, because they remain the
evidence for what those rounds found; the findings themselves are in `methodology.md` §6.
Every round built after 2026-08-27 freezes its key beside the answers automatically.

**I5–I7 share a design and differ only in content**, which is deliberate: three rounds
with one instrument is a much weaker confound than three instruments. The one
instrument change between rounds was the localStorage key, and it was a bug fix —
r1 and r2 both wrote to `router-review/v1`, so r2 resumed on top of r1's answers until
the key was derived from the round number.

## Authoring instruments — not blind, not scored

These produce artifacts rather than measurements. Separating them from the table
above is the point: nothing here yields an agreement figure, and quoting one as if it
did would be a category error.

| # | instrument | did | output |
|---|---|---|---|
| I2 | `local/standalone-apps/taxonomy.html` | drag-drop card sort of 27 classes into author-named categories | [`revisions/v2-card-sort/grouping.json`](../revisions/v2-card-sort/grouping.json) |
| I3 | `local/standalone-apps/traces.html` | read rater traces, relabel in place | `revisions/v3-trace-review` (45 revisions), `v4-split-review` (2) |
| I4 | [`../explorer/`](../explorer/) `app.html` | the four tabs above consolidated (Tag / Sort / Traces / Data) | supersedes I1–I3 |
| I8 | `local/surface-review.html` | which goal is this surface a way of naming? | [`reviews/surface-pass.json`](../reviews/surface-pass.json) |

**I8 is authoring, not measurement**, even though it looks like I5–I7 and shares their
ergonomics. There is no ground truth to recover — a surface does not have a correct
leaf waiting to be found, it is being assigned one. It is listed here so that nobody
later computes an accuracy against it.

## What every entry needs

- **the exact question**, verbatim where possible — I5–I7 asked "what is the speaker's
  goal at the end of the **last** line", and the emphasis is load-bearing (`prompt.md`)
- **what the payload contained**, because blindness is a property of the payload and
  not of the UI: I5–I7 carry turns only, with the key written where the app cannot read
  it
- **the storage key**, because a collision silently resumes a previous round
- **the raw answers**, unmodified, even where they were later superseded

## Known gaps in this register

- I1's build inputs are lost; only the rendered file survives.
- I2 and I3 were used before this register existed, so their sessions are reconstructed
  from the revision layers rather than recorded at the time.
- No instrument has been used by anyone other than the codebook author, which is the
  standing reason criterion 2 is unmet ([`../methodology.md`](../methodology.md) §5).
