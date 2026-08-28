# What the codebook makes buildable

Five things, each blocked on the taxonomy and unblocked by it. Ordered by what
the next one depends on. Context: [`STRATEGY.md`](STRATEGY.md), numbers in
[`results.md`](results.md).

---

**Utterance segmentation, first — because it decides goal cardinality.** "One line, how many goals" is not a property of the utterance; it's a property of where we cut. And there are **two** knobs, not one: the **unit** (what gets a single label) and the **window** (what the labeler may read before assigning it). Our study fixed unit = 1 line, window = 3 lines. The 55 voided entries are exactly the ones where unit ≠ 1 line — the tagger showed a whole exchange, so the coder answered "is there a goal anywhere in this block," a different question. Separating the knobs matters because the two failure modes have different causes: **cardinality > 1 means the unit is too coarse; `can't tell` means the window is too narrow** (a goal is often established across turns and isn't contained in the line that ends it — see [`prompt.md`](prompt.md)). They aren't a single trade-off to be split down the middle; you can push both down at once.

Nothing in this repo can settle where the cut goes. The corpus is written text — no pauses, no overlap, no ASR error — so it contains none of the signal a real segmenter cuts on, and re-cutting our own units would only measure our generator's formatting. **Choosing the cut is downstream of captured audio, not a precondition we can clear now.** What we can do immediately is cheaper and still necessary: declare unit and window as parameters, stamp them on every measurement, and treat a run at different settings as a different measurement rather than a comparable one. At runtime the cut stops being a parameter and becomes a component — ASR hands us a stream, and something has to cut it live.

**An outcome eval per goal — the rubrics already have prototypes.** Each leaf's condition is written as *"a state the speaker would recognise as met"*. Design in [`evals.md`](evals.md); the short version is that only **12 of 25 need a model at all** and only 7 need one that can be trusted. The 📺/ℹ️ facets already recorded per leaf turn out to *be* the checker type: 📺 → assert a state diff, ℹ️ → judge a reply, neither → external state or a timed absence. Ten leaves should be written as assertions, which is cheaper and stricter than judging them. Agreement on *which* goal is κ ≈ 0.58, so a verdict inherits that error before it evaluates anything. The cost term in the metric below is **not** supplied by any of this: cost of recovery attaches to a (intended, delivered) pair, is asymmetric, and needs its own hand-assigned scale at a finer grain than the 25 leaves.

**An eval harness on the same codepath as prod.** Replay is the ideal substrate, which would extract a goal label, which turns a replay into an assertion. Metric: average failure cost weighted by occurence (meaning 0 is perfect). That is the yardstick that lets twocandidate systems be compared instead of argued about.

**Goal elicitation** (also called "disambiguation"). The taxonomy tells you *what to ask*: when the classifier splits / is unsure across two leaves, their conditions differ in one dimension, and that difference **is** the clarifying question. Two signals for when to elicit are already measured rather than guessed — `can't tell` and `none fit` (3.7% of choices under the locked codebook). Important asymmetry: sometimes the *user* doesn't know their goal yet. Then elicitation isn't recovering a hidden label, it's helping form one — and the success criterion is collapsing uncertainty in goals to a single outcome criterion.

**Synthetic eval datasets on any film, any platform.** Given a leaf, rotate sentence trees and vary the semantic axes (character, relationship, title) to get families that are syntactically far apart and semantically identical. Yields an eval set for a query type even where Storybase has no such fact. Impossible without the leaf boundary. Another approach, very similar in spirit is to engineer some context-free grammars with a mutation library. Ideally the right path takes ideas from both approaches.

---

**One free result worth acting on.** Vibes tiering all 25 leaves put **zero** of them at
`cloud cascade`, and 16 of 25 at mobile-or-below. Nothing in the taxonomy requires
the expensive path; only 4 leaves need cloud-realtime, and 3 of those 4 are
Companion-ness. The bare-functionality build STRATEGY needs first is cheaper than
the North Star implies.
