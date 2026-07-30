# Methodology

How the goal taxonomy in [`README.md`](README.md) was derived, and how to redo it.

**Honest reproducibility.** The objective, criterion, loop and decision rules reproduce.
The specific utterances do not — no seeds, no pinned model versions, nondeterministic
sampling. §5 marks which findings should survive a re-run and which are single-source.

Run 2026-07-30. Generation: Haiku and Sonnet. Labeling: Sonnet. All agents isolated in
background, no shared context, no sight of each other's output.

---

## 1. Objective of study

Describe what people want from a voice that controls their television, in terms that stay
true when the implementation changes.

The negative form matters more. We were **not** trying to enumerate commands, map
utterances to actions, or describe what the current system can do. The first attempt did
all three by accident: its four categories turned out to be named after the keypresses
they bottom out in, mirroring the implementation's command switch. A taxonomy whose
boundaries *are* the implementation cannot evaluate that implementation.

## 2. Success criterion

A unit of description qualifies as a *goal* only if:

1. its satisfaction condition is statable as a fact about the world or the person, with no
   reference to how it's achieved and no reference to why they wanted it;
2. two independent annotators, given the definition but **not** the category list, arrive
   at the same set from the same text.

Criterion 2 is the gate. If two people can't agree what someone was trying to do, nothing
built on the taxonomy holds. Two things follow: annotators must never see our answer, and
the check must give both annotators the *same* material.

## 3. The core loop

Five stages. Expect to run 3–5 twice; we did, and the first pass was wrong.

**① Generate unanchored.** Agents told only that a voice assistant listens while someone
watches TV and can control it. Withhold the taxonomy, command set, codebase and product
thesis. An agent shown a taxonomy generates utterances confirming it; the value is entirely
in what appears that you didn't ask for.

**② Mine for vocabulary.** Several agents over the corpus, each inventing its own names
from nothing. Vary the instruction: one hunting the minimal covering set *plus its
residue*, one at deliberately higher abstraction. The residue — what resisted grouping — is
worth more than the groups.

**③ Fix the register, regenerate.** Two constraints do the work:

- **Scope.** Everything happens while content is playing.
- **Listener ontology.** The voice "answers and seems to understand, though the person
  isn't sure how much." Not a gadget with buttons.

Generate several situations, one agent each, isolated. Ours: alone, two people, lost,
rewatch, late night, multi-turn exchanges — specs in [`corpus/personas/`](corpus/personas/).
Agents write straight to disk with *nothing* in the file but the utterances.

**④ Label blind, two stages.** One agent per corpus file, plus duplicate labelers on the
easiest and hardest file. Each gets the goal definition and no goal list — you are testing
the definition and discovering the names.

- *Stage 1:* `goal` / `no goal` / `can't tell` per line. Insist `can't tell` is a real
  answer. Allow spans, and warn that the real request sometimes begins after the line that
  appears to contain it.
- *Stage 2:* satisfiability, satisfaction condition (fact about the world or person, never
  a system action, prohibitions included), invented name, and — only for op-satisfiable
  goals — what counts as *nearly* right versus clearly wrong.
- Demand a residue report: can't-tells with reasons, pure constraints on the listener,
  goals whose satisfaction depends on who's asking, bad fits, and anything unrelated to
  the television.

**⑤ Consolidate.** Cluster every candidate without deciding, then rule on merges by hand
against an explicit criterion. Ours in [`corpus/groups.md`](corpus/groups.md).

<details>
<summary>Full stage-④ prompt, as actually run (including its two defects)</summary>

Shared across all eight agents; only file path and output path varied. The `pair` agents
got one extra line about the addressee tags.

> You are labeling what people want while watching TV.
>
> Read ONLY this file: `<path>`. Do not read any other file in that directory.
>
> **Definition.** A goal is something the person holds the listener responsible for
> bringing about, or for refraining from — statable as a condition they would recognize as
> met, without naming any mechanism. Two tests, both required:
> 1. Could they tell? Would they notice the difference between met and unmet?
> 2. Would they mind? Would they be aggrieved if it didn't happen?
>
> **Stage 1 — is there a goal at all?** For every line, label `goal` / `no goal` /
> `can't tell`. Many lines will be `no goal`: commentary, thinking aloud, talk aimed at
> another person. Do not force these into anything. `can't tell` is a real answer and we
> want it used.
>
> A goal may span several consecutive lines, and a single line may contain two. Label
> spans, not lines — give the line range. Sometimes the real request begins after the line
> that appears to contain it.
>
> **Stage 2 — for each goal, answer in this order:**
> a. **Silent test:** could this goal be fully satisfied with the listener never saying a
> word? `silent` / `needs-a-reply` / `either`.
> b. **Satisfaction condition:** the condition under which the person would consider it
> met. State it as a fact about the world or about the person. Never as an action the
> system takes. If satisfaction includes something the system must *not* do or must *not*
> say, write that too — prohibitions are part of the condition.
> c. **Name it.** Invent your own name. Do not use any existing taxonomy or framework.
> d. **If `silent`, add:** what would count as *nearly* right but not right, and what would
> count as clearly wrong. Be precise here — this half needs high resolution.
> e. **If `needs-a-reply`, a loose name and condition is fine.** Do not over-refine.
>
> **Then group your goals** into the smallest set whose members have genuinely different
> satisfaction conditions. **A merge is only valid if you justify it by the satisfaction
> conditions being the same.** You may not justify a merge by the two goals needing similar
> machinery, similar controls, or similar logic to implement — if that's your only reason,
> keep them separate.
>
> **Report separately, and do not tidy these away:** anything you labeled `can't tell`,
> with why · any goal that is purely a constraint on the listener's behavior rather than a
> state to reach · any goal whose satisfaction depends on *who* in the room is asking ·
> anything that resisted your grouping, or fit badly · any goal that has nothing to do with
> controlling a television.

Two defects, both fixed afterwards: the `either` value in (a) is wrong (see the 2×2 in §4),
and the grouping instruction prohibits bad merges without supplying a good criterion (E4).

</details>

<details>
<summary>Errors — expect to hit these</summary>

**E1 · Anchoring.** Showing a labeler the taxonomy makes it confirm the taxonomy.

**E2 · Commentary contamination.** We appended analysis to the bottom of a corpus file. Two
later agents cited it, including one whose entire job was to work *obliquely* — it attacked
a claim of ours it should never have seen. Raw data files must contain only data.

**E3 · Minimality recruits implementation-shaped merging.** Asking for "the minimal
covering set" makes agents merge on *shared machinery*, the cheapest criterion available.
One merged volume, brightness, captions and room lights, justifying it as "a system that
supports relative-nudge for one needs identical logic for all" — the exact error the study
exists to avoid.

**E4 · Anti-merge overcorrection.** Forbidding machinery-based merges without giving a valid
merge rule produced 29 goals in 28 groups: instance-level sprawl, not a taxonomy. Two
labelers independently reported that they *knew* certain goals were families and were
forbidden from saying so. Fixed by co-reference (§4).

**E5 · Unit mismatch.** We asked for per-line labels *and* spans; labelers reported counts
in different units, so no clean agreement number is computable from the summaries. Fix the
unit, then declare spans over it.

**E6 · Register monoculture.** The first corpus addressed an obviously inanimate object.
Whole goal classes were *absent*, not under-sampled, because they are unsayable to a
keypad: presence, honesty, company, delegated watching, spoiler-holding. **The listener's
assumed ontology determines which goals exist in the data.** State it explicitly, and
generate more than one register.

**E7 · Confounded agreement check.** Our first duplicate-labeler attempt gave the two
labelers *different* corpora, so disagreement couldn't be attributed to annotator variance
versus corpus variance.

**E8 · Unfixed: single model family.** Corpus and labelers share priors.

</details>

## 4. Findings

**A goal** — something the person holds us responsible for bringing about, or for
refraining from; statable as a condition they'd recognise as met, without naming any
mechanism. Two tests: could they tell, would they mind.

Validated on a case nobody planted: an annotator split *"It's too cold in here"* (goal)
from *"My tea's gone cold, that's on me"* (not a goal) unprompted — the second declines to
assign responsibility. No state-difference definition separates them.

A rival "measurement" definition — the latent variable predicting what the person does next
— was discarded as unfalsifiable by construction.

**Goal-presence is a prior filter, not a category.** Does this speech place a claim on us,
then which claim. Commentary and room-talk are the complement of the goal space; in a
two-person room, about two-thirds of what's said.

**Merge rule — co-reference.** Two descriptions name the same goal if one world-state could
satisfy both. *Is the rooftop bit ten seconds ago?* is a fact about the film — external and
falsifiable — unlike "would substituting one satisfy them," which is a judgment about
intent.

**Three families.** Goals (a condition to bring about, including negatively-phrased asks
about TV state) · prohibitions (counter-actions on *us*, not the TV) · preferences
(time-invariant and self-similar to interactions — indexed to a kind of interaction rather
than a moment).

**Satisfiability is two independent flags**, not a spectrum:

| | by response | not |
|---|---|---|
| **by TV op** | both true — under-determined | op only |
| **not** | response only | neither — prohibitions |

Both-true is not "either will do": doing both is worse than doing one, and the resolution is
conversational. Neither = satisfied by absence, which is why prohibitions have no
non-negative equivalent. This is the most reliable judgment in the protocol — two blind
annotators disagreed on it once.

**The taxonomy** — 12 op-satisfiable goals, 7 response-satisfiable, with the resolution
asymmetry falling out of honest application rather than being imposed. Conditions in
[`README.md`](README.md); provenance per instance in [`corpus/groups.md`](corpus/groups.md).

## 5. Reproduction

**Expected to reproduce** — found by two or more independent agents, or by agents with no
knowledge of the hypothesis: register determines the goal space (E6) · the prohibition
family and its distinctness from positive goals · contested goals in a two-person room
(both `pair` labelers, same lines) · listener-directed goals in every situation · three
trigger kinds for delegated watching · the both-flags-true cell · goal density varying by
situation (26% of lines in `pair`, 71% in `lost`) · intelligibility distinct from loudness.

**Single-source, may not reproduce:** the tea-gone-cold split validating the definition ·
answer budget as part of satisfaction · silence-required versus silence-sufficient ·
retroactive revision of goal-presence · the ~6% off-TV figure (sensitive to situation mix).

**To falsify rather than replicate**, descending value:

1. Real human utterances. Everything here is synthetic.
2. Human annotators for the duplicate-labeling step.
3. A different model family for labeling, to test E8.
4. Regenerate with the listener's capabilities *known* to the speaker. The whole corpus
   assumes uncertainty about us; README open question 7 is whether the goals survive that
   assumption being removed.

**Not yet computed:** because of E5, there is no numeric inter-annotator agreement. Getting
one means diffing span-level labels in `corpus-raw/labels/` by hand. Do that before quoting
an agreement figure to anyone.
