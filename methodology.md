# Methodology — how the goal taxonomy was derived

Everything in `vision.md` came out of synthetic corpora labeled by isolated agents.
This is the protocol, the decision rules, and the mistakes — the mistakes matter most,
because several of them shaped conclusions before we caught them.

**Honest reproducibility.** The *protocol* and *decision rules* reproduce. The specific
utterances do not: no seeds, no pinned model versions, nondeterministic sampling.
§Reproduction below marks which conclusions should survive a re-run and which are
single-source and might not.

Run date: 2026-07-30. Generation: Haiku and Sonnet. Labeling: Sonnet throughout.
All agents run isolated in background with no shared context and no sight of each
other's output.

---

## Pipeline

**Stage 1 — unanchored generation.** Four agents, each told only that a voice assistant
listens while someone watches TV and can control it. Deliberately withheld: our
taxonomy, the command set, the codebase, the product thesis. Produced
`unanchored-utterances.md` (100 single turns), `unanchored-transcripts.md` (25 multi-turn),
`content-kinds.md`, `skeptic-review.md`.

Rationale: an agent shown a taxonomy generates utterances that confirm it. Value is
entirely in what appears that we didn't ask for.

**Stage 2 — first mining pass.** Four agents over stage-1 output: two inventing goal
vocabularies from nothing (one on utterances, one on transcripts), one hunting the
minimal covering set plus residue, one working at deliberately higher abstraction.

Outcome: surfaced categories the original four-category taxonomy had no slot for, and
revealed the corpus itself was bad — see error E6.

**Stage 3 — register fix and in-session regeneration.** Six isolated agents, six
situations (alone / two people / lost / rewatch / late night / multi-turn exchanges).
Two constraints did the work:

- **Scope**: everything happens *while content is playing*. No powering on, connecting,
  or choosing what to watch.
- **Listener ontology**: the voice "answers and seems to understand, though the person
  isn't sure how much." Not a gadget with buttons.

Agents wrote directly to `corpus/in-session-*.md`, instructed to put *nothing* in the
file but the utterances. ~450 lines.

**Stage 4 — blind two-stage labeling.** Eight Sonnet agents, one corpus file each, with
duplicate labelers on `alone` (easiest) and `pair` (hardest — contested addressee).
Each got the goal definition but **no goal list**: we were testing the definition and
discovering the names.

Stage 1 of the label task: `goal` / `no goal` / `can't tell` per line, spans allowed.
Stage 2: silent test, satisfaction condition (stated as a fact about the world or
person, never as a system action, prohibitions included), invented name, and — only for
silent goals — what counts as *nearly* right versus clearly wrong.

Full labelings to `corpus/labels/`, compact summaries returned. ~200 goal instances.

**Stage 5 — consolidation.** Cluster candidates in `goal-candidates.md` without
deciding, then rule on merges by hand. Rulings and their reasoning are recorded in that
file's decisions sections.

<details>
<summary><b>Full prompt text — stage 4 labeling task</b></summary>

Shared across all eight agents; only the file path and output path varied. The `pair`
agents got one extra line about the addressee tags.

> You are labeling what people want while watching TV.
>
> Read ONLY this file: `<path>`. Do not read any other file in that directory.
>
> **Definition.** A goal is something the person holds the listener responsible for
> bringing about, or for refraining from — statable as a condition they would recognize
> as met, without naming any mechanism. Two tests, both required:
> 1. Could they tell? Would they notice the difference between met and unmet?
> 2. Would they mind? Would they be aggrieved if it didn't happen?
>
> **Stage 1 — is there a goal at all?** For every line, label `goal` / `no goal` /
> `can't tell`. Many lines will be `no goal`: commentary, thinking aloud, talk aimed at
> another person. Do not force these into anything. `can't tell` is a real answer and we
> want it used.
>
> A goal may span several consecutive lines, and a single line may contain two. Label
> spans, not lines — give the line range. Sometimes the real request begins after the
> line that appears to contain it.
>
> **Stage 2 — for each goal, answer in this order:**
> a. **Silent test:** could this goal be fully satisfied with the listener never saying
> a word? `silent` / `needs-a-reply` / `either`.
> b. **Satisfaction condition:** the condition under which the person would consider it
> met. State it as a fact about the world or about the person. Never as an action the
> system takes. If satisfaction includes something the system must *not* do or must
> *not* say, write that too — prohibitions are part of the condition.
> c. **Name it.** Invent your own name. Do not use any existing taxonomy or framework.
> d. **If `silent`, add:** what would count as *nearly* right but not right, and what
> would count as clearly wrong. Be precise here — this half needs high resolution.
> e. **If `needs-a-reply`, a loose name and condition is fine.** Do not over-refine.
>
> **Then group your goals** into the smallest set whose members have genuinely different
> satisfaction conditions. **A merge is only valid if you justify it by the satisfaction
> conditions being the same.** You may not justify a merge by the two goals needing
> similar machinery, similar controls, or similar logic to implement — if that's your
> only reason, keep them separate.
>
> **Report separately, and do not tidy these away:** anything you labeled `can't tell`,
> with why · any goal that is purely a constraint on the listener's behavior rather than
> a state to reach · any goal whose satisfaction depends on *who* in the room is asking ·
> anything that resisted your grouping, or fit badly · any goal that has nothing to do
> with controlling a television.

Note the `either` value in (a) and the merge instruction in the grouping step: both are
defects, fixed later. See E4 and the satisfiability flags in `vision.md` §4.

</details>

## Decision rules, and when they entered

| Rule | Introduced | Because |
|---|---|---|
| Goal = claim on the agent; two tests | before stage 4 | state-delta definitions can't express prohibitions, contested goals, or goals about the listener |
| Co-reference merge test | after stage 4 | *is the rooftop bit ten seconds ago?* is external and falsifiable, unlike "would this substitute" |
| Satisfiability as two flags, not a spectrum | after stage 5 | annotators kept inventing values (`either`, `can't-tell-if-needed`) a trichotomy had no name for |
| Prohibitions = counter-actions on the agent only | after stage 5 | negatively-phrased asks about TV state ("stop after one more") are goals, not prohibitions |
| Preferences = time-invariant, self-similar to interactions | after stage 5 | scope-based version couldn't classify a preference uttered mid-session |

A measurement definition of "goal" (the latent variable predicting what the person does
next) was proposed and **discarded**: unfalsifiable by construction, since any next
action can be post-hoc explained by some goal.

## Errors we made

Anyone redoing this will hit these. Several produced conclusions we had to retract.

**E1 · Anchoring.** Showing a labeler our taxonomy makes it confirm the taxonomy. Fix:
withhold it; give the definition under test but never the category list.

**E2 · Commentary contamination.** We appended analysis to the bottom of
`unanchored-transcripts.md`. Two later agents cited it, including one whose whole job
was to work *obliquely* — it attacked a claim of ours it should never have seen. Fix:
raw data files contain only data. Observations live elsewhere.

**E3 · Minimality recruits implementation-shaped merging.** Asking for "the minimal
covering set" makes agents merge on *shared machinery*, because that's the cheapest
available criterion. One merged volume, brightness, captions and room lights, justifying
it as "a system that supports relative-nudge for one needs identical logic for all" —
the exact error the project exists to avoid. Fix: forbid it, and supply a positive
criterion instead.

**E4 · Anti-merge overcorrection.** Forbidding machinery-based merges without giving a
valid merge rule produced 29 goals in 28 groups — instance-level sprawl, not a taxonomy.
Two labelers independently reported that they *knew* certain goals were families and
were forbidden from saying so. Fix: co-reference.

**E5 · Unit mismatch.** We asked for per-line labels *and* spans; one labeler reported
counts in lines, another in spans, so no clean inter-annotator number is computable from
the summaries. Fix: fix the unit, then declare spans over it.

**E6 · Register monoculture.** The first corpus addressed an obviously inanimate object.
Whole goal classes were absent — not under-sampled, absent — because they are unsayable
to a keypad: presence, honesty, company, delegated watching, spoiler-holding. **The
listener's assumed ontology determines which goals exist in the data.** Fix: state it
explicitly in the generation prompt, and generate more than one register.

**E7 · Confounded agreement check.** Our first duplicate-labeler attempt gave the two
labelers *different* corpora, so disagreement couldn't be attributed to annotator
variance versus corpus variance. Fix: same file, same prompt, no knowledge of each other.

**E8 · Unfixed: single model family.** Corpus and labelers are the same family, so some
agreement may reflect shared priors rather than real structure.

## Reproduction

**Expected to reproduce** — found by two or more independent agents, or by agents with
no knowledge of the hypothesis:

- register determines the goal space (E6)
- the prohibition family and its distinctness from positive goals
- contested goals in a two-person room (both `pair` labelers, same lines)
- listener-directed goals appearing in every situation
- three trigger kinds for delegated watching (clock / content / user-state)
- the both-flags-true cell (found independently by the `lost` labeler, which split
  "go back" from "go back, I missed something" on exactly this basis)
- goal density varying by situation (26% of lines in `pair`, 71% in `lost`)
- intelligibility as distinct from loudness

**Single-source, may not reproduce:**

- the tea-gone-cold / freezing-in-here split validating the definition — one annotator
- answer budget as part of satisfaction ("one sentence version")
- silence-required versus silence-sufficient
- retroactive revision of goal-presence
- the ~6% off-TV figure (sensitive to corpus situation mix)

**To falsify rather than replicate**, in descending value:

1. Real human utterances. Everything here is synthetic; no human has said any of it.
2. Human annotators for the duplicate-labeling step.
3. A different model family for labeling, to test E8.
4. Regenerate with the listener's capabilities *known* to the speaker. The entire corpus
   assumes uncertainty about us, and `vision.md` open question 7 is whether the goals
   survive that assumption being removed.
