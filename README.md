# The Remote

**To run any of this:** [`RUNBOOK.md`](RUNBOOK.md) — fresh clone to data, in order.


A person is on a couch, watching something, and says what they want out loud. The Remote
is whatever has to be true for that to work.

**"Remote" is a dangerous name.** It selects for exactly the goals a keypad could hold.

- [`methodology.md`](methodology.md) — how this was derived, and how to redo it
- [`corpus/`](corpus/) — viewable corpus: personas, utterances, rollouts, goal groups
- [`corpus-raw/`](corpus-raw/) — unedited subagent output

---

## What people want, and who we're competing with for it

Everything said to a voice in a TV room lands in one of five groups. They don't have the
same competitor, and two of them have none.

1. **Navigation** (36%) — *"back ten seconds."* *"Play the one with the cop and the twins."*
   Getting to a place: in the timeline, in the interface, in the catalogue.
2. **Question while watching** (27%) — *"who's that?"* *"what did he just say?"* Satisfiable
   only by speaking, and structurally impossible for a keypad. This is the product.
3. **Companion-ness** (17%) — *"what do you think?"* *"are you always listening?"* About *us*
   rather than about the television.
4. **Mutate watching experience** (14%) — *"turn it up two."* *"subtitles, but not the ones
   with the noises."* A property of the presentation takes the value they wanted.
5. **Avoid doing something** (5%) — *"don't tell me."* *"shh."* Satisfied by absence.

**Groups 1 and 4 are a race against a keypad, and the keypad is faster.** Together they're
about half of everything asked, we can't win them on speed, and we lose them by being
surprising rather than by being unintelligent. Groups 2 and 3 are 44% and no remote can
serve them at all — that is the entire reason to build this. Group 5 is the one where doing
nothing is the whole job.

<details>
<summary>Why Companion-ness isn't scope creep</summary>

Generate speech aimed at an obviously inanimate gadget and you get groups 1 and 4 and
almost nothing else. Generate speech aimed at a voice that might understand and whole
classes appear — holding a spoiler, catching someone up, watching for something while they
sleep, being asked whether you actually know or are just being agreeable.

Companion-ness is goals about *us*: being asked for an opinion at all (the largest single
goal in the group), evidence that we perceived the thing they meant, what we are and what
we keep, and what we can actually do. It shows up in every situation we've looked at. It
isn't adjacent-product creep — it's an unavoidable consequence of being addressable. A
wrong answer to *"are you always listening"* is a betrayal, not an error.

It's also the only group defined by what the person comes to **believe about us** rather
than by what changes in the world, which is why it's the one group whose members don't
share a satisfaction shape.

</details>

## What a goal is

> **Definition: Goal**
> Something the person holds us responsible for bringing about, or for refraining from —
> statable as a condition they'd recognise as met, _without_ naming any mechanism.

Two tests, both required: (1) could they tell? and (2) would they mind if it was untrue?

*"It's freezing in here"* has a goal. *"My tea's gone cold, that's on me"* does not — the same
shape of complaint, but the second declines to hold anyone responsible.

<details>
<summary>Why this definition</summary>

The obvious alternative defines a goal as a *change in the world* somebody wants. That
cannot express the many things people ask us **not** to do — and those turn out to be a
large, structured part of what gets said. It also cannot express two people in one room
wanting incompatible things, a request whose action is left entirely to us (*"if I go quiet,
just… you know"*), or a question about the listener rather than about the television.

The tea pair above is the case that convinced us: no change-in-the-world definition
separates those two lines, because the difference is entirely about who is on the hook.

**Whether there is a goal at all is a separate question from which goal it is**, and it has
to be answered first. Commentary and talk aimed at someone else in the room are the
*complement* of everything below — between a quarter and a half of what's said, depending on
the situation and on who is doing the labelling.

**Not a goal:** the latent variable that predicts what someone does next. That is
unfalsifiable by construction — any subsequent action can be explained by positing some
goal it served.

</details>

## Every goal is an outcome or a prohibition

> **Outcome** — a condition to bring about. *"Turn it up two."* Includes
> negatively-phrased asks about the television: *"stop after one more episode"* constrains
> playback, so it's an outcome.

> **Prohibition** — a constraint on our conduct, not the TV
> — speaking, intervening, taking initiative, acting on something already said.
>
> *"Don't tell me anything."*

Note: A **preference** is either of those, true over all time. It is time-invariant and
indexed to a kind of interaction rather than to a moment.
*"Never spoil anything for me"* is a prohibition held permanently; *"always skip the
intro"* is an outcome held permanently. Test: if the same interaction recurred next week,
would it still apply? Something said mid-session ≠ momentary — *"don't do it every time, it kills
it"* is already permanent when uttered.

Failing an outcome/prohibition is a failure in the moment. Failing a preference is a failure of memory.

<details>
<summary>Prohibition shapes, and the edge between outcome and prohibition</summary>

**Two shapes survive labelling:** don't say anything for a while · don't change anything on
screen for a while. Both are *durations*, not single refusals — which is what makes them
hard: the goal is live until something releases it.

A prohibition is released explicitly — *"don't explain it, I'll figure it out"* followed
later by *"okay now explain it."*

**Edge:** *"don't play the next one"* is a prohibition if *we'd* be the one
starting it, and an outcome if the platform autoplays and we're asked to prevent that. Same
words, different kind depending on who the actor is.

</details>

## Two questions decide what satisfies a goal

**Does it mutate the TV? Does information come back?** The two answers are independent, so
there are four cells rather than a spectrum. Instance counts, on 400:

| | information comes back | doesn't |
|---|---|---|
| **mutates the TV** | **0** | 189 — *"turn it up two"* |
| **doesn't** | 176 — *"who's that?"* | 35 — *"don't explain it, I'll figure it out"* |

**Which cell a goal lands in decides who we're competing with.** Mutation-only is a race
against a keypad, and the keypad is faster. Anything that speaks back is something no remote
can do at all — that is the entire reason to build this. And the last cell is where doing
nothing is the whole job.

A third question turns out to be independent of both: **⏰ is it satisfied at a later moment
than this one?** 31 instances are. It behaves unlike the other two — 📺 and ℹ️ are properties
of the goal, while the same goal is sometimes immediate and sometimes deferred, so ⏰ is a
property of the *asking*.

<details>
<summary>The both-true cell is empty, and one cell breaks the polarity rule</summary>

**Nothing lands in 📺✅ ℹ️✅.** Not one instance in 400, across three passes of cleanup. The
cell is coherent — *take me back to that scene and tell me what I should be noticing* would
sit in it, and neither half alone would satisfy it — but nobody in this corpus asked for it.
Treat it as a hypothesis, not a finding.

Under-determined asks are why it's easy to think the cell is populated. *"Did I miss
something?"* could be settled purely by telling them — *"nothing, he just pulled a gun"* — or
purely by taking them back to it. It has no cell until disambiguated, and **doing both is
worse than doing one.** A single clarifying turn settles it:

> **Them.** What did he say?
> **Us.** Should I rewind?
> **Them.** No.
> **Us.** He said …

**The polarity rule doesn't survive contact with the data.** 📺 NAND ℹ️ was supposed to
derive *prohibition*, but 15 of the 35 instances in that cell are **external mutation** —
blinds down, lights off. Those are outcomes; they mutate something that isn't the
television. So either 📺 has to mean "mutates the world" rather than "mutates the TV," or
polarity is a third stored fact and not derivable. The 20 genuine prohibitions are satisfied
by **absence**, which is why they have no non-negative equivalent: they constrain our
conduct, and non-conduct is necessarily neither a mutation nor a reply.

</details>

## Goal taxonomy

Group → goal, two levels. The classifiers are per-goal badges, never branches.

**📺** mutates the TV · **ℹ️** information comes back · **⏰** satisfied at a later moment, not this one · **✅** yes · **❌** no

25 goals in 5 groups, over 400 goal-instances drawn from 367 goal-bearing units of 505. A unit carrying two goals counts in both, so the group totals sum to more than the units.

| Group | Share | Goals |
|---|---|---|
| **Navigation** | 36% | timeline nav · meta nav · scheduled player/meta nav · content discovery · cross-device nav · scheduled player mutation |
| **Question while watching** | 27% | story factual query · immediate factual question · out-of-film factual question · film level factual query · recap or explanation · actor identification · player info |
| **Mutate watching experience** | 14% | adjust volume · subtitles setting (player state edit) · adjust brightness (adjust device setting) · adjust device setting |
| **Companion-ness** | 17% | viewpoint query · external mutation · embodiment/perception query · rumi capabilities query · invitation to perception · speech style |
| **Avoid doing something** | 5% | shut up · don't mutate tv |


<details>
<summary>The tree</summary>

```mermaid
flowchart LR
  G0["Navigation"]
  G0 --> G0_0["timeline nav<br/>📺✅ ℹ️❌"]
  G0 --> G0_1["meta nav<br/>📺✅ ℹ️❌"]
  G0 --> G0_2["scheduled player/meta nav<br/>📺✅ ℹ️❌ ⏰"]
  G0 --> G0_3["content discovery<br/>📺❌ ℹ️✅"]
  G0 --> G0_4["cross-device nav<br/>📺✅ ℹ️❌"]
  G0 --> G0_5["scheduled player mutation<br/>📺✅ ℹ️❌ ⏰"]
  G1["Question while watching"]
  G1 --> G1_0["story factual query<br/>📺❌ ℹ️✅"]
  G1 --> G1_1["immediate factual question<br/>📺❌ ℹ️✅"]
  G1 --> G1_2["out-of-film factual question<br/>📺❌ ℹ️✅"]
  G1 --> G1_3["film level factual query<br/>📺❌ ℹ️✅"]
  G1 --> G1_4["recap or explanation<br/>📺❌ ℹ️✅"]
  G1 --> G1_5["actor identification<br/>📺❌ ℹ️✅"]
  G1 --> G1_6["player info<br/>📺❌ ℹ️✅"]
  G2["Mutate watching experience"]
  G2 --> G2_0["adjust volume<br/>📺✅ ℹ️❌"]
  G2 --> G2_1["subtitles setting (player state edit)<br/>📺✅ ℹ️❌"]
  G2 --> G2_2["adjust brightness (adjust device setting)<br/>📺✅ ℹ️❌"]
  G2 --> G2_3["adjust device setting<br/>📺✅ ℹ️❌"]
  G3["Companion-ness"]
  G3 --> G3_0["viewpoint query<br/>📺❌ ℹ️✅"]
  G3 --> G3_1["external mutation<br/>📺❌ ℹ️❌ ⏰"]
  G3 --> G3_2["embodiment/perception query<br/>📺❌ ℹ️✅"]
  G3 --> G3_3["rumi capabilities query<br/>📺❌ ℹ️✅"]
  G3 --> G3_4["invitation to perception<br/>📺❌ ℹ️✅"]
  G3 --> G3_5["speech style<br/>📺❌ ℹ️✅"]
  G4["Avoid doing something"]
  G4 --> G4_0["shut up<br/>📺❌ ℹ️❌"]
  G4 --> G4_1["don't mutate tv<br/>📺❌ ℹ️❌"]
```

</details>

<details>
<summary>Every goal, with its satisfaction condition</summary>

Conditions are as written during labelling, lightly copy-edited. Provenance per instance in [`revisions/v1-open-coding/labels.json`](revisions/v1-open-coding/labels.json); the grouping is [`revisions/v2-card-sort/grouping.json`](revisions/v2-card-sort/grouping.json); [`consolidate.py`](consolidate.py) derives this table from the two.

| Goal | 📺 | ℹ️ | ⏰ | n | Satisfied when |
|---|---|---|---|---|---|
| timeline nav | ✅ | ❌ | · | 79 | the player reaches a desired point in the timeline |
| meta nav | ✅ | ❌ | · | 27 | the user navigates to a desired something outside of the player (e.g. a search screen, synopsis, etc) |
| scheduled player/meta nav | ✅ | ❌ | 20 | 20 | the player navigation (e.g. resume, "are you still there?") desired is taken at the desired condition |
| content discovery | ❌ | ✅ | · | 14 | the user learns about a desired film / piece of content while not watching it |
| cross-device nav | ✅ | ❌ | · | 3 | the action desired is taken on a different device on their TV (e.g. vcr/xbox/pc) |
| scheduled player mutation | ✅ | ❌ | 2 | 2 | the player enters a desired state at the desired point in the future |
| story factual query | ❌ | ✅ | · | 22 | the user learns a desired fact about the story |
| immediate factual question | ❌ | ✅ | · | 21 | the user knows something asked about the immediate scene/shot/line/sound |
| out-of-film factual question | ❌ | ✅ | · | 20 | the user learns the desired fact that's not based in or about the film |
| film level factual query | ❌ | ✅ | · | 17 | the user knows a fact about the film as a whole (e.g. production date, box office revenue, casting) |
| recap or explanation | ❌ | ✅ | · | 12 | the user receives sufficient information to sensemake the current point in the story + to continue watching |
| actor identification | ❌ | ✅ | · | 10 | the viewer learns who is the actor behind a character on screen |
| player info | ❌ | ✅ | · | 7 | the user knows the correct state of the player (e.g. subtitles language, timeline state, dub language, dub original, streamer platform) |
| adjust volume | ✅ | ❌ | · | 32 | the desired loudness is achieved |
| subtitles setting (player state edit) | ✅ | ❌ | · | 13 | the subtitles setting is set as the user desired (language, on/off, original/non-original) |
| adjust brightness (adjust device setting) | ✅ | ❌ | · | 11 | the TV is adjusted to be the right brightness |
| adjust device setting | ✅ | ❌ | · | 2 | the user's desired device property is set |
| viewpoint query | ❌ | ✅ | · | 30 | the user hears a viewpoint that a hypothetical Rumi viewer might think |
| external mutation | ❌ | ❌ | 9 | 15 | the desired change in an external system is met (window blinds down, smart lights on/off) |
| embodiment/perception query | ❌ | ✅ | · | 10 | the user gets evidence that Rumi has a body through nuanced evidence |
| rumi capabilities query | ❌ | ✅ | · | 6 | the user learns whether rumi has the desired user-facing affordance |
| invitation to perception | ❌ | ✅ | · | 5 | the user receives proof that Rumi has perceived the thing they want Rumi to perceive |
| speech style | ❌ | ✅ | · | 2 | rumi's spoken audio is in a desired style (voice/diction/syntax/etc) |
| shut up | ❌ | ❌ | · | 11 | rumi DOES NOT say something at a time for a duration |
| don't mutate tv | ❌ | ❌ | · | 9 | the user sees no mutation on the screen for the prescribed period |

</details>

## Design commitments

- **The user narrates; they don't command.**
- **The content has coordinate systems.**
- **The room is shared.**
- **Wrong costs more than nothing.**
- **Not acting is a valid output.**

<details>
<summary>The user narrates; they don't command</summary>

Imperative phrasing can't be required, and narration is under-determined. *"I missed what
he said"* could want a rewind, the line repeated, captions on, or nothing at all — it may
be banter. Choosing among those is the work, and it isn't a parsing problem.

</details>

<details>
<summary>The content has coordinate systems</summary>

Time is one of several. Scenes, events, people, places, dialogue and episode structure are
all addressable, and people mix them freely inside a single sentence. A system that only
indexes time can't hear most of what's said to it.

</details>

<details>
<summary>The room is shared</summary>

Most speech near the TV isn't for us, and acting on it is worse than missing it. In a
two-person room roughly two-thirds of lines are aimed elsewhere. People often mark this
themselves — *"I'm asking the room," "I wasn't talking to you"* — which is the cheapest
ground truth available for the hardest call we face.

</details>

<details>
<summary>Wrong costs more than nothing</summary>

A wrong action destroys what someone was enjoying and hands them recovery work. A
*confident* wrong action is the worst failure mode we have — worse than a visible failure,
because fluency is not correctness and a smooth wrong answer doesn't get checked. Some
errors are unrecoverable: a spoiler can't be taken back.

</details>

<details>
<summary>Not acting is a valid output</summary>

Three of the four things we can do involve no mutation. We can ask — but only if a single
reply would resolve it; a clarifying question whose answer we couldn't act on spends the
person's turn and returns nothing. We can say we can't. We can stay silent, which for a
prohibition is the whole job. What is never acceptable is the silent no-op: doing nothing
while appearing to have tried is indistinguishable from being broken.

</details>

## Non-goals

Smart-home, timers, weather, music, DVR, purchases, account management — around 6% of
in-session goals. What we owe them is a fast honest decline, not a feature and not silence.

**Presence in the room is not on this list.** It reads adjacent and isn't: it shows up in
every situation we've looked at, and a wrong answer to *"are you always listening"* is a
betrayal rather than an error.

## How we'd know it's working

Every metric is defined by **what was asked and what then happened in the world** — never
by which internal command was selected. Command-slot accuracy is the reward-hacking
metric: it can read high while the product is unusable, because it measures agreement with
our own parser rather than with the person.

**What varies — and therefore what "correct" means:**

<details>
<summary><b>Criterion type</b> — "correct" is not one shape</summary>

*Exact-match within tolerance* fits an absolute seek and almost nothing else.
*Set-membership* fits getting past unwanted content: any landing point after the passage
passes. *Monotone* fits vague magnitude — *"further back"* need only exceed last time, so
there is no target to miss. *Trajectory* fits a negotiation: the question is whether
*"brighter / too bright / back how it was"* converges, not whether any single step was
right. *User-refereed* covers conditions only they can check — did the dialogue become
intelligible, was the recap sufficient. *Correct-non-action* covers prohibitions, where
the pass condition is that nothing happened.

Defaulting the whole surface to exact-match is the error: it fits the 📺 half and scores
the ℹ️ half as failure.

</details>

<details>
<summary><b>Referent burden</b> — how much has to be resolved before anything can happen</summary>

None (*"turn it up two"*) · deictic (*"pause here"*, *"this scene"*) · anaphoric
(*"what did **he** say"*) · semantic-retrieval (*"when she broke the sound barrier"*) ·
structural (*"skip the intro"*) · shared-nickname (*"the bit right before the thing with
the car"*).

These fail in unrelated ways, so collapsing them into one "hard reference" bucket hides
which mechanism is broken. The last two are the ones a keypad user never needed, and the
ones that assume we know the content as well as they do.

</details>

<details>
<summary><b>Cost of being wrong</b> — errors are not one unit each</summary>

Free — a volume nudge, instantly renudged. Recoverable — a wrong seek; annoying, and they
can say *"no, further back."* Session-ending — powering off mid-film. Lossy — a relaunch
that drops playback position, where the cost is work they already did. Unrecoverable — a
spoiler, which cannot be taken back by any subsequent action.

Any aggregate accuracy figure that weights these equally is meaningless, and will be
optimised in the wrong direction.

</details>

<details>
<summary><b>Observation dependence</b> — latency is a correctness property, not a nicety</summary>

For relative operations the correct answer changes while we compute it. *"Back thirty
seconds"* is defined against the position at the moment they spoke; if we read position
late, or the read is stale, we land somewhere they didn't ask for and no amount of correct
arithmetic fixes it. The same applies to *"pause here"* — *here* moves.

This is why a correct-but-late action is a genuine failure rather than a slow success.

</details>

<details>
<summary><b>Denominators</b> — some rates aren't per utterance</summary>

False activation — acting on speech that was never addressed to us — is measured per
**hour of watching**, not per utterance, because the utterances that cause it aren't in the
numerator of anything. It is invisible in any utterance-denominated rate, and it is the
failure most likely to make someone stop talking to us at all.

Silent no-ops have the same problem: they leave no trace to divide by.

</details>

**Consequences:** attribute per stage instead of publishing one pass rate · weight by cost
of being wrong · score non-action and honest declines as **passes** · report latency
percentiles beside correctness.

<details>
<summary>Where labels could come from</summary>

Best first:

1. **A voice action followed by a manual correction.** The correction reveals the true
   target — direction and magnitude. It is the only self-labelling mechanism available for
   ℹ️ goals, where nothing about the device state tells us whether the answer was right.
2. **Repair adjacency** — a second utterance aimed at the same goal within N seconds is a
   near-certain failure label, and needs no knowledge of the content.
3. **Cross-install consensus** — same title, similar utterance, many households; the modal
   landing point is a pseudo-label. Only meaningful for ℹ️ goals, and the only route to
   per-title coverage that doesn't require hand-authoring every title.
4. **Acceptance by silence** — landed, then kept watching without correcting. Weak
   individually, and the only label we get for successes.

</details>

<details>
<summary>Two traps in measuring this</summary>

**Abandonment is an outcome, not an intent.** Reaching for the plastic remote is evidence
that some goal went unsatisfied through us — but it is not itself a goal, session
boundaries are undefined, and nothing yet separates *we failed* from *they stopped for
unrelated reasons*. Plausibly it is sometimes the intended path: people ask out of habit
while already reaching for the phone. Instrument for it; don't report it as a quality
score.

**Capitulation looks like goal revision.** *"Skip the ad"* → *turn everything off.*
*"Screen-mirror my phone"* → *just play something else.* That is a surrender with a
consolation prize, not a changed mind, and a naive completion metric scores the
consolation as a success on the very interaction where we failed hardest. The tell is that
the final ask is unrelated in kind to the first.

</details>

## Open questions

1. **How is a preference acquired?** The test is recurrence-invariance, but people state
   preferences inside one specific interaction. Wrong in either direction is bad:
   forgetting a real preference, or permanently generalising a passing mood. This is the
   one that blocks real work.
2. **What expires a prohibition nobody releases?** Every case we have was released
   explicitly. *"Quiet, this is the bit"* plausibly ends when the bit ends; *"don't tell me
   anything"* plausibly ends with the film. Neither was ever said.
3. **What does surfacing a contested goal actually look like?** We commit to not silently
   picking a winner between two people, and have not said what the alternative sounds like
   in a room where both are waiting.
4. **Subtitle language and audio track are in the taxonomy and impossible on the current
   transport.** Either the transport grows or the goal goes unmet; there is no third option.
5. **How is a sustained operation specified, evaluated, and interrupted?** *"Five-x until I
   stop recognising stuff."* Termination *is* the behaviour, and nothing in the model
   admits an action still in progress.
6. **What is the third outcome called, and how is it scored, when a request is *undefined*
   for the content in play** — seeking a live stream, absolute time in an episodic series?
   Undefined is distinct from failed, and averaging them together sends us tuning the wrong
   thing.
7. **Do the goals people state change once they learn what we can actually do?** Every
   corpus we have assumes uncertainty about us, and that uncertainty is what made
   Companion-ness appear at all.
8. **Is Companion-ness a group or the core category?** It's the only one defined by what the
   person infers about us rather than by what changes, and its members don't share a
   satisfaction shape. Either it's mis-grouped or it's the thing the other four hang off.

## What's evidence and what isn't

The structure above comes from synthetic corpora, familiarized by agents and then open-coded
by one human; `methodology.md` has the loop and its failures. **No human has said any of
these things.**

<details>
<summary>Line by line</summary>

**Corpus-backed.** The goal definition and its two tests · the 📺/ℹ️ questions and the four
cells · ⏰ as a third independent question · the 25 goals and their satisfaction conditions ·
the prohibition family and its two surviving shapes · contested goals · the three trigger
kinds for delegated watching · goal presence as a prior question · goal density varying by
situation · dialogue intelligibility as distinct from loudness.

**Corpus-backed negative results.** Nothing occupies 📺✅ ℹ️✅ · polarity is *not* derivable
from 📺 and ℹ️, because external mutation falsifies it.

**Asserted, not tested.** The five-group split — one person's card sort, not a replicated
finding · the criterion types · the two measurement traps · everything in Open questions.

**Three caveats that matter.** All corpora were generated by the same model family that
later labelled them, so some agreement may reflect shared priors rather than real
structure. The 25 goals come from **one** human open-coding pass over 505 units, so there is
no inter-annotator agreement figure for them. And that pass disagrees with the agent
labelers on goal density in a two-person room — 58% against their 26% — which means at least
one of the two is wrong about the most basic quantity in the study.

</details>
