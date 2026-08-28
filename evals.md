# Outcome evals, per goal

Design notes for item 2 of [`ACHIEVABLE.md`](ACHIEVABLE.md). Everything here is
derived by [`evalspec.py`](evalspec.py) from the locked codebook and the `applyv2`
run; nothing is transcribed by hand.

---

## Most of these are not judge prompts

The starting assumption was "each leaf's condition is an LLM judge prompt, 25 of
them." That is wrong, and the codebook already says so: the 📺/ℹ️ facets recorded
per leaf *are* the checker type.

| checker | n | what settles it |
|---|---|---|
| **assert-state** | 10 | a device or external-system state diff. A judge here is strictly worse than reading the device. |
| **assert-absence** | 2 | nothing happened, for a duration. Cannot conclude on a turn. |
| **judge-reference** | 7 | compare the reply to a referent that exists. The class judges are good at. |
| **judge-sufficiency** | 5 | the condition is a change *in the user's head*. No referent. |

So **12 of 25 need a model at all, and only 7 need one that can be trusted.** Ten
are assertions we should write as assertions. That is cheaper *and* stricter than
what we were about to build.

Two structural holes fall out:

- **Five leaves cannot conclude at the end of a turn** — the three `⏰` scheduled
  leaves plus both absence leaves. The evaluation harness needs a clock and a deferred
  verdict,
  not just a turn-level pass/fail.
- **Neither absence condition says how long.** "for the prescribed period", "at a
  time for a duration" — the duration is the whole predicate and it is unbound.

## Sufficiency conditions predict their own unreliability

Pooled over 13 raters, stage ⑨, v2 labels:

| checker | diagonal |
|---|---|
| assert-state | 74.8% |
| assert-absence | 70.7% |
| judge-reference | 65.7% |
| **judge-sufficiency** | **43.0%** |

The ordering is monotone, and it is the ordering you would predict from how much of
each condition is anchored outside the user's head. **The leaves that will be hard
to judge are the same leaves that were hard to label** — `viewpoint query` 13.8%,
`embodiment/perception query` 10.3%.

Read the aggregate with care: the spread *inside* `assert-state` runs 19%–100%, so
the class predicts the group, not the leaf.

## The low leaves have two different diseases

Confusion mass tells them apart, and they need opposite fixes.

**Unbound** — mass scatters, including into the escapes. `viewpoint query` → recap
34% / story 24% / `no goal` 16%, itself 14%. `embodiment/perception query` → `none
fit` 24%. The condition doesn't pick out anything, so raters land wherever. Fix: a
rewritten condition, or accept the leaf is not evaluable.

**Overlapping** — mass concentrates on one specific sibling. `adjust device setting`
→ `adjust volume` 65%. `scheduled player/meta nav` → its three scheduled siblings.
The codebook even encodes the overlap in the names: `adjust brightness (adjust
device setting)` is named as a child of another leaf. Fix: merge, or add a
discriminating clause.

## Leaf error overstates how often the eval mis-routes

Some misclassifications still reach the right *kind* of check. Confusing `adjust
device setting` with `adjust volume` still lands on "assert a named device property
reached a named value," so the evaluation harness is at least applying a valid checker.

Across the 4,056 rater choices on entries the author gave a leaf:

| | |
|---|---|
| exact leaf match | 66.0% |
| wrong leaf, same checker | 13.6% |
| wrong leaf, different checker | 9.9% |
| escaped to `no goal` / `can't tell` / `none fit` | 10.5% |
| **routed to a valid checker** | **79.6%** |

**This is a routing rate, not a cost.** It says the eval applies a coherent check
that often; it says nothing about what the remaining failures do to a user. Do not
use it to weight anything.

## Cost of recovery is a separate axis, and it is not built

The metric in [`ACHIEVABLE.md`](ACHIEVABLE.md) is *average failure cost weighted by
occurrence*. Nothing above supplies the cost term, and neither difficulty nor checker
identity is a proxy for it. What we'd need:

- **Cost attaches to a pair, not a leaf** — (goal intended, action delivered) — and
  it is **asymmetric**. Hearing an unwanted answer is not the same as being talked
  over.
- **It needs a finer grain than the 25 leaves**, with explicit values assigned by
  hand, the same way the codebook was. It is not derivable from the confusion matrix.
- Tractable because only pairs that actually co-occur need a value; the observed
  off-diagonal is far smaller than 25×25.

One prior worth testing rather than assuming: recovery cost likely runs *opposite*
to the difficulty ordering above. State has to be undone (rewind, re-set, re-issue)
while a wrong answer can be ignored and re-asked — so 📺 failures should cost more
than ℹ️ failures, and the two absence leaves should be worst of all, since a
talked-over moment cannot be recovered at any price. Difficulty said assert-state was
the *easiest* class. Keeping the two axes separate is the point.

## What to build first

1. **Ten assert-state checkers.** No model, highest agreement, immediate.
2. **A binding schema per leaf** — every condition says "the *desired* X" and none
   of them say what binds X. `evalspec.py` lists all 25; seven are unbindable from
   the utterance alone.
3. **Seven judge-reference prompts.** `player info` first: its reference is readable
   from the player, so the judge only checks faithfulness, not truth.
4. **Leave judge-sufficiency alone** until the conditions are rewritten. Scoring
   them now produces numbers with a 43% floor and no way to tell error from
   disagreement.
