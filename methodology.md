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

Seven stages in two phases. **①–⑤ are exploratory data familiarization**: build a corpus you
didn't write, then get close enough to it to know what's in it and what to call things.
**⑥–⑦ are the coding**, done by a human against that corpus. Expect to run ③–⑤ twice; we did,
and the first pass was wrong. Stages ⑧–⑨ measure agreement; **⑩–⑪ generate evaluation cases
from the finished codebook and review them blind** (§6) — the first use of the taxonomy for
something other than describing the corpus, and the stage that found boundaries the corpus
never stressed.

Neither phase substitutes for the other. Skip familiarization and you open-code a corpus
whose register you never fixed, so whole goal classes are missing before you start (E6).
Stop at familiarization and you publish an agent's reading of your own definition.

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

### Coding

Familiarization ends here. What ①–⑤ produced is a corpus, a working vocabulary, and a
hypothesis about the shape — **not** a taxonomy, because every label in it came from an agent
that had read the definition we wrote. Treat those names as candidates to code *against*, and
never show them to the coder.

**⑥ Open-code the whole corpus, blind.** One person, every unit, no category list. This is
**open coding** in the Strauss–Corbin sense: fracture the corpus into units, attach a label
invented on the spot, and record each label's properties as you create it. Ours were 📺
(mutates the TV) and ℹ️ (information comes back).

Four properties of the instrument matter more than the interface:

- **Shuffle across situations, with a fixed seed.** The coder must not know which persona a
  unit came from, or what preceded it. Fixed seed so a reload doesn't reorder the set
  mid-session.
- **Lock context behind the label.** Each unit can reveal its neighbours and its source, but
  only after a status is committed. Shuffling makes *"no, not that far — back a little"*
  uninterpretable alone, so the context has to be available; letting it be read first
  reintroduces E1 with the coder as the anchored party.
- **Never show the hypothesis.** No dropdown of the existing taxonomy, no helper list. If
  the prior categories are selectable you are testing fit, and fit always succeeds.
- **Make the second use of a label cheaper than the first.** Naming a goal should cost a
  sentence; applying it again should cost one keystroke. Otherwise the coder's throughput
  collapses and they start merging to save typing — E3 by ergonomics rather than by
  instruction.

Ours: [`explorer/app.html`](explorer/) tab **Tag** — a single self-contained file over 505 units — 350
in-session single turns, 30 exchanges, and 125 from the superseded first register, included
unmarked so the coder's own labels test E6 rather than assuming it.

**⑦ Axial-code: merge, then sort.** **Axial coding** is where you stop fracturing and start
relating. Two sub-steps, in order, because they answer different questions:

- **Merge synonyms.** Two labels merge only if their satisfaction conditions are the same
  sentence. Show both conditions side by side at the moment of merging — if they aren't the
  same sentence, that's the merge test failing, not a synonym pair. Keep the discarded names
  as aliases so a merge is reversible.
- **Open card sort.** *Open* because the coder authors the categories rather than sorting
  into given ones. Ours: [`explorer/app.html`](explorer/) tab **Sort**, cards onto a blank board.

Two checks belong in the sorting tool itself. **Cell purity** — flag any category whose
members disagree on (📺, ℹ️), which tells you the category was formed on subject matter
rather than on satisfaction. And **merge/category consistency** — a merge is only legitimate
if every label feeding it was sorted into the same category; a merge that crosses a category
boundary contradicts the sort and the sort wins.

Selective coding — choosing one core category and integrating the rest around it — was not
done. See README open question 8.

**A leftover class is a defect, not a category.** Ours was named `viewpoint query || story
factual query` and held 43 instances, 12% of the total, until it was re-adjudicated. Any
label whose *name* contains a disjunction has no satisfaction condition and cannot be
counted. Give the tool a way to filter to exactly one label's instances and work them, and
freeze that worklist so removing the label doesn't shift the set under the coder.

**⑧ Measure agreement — on the prior filter first.** Criterion 2 is a claim about
reproducibility, so it has to be computed rather than asserted. Measure the **goal-presence**
judgment (`goal` / `no goal` / `can't tell`) before attempting anything at the leaf layer:
it is three fixed categories over identical units, which is exactly where Cohen's and Fleiss'
kappa apply without reinterpretation, and every later layer sits on top of it. Ours is
[`agreement.py`](agreement.py); the raters it reads are produced by [`rate.py`](rate.py).

Two passes, cheapest first:

- **Re-use labels you already have.** Duplicate labelers from stage ④ and the human pass of
  stage ⑥ may already have judged the same units with the same categories — if so, kappa is a
  parse away and costs nothing. Do this before generating anything.
- **Add raters across model families.** Give each the definition and **not** the category
  list, then compute pairwise kappa plus a Fleiss across the set. Different families are
  worth far more than repeated draws from one, because shared priors inflate agreement
  (E8) — two families beats five instances of one.

Four things about the instrument:

- **Report per-source, not just overall.** A single pooled number hides the case where raters
  agree everywhere except one file. That localization is the finding; the pooled kappa erases
  it.
- **Feed raters the same units the human saw, with the same fields.** Anything the coder's
  tool added, hid, or stripped has to be reproduced here, or you are measuring the instrument
  rather than the raters (E11).
- **Give them the preceding turns.** A line like *"no, not that far"* is uninterpretable
  alone, so each item is a block of up to two prior turns as context plus the target turn,
  marked so only the target is labelled. This makes the raters comparable to the stage-④
  labelers, who saw whole files in order.
- **A rater that disagrees everywhere is a threshold difference; a rater that disagrees on
  one source is a defect.** Read the per-source table for shape before reading the kappa for
  magnitude.

Kappa does **not** transfer to the leaf layer as-is: units carry more than one goal, so the
one-category-per-item assumption fails. Use Krippendorff's α with MASI distance for
set-valued labels, or reduce to per-leaf binary presence — and compute nothing per-leaf below
roughly 15 instances, where the figure is noise. Report raw agreement, kappa, and the
confusion matrix together; skewed marginals produce high raw agreement with kappa near zero.

### The coding discipline this sits inside

Agreement measurement is one round of a loop, not a verdict. The standard shape:

1. **Each party labels independently.** No party sees another's labels, and no party sees the
   codebook author's answer.
2. **Disagreements are discussed**, item by item.
3. **Everyone re-attempts**, and agreement is recomputed.

A first-round kappa is therefore a *starting* position. Reporting it as the study's reliability
figure — which an earlier draft of this document did — mistakes round one for the result.

**Hold out two parties for each thing you want to measure**, and keep the two measurements
separate:

- **Applicability** — can a competent party apply this codebook at all? The party is *given*
  the categories. This tests whether the boundaries are usable.
- **Inter-rater agreement** — do two parties independently arrive at the same labels? The
  parties are *not* given the categories, per criterion 2.

Two parties per measurement, both held out from developing the codebook. The codebook's author
is not eligible as a party for either; their labels are the thing being checked, not a vote.
That is the sense in which **we do not yet have an IRA figure for the taxonomy**: the human pass
is the author's, and the model raters are held out but not independent of one another (E8).

**A disagreement is an agenda item, not an error.** Its value is that it names the place the
codebook is underspecified. Ours named one precisely: whether wondering aloud in a listener's
direction creates an obligation — which test 2 does not resolve, and which decides the label on
a large share of the corpus.

### Designing the rater set

Adding raters is cheap and the temptation is to add them carelessly. Each one should differ
from an existing rater in **exactly one** respect, or its disagreement is uninterpretable.

**Record every knob, including the ones you didn't set.** An unset reasoning parameter is not
"no reasoning" — it is the deployment's default, which differs by model and is invisible in
the code. Measure it rather than assuming: send one trivial probe and read the reasoning-token
count back, then compare it against each named level. Our first two raters were both left at
their defaults and turned out to sit at different effective efforts, which silently confounded
the only comparison we had.

**Vary one axis at a time, and grid it if the axis matters.** Two axes are worth separating:

- **Reasoning effort** — same model, different levels. Tells you whether the task is
  effort-sensitive at all. If every level lands within a point or two, effort doesn't bind on
  this task, and any single-level result generalizes.
- **Model size** — same family, same effort, descending capability. Tells you where judgment
  degrades, which is the thing a defect detector actually needs: a defect is a disagreement
  that *survives* capability, while a weak rater's ordinary noise disappears as you climb.

Crossing the two is a small grid — ours was three model sizes × three effort levels — and it
is affordable. Size it before flinching: one pass over a corpus this size is tens of thousands
of input tokens, not hundreds of thousands, because the corpus is sent once per chunk and the
prompt is short. Compute the number rather than estimating it.

**Run the whole set twice.** A single null control — one configuration under two names — is
what we designed, and it was not enough: it reported κ 0.957 while replicating every rater
showed a floor of 0.801 and a median of 0.911, because reproducibility varies by rater and the
control happened to sit at the stable end. Replicating all of them costs the same as adding two
more raters and is worth more than either, since **every** comparison needs a floor, not just
the one you thought to control. Two claims of ours died on the second pass; both had looked
solid against the single control (§4).

Expect the weakest raters to be the least reproducible. That is the reverse of what an effort
ladder wants — the rungs whose differences are most interesting are the ones that move most —
so a ladder claim has to clear the noisier of the two cells being compared, not the average.

**The set will not be capability-matched, and that limits what it can show.** Raters from
different families sit at different tiers, so distance-from-the-human partly tracks capability
rather than judgment, and the weakest rater will look most deviant for reasons that have
nothing to do with the coding. This is fine for defect detection — convergence across a weak
rater and a strong one is *stronger* evidence than convergence across two peers, since they
would have to share a bias to produce it. It does not license the other reading: disagreement
magnitude is not a measure of how wrong the human is.

**Availability constrains the ladder more than budget does.** Model catalogs list far more
than any given endpoint actually serves; check which names have live deployments before
designing the grid around them. Ours lost a rung that way.

**⑨ Measure applicability — hand over the codebook.** A second, separate measurement, and
easy to confuse with the first. Here the party **is** given the leaf list and its satisfaction
conditions, and the question is whether the boundaries are usable by someone who did not build
them. This is **not** criterion 2 and not IRA: those require parties who have not seen the
categories. Applicability can pass while agreement fails, and a good figure here must never be
reported as reliability.

**Same set as stage ⑧**, so the two are paired: every valid entry, one call each, no batching.
The answer set is the leaf list plus three escapes:

- **`no goal`** — no claim on the companion.
- **`can't tell`** — undecidable.
- **`a goal, but none of these fit`** — there is a claim and the codebook cannot name it.

Keep that last one **separate from `no goal`**. They say different things, and collapsing them
hides a coverage failure inside a presence judgment. Its rate is a headline result, not a
footnote: a forced choice among N leaves launders a missing leaf into a wrong pick.

Two instrument details that are easy to get wrong:

- **Shuffle the leaf order per call, from a recorded seed.** A fixed list invites position bias,
  and with two dozen options that is a real effect rather than a theoretical one.
- **Hold presence and leaf in one question**, rather than asking "is there a goal" and then
  "which one". Two questions let a presence disagreement contaminate the leaf measurement.

**Score the same run three ways.** One pass, three binnings, because they answer different
questions:

| binning | categories | measures |
|---|---|---|
| full | every leaf + 3 escapes | leaf-level applicability |
| group | the second-order categories + 3 escapes | whether the top structure holds where leaves don't |
| presence | `goal` / `no goal` / `can't tell` (any leaf or "none fit" → `goal`) | comparable to stage ⑧ |

**The presence binning is the litmus test, and it is the reason to run ⑧ before ⑨.** The same
raters judged presence in ⑧ *without* the codebook and in ⑨ *with* it, on the same entries, so
the comparison is paired:

- **Holds** — the presence judgment is stable under codebook exposure, and both stages measure
  what they claim.
- **Jumps** — the codebook is doing the work. Being shown named goals makes a rater find goals:
  E1 with the rater as the anchored party. Stage ⑧'s figure is then the honest one and ⑨'s
  presence number is contaminated.
- **Drops** — the leaves are *narrowing* what counts, so they do not cover the goal space the
  definition implies.

Report per-leaf figures only where a leaf has enough instances to support one — ours is a
floor of 15, which covers 8 of 25 leaves; below that the number is noise. Report the pairwise
matrix as a heatmap rather than a list: two dozen parties is 91 pairs, and the family blocks are
visible in a picture and invisible in a table.

**Both stages produce an agenda, not a score.** For ⑨ the agenda is the confusable leaf pairs
and the entries where nothing fits — codebook defects to discuss before round two.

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

**E9 · Disjunctive labels.** A label named `X || Y` survives open coding because it lets the
coder defer a hard call, and it is invisible in a count of classes. It has no satisfaction
condition by construction. Ours held 12% of instances and, once split, moved 24 instances
into one top-level group and 16 into another. Reject any label whose name contains an `or`.

**E10 · Flag entry drifts from the condition.** One label was recorded 📺❌ ℹ️❌ — the
prohibition cell — while its own condition read *"the user learns the desired fact."* 20
instances. Flags and conditions must be cross-checked mechanically; a label whose flags
contradict its own condition sentence is a data-entry error, not a finding.

**E12 · A rater harness that exits zero with the work unfinished.** Reasoning tokens draw on
the same output budget as the answer. At high effort our raters spent ~550 tokens per item, so
an 85-item batch needed ~48k against a 16k cap; the reply truncated to empty, the rater harness
parsed nothing, and the run **exited successfully** with a third of its items missing. It was
caught by eyeballing row counts. Two fixes, and only the second generalizes: size the cap for
reasoning plus answer, and **bisect whatever comes back unlabelled** — relabel the missing
items in halves down to batches of one. Bisection is self-correcting where a fixed retry is
not, since a truncated reply, a dropped line and a single item the model balks at all resolve
the same way. Better still, fail loudly on a short reply rather than writing out what you
happen to have.

Two further rules, both learned the hard way. **Persist what the rater said, not just what you
parsed.** Our first full run stored `id -> label` and nothing else, so when a family turned out
to be applying a different rule than the one we wrote down, there was no way to see which rule
without paying for the run again — and the reading we took from the labels alone was wrong
(§4). **But persist the readable fields, not the response object:** one provider returns a
~41KB opaque reasoning signature per call, which is 96% of the payload and inspectable by
nobody.

**E13 · Batching destroys independence, and it is not fixable by prompting.** Our first full
presence run sent 85 entries per call to save tokens. Every judgment in a call then conditions
on the others: the rater sets a threshold once and applies it down the block, so a call that
opens with three commentary lines labels the fourth more like commentary than it would alone.
We noticed only because per-call variance was too structured — the *same* entry flipped
depending on which entries it travelled with.

The damage is worse than noise. We had already written the instability up as a finding about
one model family before recognising it as our own artifact; the labels alone could not
distinguish "this family applies a different rule" from "we asked the question 85 at a time."

**One call per entry is structural, not promptable.** No instruction makes a model forget the
other 84 items in its context. The token cost is the price of the measurement: with a shared
prefix the run is ~2× the naive cost, and independence is the thing being bought. The batched
run is kept at [`llm-labels/presencev3/`](llm-labels/presencev3/) because it *is* the evidence
for this, and comparing it against `presencev4` is the cheapest way to see the size of the
effect.

**E11 · The coding tool stripped part of the data.** One corpus file carried an inline
addressee marker on every line, recording who the speaker was talking to. The tagger treated
that as an annotation *about* the data and hid it, so the human coder was answering "is there
a goal here" while every other rater answered "is there a goal here, addressed to us" — two
different questions on the file where they diverge most.

The tell was a base-rate gap on one source and near-agreement everywhere else. A rater who
disagrees uniformly has a different threshold; a rater who disagrees on exactly one source is
looking at different inputs. **Read the per-source table before the pooled kappa** — pooling
averages this away into a mediocre overall number that looks like ordinary rater variance.

The rule the defect breaks: **an addressee, a timestamp, a speaker label — anything the
speaker's own utterance carried — is data, not annotation.** Strip only what a previous
labeller added. When in doubt, keep it and note it, because a hidden field is invisible in the
output and can be argued about for a long time before anyone thinks to check the instrument.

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

**Satisfiability is two independent flags**, not a spectrum — plus a third discovered during
axial coding. Instance counts from the human pass, on 400:

| | by response | not |
|---|---|---|
| **by TV op** | **0** | 189 |
| **not** | 176 | 35 |

Both-true is not "either will do": doing both is worse than doing one, and the resolution is
conversational. But **nothing occupies it** — 0 of 400. The cell is coherent and unpopulated,
so it is a hypothesis, not a finding.

**Polarity is not derivable from the two flags.** 📺 NAND ℹ️ was supposed to give
*prohibition*; 15 of the 35 instances in that cell are external mutations — blinds, lights —
which are outcomes that mutate something other than the television. Either 📺 means "mutates
the world" or polarity is stored, not derived.

**⏰ is a third independent question**: is the goal satisfied at a later moment than this one?
31 instances. It is not like the other two — 📺 and ℹ️ are properties of the goal, whereas one
goal can be asked immediately or deferred, so ⏰ attaches to the instance. Any tool that
stores flags per label cannot record it.

**The taxonomy** — 25 goals in 5 groups from one human open-coding pass over 505 units, then
an open card sort. Conditions in [`README.md`](README.md); raw labels in `revisions/v1-open-coding/labels.json`,
the sort in `revisions/v2-card-sort/grouping.json`, and `consolidate.py` derives the published table from those two
so the write-up cannot drift from the labels.

### Agreement on goal-presence

### What it measured

One human coder, thirteen LLM raters, 504 units, each rater run **twice** — the
first pass in [`llm-labels/presencev2/`](llm-labels/presencev2/), the
traced re-run in [`llm-labels/`](llm-labels/).

**The noise floor is a distribution, not a number.** The run contained a designed null
control — `gpt` is the deployment default and `gpt-5.5-medium` the same configuration under
another name — which agreed at κ 0.957. Running every rater a second time
shows that pair was the *stable end*: replication κ ranges **0.801 to 0.990**,
median 0.911, and agreement-with-human moves by up to ±0.10 between runs.
Read every figure below against the rater's own replication κ, never against one control.

| rater | density | raw vs human | κ | κ excl. `pair` | replication κ |
|---|---|---|---|---|---|
| human | 72% | — | — | — | — |
| gpt-5.5-low | 63% | 88% | 0.730 | 0.783 | 0.940 |
| gpt-5.5-medium | 65% | 88% | 0.725 | 0.778 | 0.961 |
| gpt-5.5-high | 65% | 87% | 0.700 | 0.754 | 0.983 |
| gpt | 65% | 88% | 0.712 | 0.770 | 0.957 |
| gpt-5.4-low | 54% | 78% | 0.551 | 0.570 | 0.813 |
| gpt-5.4-medium | 61% | 84% | 0.642 | 0.676 | 0.919 |
| gpt-5.4-high | 64% | 86% | 0.673 | 0.710 | 0.875 |
| gpt-5.4-mini-low | 45% | 70% | 0.436 | 0.431 | 0.804 |
| gpt-5.4-mini-medium | 58% | 83% | 0.625 | 0.647 | 0.801 |
| gpt-5.4-mini-high | 64% | 88% | 0.714 | 0.751 | 0.894 |
| gemini | 53% | 78% | 0.553 | 0.573 | 0.844 |
| gemini-flash-high | 51% | 76% | 0.524 | 0.533 | 0.911 |
| gemini-pro | 50% | 75% | 0.514 | 0.515 | 0.990 |

**Replication stability tracks capability**, which is why one control pair could not stand
in for the set — the cells whose ladder differences are most interesting are the least
reproducible:

| rater | κ this run | κ first run | Δ | replication κ |
|---|---|---|---|---|
| gemini-pro | 0.514 | 0.517 | -0.003 | 0.990 |
| gpt-5.5-high | 0.700 | 0.708 | -0.008 | 0.983 |
| gpt-5.5-medium | 0.725 | 0.709 | +0.017 | 0.961 |
| gpt | 0.712 | 0.705 | +0.007 | 0.957 |
| gpt-5.5-low | 0.730 | 0.710 | +0.020 | 0.940 |
| gpt-5.4-medium | 0.642 | 0.663 | -0.021 | 0.919 |
| gemini-flash-high | 0.524 | 0.497 | +0.028 | 0.911 |
| gpt-5.4-mini-high | 0.714 | 0.701 | +0.013 | 0.894 |
| gpt-5.4-high | 0.673 | 0.709 | -0.036 | 0.875 |
| gemini | 0.553 | 0.458 | +0.094 | 0.844 |
| gpt-5.4-low | 0.551 | 0.607 | -0.055 | 0.813 |
| gpt-5.4-mini-low | 0.436 | 0.442 | -0.006 | 0.804 |
| gpt-5.4-mini-medium | 0.625 | 0.724 | -0.100 | 0.801 |

Per source, for the three raters spanning the families:

| source | n | human | gpt-5.5 | flash | pro | κ(h,gpt) | κ(h,flash) | κ(h,pro) |
|---|---|---|---|---|---|---|---|---|
| alone | 70 | 60% | 60% | 47% | 38% | 0.76 | 0.58 | 0.52 |
| exchanges | 30 | 96% | 96% | 76% | 90% | -0.03 | 0.20 | 0.47 |
| latenight | 70 | 70% | 67% | 51% | 51% | 0.57 | 0.54 | 0.49 |
| lost | 69 | 72% | 71% | 40% | 27% | 0.89 | 0.36 | 0.25 |
| pair | 70 | 58% | 27% | 25% | 30% | 0.42 | 0.40 | 0.45 |
| rewatch | 70 | 70% | 64% | 62% | 57% | 0.87 | 0.84 | 0.74 |
| transcripts | 25 | 100% | 100% | 96% | 92% | — | 0.00 | 0.00 |
| utterances | 100 | 82% | 75% | 66% | 62% | 0.74 | 0.55 | 0.51 |

Rejection rate on the human's goals, split by what would satisfy them:

| human goal, satisfied by | n | gemini | gemini-flash-high | gemini-pro | gpt | gpt-5.4-high | gpt-5.4-mini-medium |
|---|---|---|---|---|---|---|---|
| ℹ️ only — *say something* | 164 | 46% | 53% | 55% | 17% | 20% | 32% |
| 📺 only — *do something* | 164 | 10% | 10% | 10% | 8% | 9% | 12% |
| neither — absence / off-TV | 30 | 23% | 20% | 23% | 20% | 20% | 16% |

### Five readings

**Goal-presence reproduces between the human and a strong model at κ ≈ 0.71–0.73**, rising to
~0.77 once `pair` is excluded. That is a defensible number for the prior filter and the first
computed agreement figure in this study. It is *not* criterion 2: the raters saw the
definition, they share priors with the corpus that generated them (E8), and one human plus one
model is not two annotators.

**Estimate the noise floor by replication, not by one control pair.** Our designed control
gave κ 0.957, and reading the grid against it was wrong — running everything twice put the
floor at 0.801 and the median at 0.911. Two claims died on the re-run: the smallest model at
medium effort had nominally topped all thirteen raters at κ 0.724 and came back at 0.625, and
the strongest model's effort ladder had looked flat to within 0.002 and came back spread over
0.030. **One replication of one configuration is a sample, not a floor.** Run the whole set
twice; it is the same cost as adding two more raters and worth more than either.

**Replication stability tracks capability, so the weakest raters are the least readable.** The
strong cells are nearly deterministic (κ 0.99, 0.98); the small-model cells barely reproduce
(0.80). This is the reverse of what an effort ladder wants: the rungs whose differences are
most interesting are the ones whose numbers move most. Any ladder claim has to clear the
*noisier* of the two cells being compared.

**What survived both runs.** The family gap — Gemini at κ 0.51–0.55 against GPT at 0.70–0.73,
roughly 0.18 and far outside any cell's noise. Low effort crippling the smallest model
(0.436 / 0.442). A monotonic effort ladder on the mid model in both runs. And the convergence
of every competent configuration on a ceiling of κ ≈ 0.70–0.73 at 63–66% density against the
human's 72% — every capable rater short by the same margin, which is a standing disagreement
about the question rather than error to average away. **Report the ceiling, never the
ordering.**

**Two per-source rows where kappa must not be quoted.** `exchanges` and `transcripts` sit at
96–100% goal density. With almost no marginal variance kappa collapses toward zero while raw
agreement stays at 96–100%, which is the kappa paradox in its textbook form. On `transcripts`
the human and GPT-5.5 both label every item `goal`: agreement is perfect, expected agreement is
also 1, and kappa is undefined — the dash in the table is not a missing value. Report raw
agreement on those sources and omit kappa.

### What the traces showed that the labels could not

Labels record the verdict and destroy the evidence. Keeping the reply and the reasoning summary
cost ~340KB and overturned the reading we had taken from the labels alone.

From the labels, the Gemini family looked like it held a simple rule: a goal is a request for
an action on the device. It rejects 46–55% of goals satisfied by *saying* something and only
10% of goals satisfied by *doing* something, and the pattern is identical across all three
cells. That story is wrong in two ways, and only the traces show it.

**The rule is our own test 2, not a device bias.** In its own words: *"when someone says these
things while watching TV, they're not demanding an answer from the assistant… they wouldn't be
truly aggrieved if the assistant didn't respond."* Gemini Pro reaches it independently —
*"wondering 'What happened at the end of last season' is usually not a direct request to the
assistant, but thinking aloud"* — and routes addressee-ambiguity into `can't tell` rather than
`no goal`, which is why it used that category 44 times against the human's 2. Neither family is
misreading the instructions. **"Would they mind?" does not say whether wondering aloud in a
listener's direction creates an obligation**, and that is where half the corpus lives.

**It draws a distinction the taxonomy doesn't have.** *"I had to carefully distinguish metadata
questions to a TV assistant (which were goals) from plot questions (which are not)."* Both are
ℹ️-only here and sit in the same group, yet `story factual query` is rejected at ~72% and
`out-of-film factual question` at ~20%. That is a challenge to the leaf structure, not just to
the prior filter.

**The rejection rate is not a disposition — it is set per call.** Within one rater, on the same
prompt, it swings by more than thirty points:

| rater | call | ℹ️-only goals in call | rejected |
|---|---|---|---|
| gemini-flash-high | 1 | 25 | 14 (56%) |
| gemini-flash-high | 2 | 33 | 23 (69%) |
| gemini-flash-high | 3 | 34 | 19 (55%) |
| gemini-flash-high | 4 | 20 | 7 (35%) |
| gemini-flash-high | 5 | 24 | 8 (33%) |
| gemini-flash-high | 6 | 28 | 16 (57%) |
| gemini-pro | 1 | 25 | 9 (36%) |
| gemini-pro | 2 | 34 | 20 (58%) |
| gemini-pro | 3 | 33 | 17 (51%) |
| gemini-pro | 4 | 20 | 12 (60%) |
| gemini-pro | 5 | 28 | 16 (57%) |
| gemini-pro | 6 | 24 | 17 (70%) |
| gpt | 1 | 33 | 8 (24%) |
| gpt | 2 | 34 | 4 (11%) |
| gpt | 3 | 25 | 6 (24%) |
| gpt | 4 | 24 | 4 (16%) |
| gpt | 5 | 20 | 3 (15%) |
| gpt | 6 | 28 | 3 (10%) |

The reasoning summaries show the flip directly. One call: *"Even questions directed at the
assistant, if they are plot-based, are `no goal`."* Another, same rater: *"In all cases, I'm
classifying the questions as `goal`, because the assistant has an obligation to provide a
response."* The model fixes a boundary per call and applies it consistently *within* the call.
GPT shows no such spread (10–24%), so this is a property of a rater, not of the task.

Three consequences. An aggregate kappa is the wrong summary for a rater that is not
self-consistent, and it hid a bimodal one behind a tidy 0.55. **Chunking becomes a variable
rather than an implementation detail** — because the rule is set per call, which items travel
together affects their labels, and a different batch size is a different measurement. And a
rater that re-derives the boundary each call will look like it has a stable bias when averaged,
which is the most misleading possible summary.

### Keeping the evidence

Everything needed to check the numbers above is committed, so nobody has to buy the run again:

- [`llm-labels/*/*.tsv`](llm-labels/) — 13 raters × 505 units, `id` → label.
- [`llm-labels/*/traces/*.jsonl`](llm-labels/) — one record per API call: the item ids in
  the prompt, the reply verbatim, the reasoning summary where the provider returns one, finish
  reason, token usage. ~340KB for the whole set.
- [`llm-labels/units-win.txt`](llm-labels/units-win.txt) — the exact rater input, context blocks
  included.
- [`llm-labels/presencev2/`](llm-labels/presencev2/) — the first pass, kept
  because it is the other half of every replication figure.
- [`revisions/v1-open-coding/labels.json`](revisions/v1-open-coding/labels.json), [`revisions/v2-card-sort/grouping.json`](revisions/v2-card-sort/grouping.json) — the human labels
  and the card sort.

**Store the fields a person would read, not the response object.** Gemini returns a ~41KB
opaque `thoughtSignature` per call — provider-internal state for continuing a conversation,
inspectable by nobody. Persisted naively it was 96% of the payload; the traces went from 498KB
to 24KB for that rater with strictly more that is readable in them.
[`slim_traces.py`](slim_traces.py) normalizes old records to the same shape, idempotently.

## 5. Reproduction

**Now human-coded, not just agent-labelled** — the 25 goals, their satisfaction conditions,
the empty both-true cell, and ⏰. One coder, so no agreement figure at the leaf layer.

**Expected to reproduce** — found by two or more independent agents, or by agents with no
knowledge of the hypothesis: register determines the goal space (E6) · the prohibition
family and its distinctness from positive goals · contested goals in a two-person room
(both `pair` labelers, same lines) · listener-directed goals in every situation · three
trigger kinds for delegated watching · the both-flags-true cell · goal density varying by
situation · intelligibility distinct from loudness. Do **not** reuse the old per-situation
density figures: `pair` is contaminated by E11, and the human pass disagrees with the agent
labelers on the base rate everywhere (§4).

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

**Agreement, and what it covers.** §4 reports it: **κ ≈ 0.71–0.73 between the human and any
competent model on goal-presence, ~0.77 excluding `pair`**, against a replication floor of
κ 0.801–0.990 measured by running all thirteen raters twice. Regenerate rather than quoting from
memory — [`agreement.py`](agreement.py) reads the label files directly, and every table in §4
was produced from them. Both runs, the traces, and the exact rater input are committed (§4,
*Keeping the evidence*), so the figures can be rechecked without paying for the run again.

Three limits on what that buys. It measures the prior filter, **not** the 25 leaves: those come
from a single human coder, so criterion 2 is unmet at the layer the taxonomy actually lives
on, and E5's unit mismatch still blocks a span-level figure among the original agent labelers.
The LLM raters are not independent of each other in the way criterion 2 intends — they share
training-data priors (E8), which the measurement itself demonstrates, since two cells of one
family agreed with each other more than either agreed with the human. And the residual is
**systematic, not random**: every capable rater is short of the human by the same ~7 points of
density, so the ceiling at κ ≈ 0.71–0.73 is a standing disagreement about the question rather
than noise to be averaged away. The traces name the disagreement — whether wondering aloud in a
listener's direction creates an obligation — and nobody has yet adjudicated it. That is a hole
in the definition, not a defect in the raters.

**A second human open-coding pass over the same 505 units remains the cheapest thing that
would change how much weight the taxonomy carries.** The instrument for it already exists;
what it needs is a person who has not seen the answer.

**The coded taxonomy supersedes the familiarization one where they disagree.** Familiarization
ended with 19 goals in 3 regions named after satisfiability; coding produced 25 in 5 groups
that cut differently and dissolved two of the three regions. Both are recorded, because the
gap between them is this study's main result about its own method: an agent handed a
definition reproduces the definition's shape, and a human handed the same definition and no
categories does not. That gap is the reason familiarization can't be the last step — not a
reason to skip it.

## 6. Generating cases from the taxonomy

Two stages past the coding, and the first use of the taxonomy for something other than
describing the corpus. **⑩ generates evaluation cases from the codebook; ⑪ reviews them
blind.** The pair is a loop: ⑪ finds defects in ⑩, and — this is the part worth having —
it also finds defects in the *codebook*, because generation stresses boundaries the corpus
never happened to contain.

**⑩ Generate the label first and the sentence from it.** Hand-authoring a case gives you an
utterance and leaves you to label it, which is the same annotation problem again at a smaller
scale. Sampling slot values, deriving the expected outcome from those slots, and only then
filling a syntactic frame gives all three at once — and the label cannot drift from the
sentence, because the sentence was derived from the label.
[`generate.py`](generate.py) does this in three layers:

- **grammar** — slots plus several frames per leaf, so the same meaning appears in
  structurally different sentences;
- **mutation** — surface transforms that must preserve the label, composed at most one per
  family (two ASR corruptions on a short utterance stop being a recognition error);
- **retrospective expansion** — [arXiv 2607.20734](https://arxiv.org/abs/2607.20734): place
  the generated case as the *final* turn and synthesise history backwards through argument
  reveal, argument revision and function switch. Because the last turn is the anchor by
  construction, the expected outcome computed in layer one still scores it. Their three
  transitions land on three of our open problems — reveal is goal elicitation, revision is
  the user who does not yet know what they want, and switch produces a goal boundary with a
  known cut point.

**Every transform must validate its own output.** Three of the four defect classes below are
the same failure: a transform that fired without checking what it produced.

**⑪ Review blind, and make the blindness structural.** The reviewer sees the turns and nothing
else — no label, binding, group, mutation name or transition tag in the page, with the answer
key written to a file the app never loads ([`build_review.py`](build_review.py)). Hiding the
labels in the UI is not enough; they must be absent from the payload, or the review is only as
blind as the reviewer's willingness not to look.

**Score the generator, not the person.** A disagreement means the case is suspect — either the
utterance does not express the goal it was built from, or the label is wrong.
[`score_review.py`](score_review.py) reports it as a bug list. Where the human *agrees*, the
case is well-formed and the label recoverable, so a model that misses it is wrong rather than
unlucky; that is what makes the set usable as an eval at all.

### What three rounds found

101 general cases, then 72 targeted at the first round's fixes, then 24 in a matched design.
Recovery went 85% → 88%, but the useful number is per-group: by round two every group except
the adversarials was at or near 100%, which is what let round three be 24 cases instead of
another hundred.

**Generation finds codebook boundaries the corpus never stressed.** `"who's the man in the
grey coat"` was generated as `actor identification` and a blind router assigned it
`immediate factual query` 4/4 — while frames naming an actor went 0/4 the other way. The
codebook is right and the generator was wrong: an unspecified *who is that* defaults to the
**character**, and asking who a character is is an immediate-level film query. The corpus never
forced the distinction because it never contained a matched pair. The fix produced one: same
referent, one discriminating word, both leaves in the same blind set.

**Some transforms cannot change the label, and the codebook says so.** Conditions are
**agent-neutral outcome states** — *"the desired loudness is achieved"*, not *"Rumi achieves
it"*. So a transform that changes **who acts** cannot flip the label: the speaker could still
tell, and would still mind. `"tell your brother to turn the sound up"` kept its goal 4/4 and
0/3 across two rounds. Only a transform that changes whether the outcome is *wanted* can flip
it — self-cancellation, hypothetical mention, reporting a request not made, all of which held.

**A vocative is the exception, and only for kin.** A first name does not remove the goal
(0/3 in a matched design), but *mum* / *dad* does — 8/9, across both 📺 mutate leaves (3/3) and
ℹ️ query leaves (5/6), so it is not confounded with the facet. A known parent/child relation
selects the addressee in a way a first name does not. This began as the coder's unprompted
n=1 remark and survived a round designed to kill it.

**Labelled negatives are the payoff.** Goal *presence* is the weakest thing this study
measures (κ ≈ 0.53 at stage ⑨), and the corpus contains few `no goal` cases anyone is confident
about. Building a negative *from* a positive gives certainty by construction. One of them also
produced the label the corpus could not: reported speech — `she just said "turn it up"` — drew
`can't tell` 4/4, twice, so quoting a request is a **`can't tell` generator**, which is the one
answer we had no way to synthesise.

<details><summary><b>Errata E14–E18</b> — the generation stages</summary>

**E14 · Shared vocabulary reunited two banks that were deliberately split.** Label-preserving
and label-changing transforms live in separate sets precisely so one cannot be mistaken for the
other. That did not prevent `"hey, "` appearing in both — as an address term in one and a
third-party vocative in the other — so one surface form carried two opposite expected labels,
and a blind router recovered the original goal 3/3. Splitting the *sets* is not enough; the
**vocabulary** must be named constants with a disjointness assert at import. Inline literals
make the collision invisible.

**E15 · Transforms that do not validate their own output.** A pronoun substitution produced
`"who's him"` (object case in subject position). A clause trim produced `"rewind to where
charlie who wears a name badge"` — it cut at the comma and took the relative clause, leaving
the main predicate behind. A keyword compressor produced `"the bit with plunked and
stanchions"`, having selected the *longest* words, which is a proxy for rarity and therefore
games the uniqueness check it was supposed to pass. In each case the transform fired and
emitted; none checked whether the result was still a sentence, still unique, or still the same
meaning. **A transform that cannot reject its own output will emit unanswerable cases and
report them as coverage.**

**E16 · Frames sampled independently of the values they must combine with.** Five occurrences
before it was treated as the default case: a character description paired with another
character's actor; a flip frame paired with the wrong `asked_for`; a degree slot that had to
sit both before and after its adjective; a politeness prefix on a declarative
(`"could you thirty seconds back, please"`); and a lookup key used as a noun phrase
(`"what's the how far in we are"`). **Co-variation is the default assumption in a grammar, not
the exception** — if a frame is valid for only some slot values, the frame and the values are
one choice.

**E17 · Compression must be re-checked for uniqueness, not just applied.** Shortening a
retrieval query can destroy the referent, which makes the case *unanswerable* rather than
*harder*. A third to a half of the most-compressed queries fail this check and are discarded.
Discarding them silently is the correct behaviour; emitting them would look like a hard test
set and measure nothing.

**E18 · Some cases have no label, and must not be scored.** A non-kin name vocative split the
coder 2/6, inconsistently within the same name, and no rule separates the two halves. Asserting
a label in either bank would manufacture agreement or disagreement that is not there. Such
cases are still worth generating — they are exactly where one wants to ask whether models split
the way a human does — but that is a **distribution** question, not an accuracy question, and
they are excluded from every percentage. A third bucket is cheaper than a wrong label.

</details>

### What the generated set does not cover

Five leaves have grammars. The `judge-sufficiency` class is deliberately absent: its conditions
assert a change in the user's head with no referent to check against, so generating cases there
would produce fixtures with no verdict ([`evals.md`](evals.md)). `can't tell` has no generator
of its own beyond the reported-speech route, and certainty by construction is the one thing that
label cannot have. And the seek cases inherit their source's defects — some MAD-eval
transcription is ungrammatical (`"Jeep thrown up on a cubicle"`), which puts a floor on how
natural the retrieval queries can read.
