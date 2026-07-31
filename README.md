# The Remote

A person is on a couch, watching something, and says what they want out loud. The Remote
is whatever has to be true for that to work.

**"Remote" is a dangerous name.** It selects for exactly the goals a keypad could hold.

- [`methodology.md`](methodology.md) — how this was derived, and how to redo it
- [`corpus/`](corpus/) — viewable corpus: personas, utterances, rollouts, goal groups
- [`corpus-raw/`](corpus-raw/) — unedited subagent output

---

## Three regions of what people want

Everything said to a voice in a TV room lands in one of three places. They are three
different products, with three different competitors.

1. **TV control** — *"turn it up two."* *"Play that show we started last week."* Satisfiable
   without our saying a word. A keypad already does this, faster and more reliably than we
   will. We lose here by being slow or surprising, never by being unintelligent.
2. **Understanding what's on screen** — *"who's that?"* *"why'd he do that?"* Satisfiable only by speaking.
   Roughly half of what gets asked, and structurally impossible for a keypad. This is the
   product.
3. **Presence in the room** — *"are you always listening?"* *"What do you think?"* Also only
   by speaking, about 5% of goals, and about *us* rather than about the television.

<details>
<summary>Why these three, and why the third isn't scope creep</summary>

Generate speech aimed at an obviously inanimate gadget and you get region 1 and nothing
else. Generate speech aimed at a voice that might understand and whole classes appear —
holding a spoiler, catching someone up, watching for something while they sleep, being
asked whether you actually know or are just being agreeable.

Region 3 is goals about *us*: presence, nature and scope ("are you always listening"),
honesty ("do you actually know or are you being agreeable"), company ("are you bored
sitting through this with me"), and being asked for an opinion at all. It shows up in every
situation we've looked at. It isn't adjacent-product creep — it's an unavoidable consequence
of being addressable at all. A wrong answer to "are you always listening" is a betrayal, not
an error.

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
*complement* of everything below — in a two-person room, about two-thirds of what's said.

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

**Six shapes:** don't tell me · don't speak now · don't act on what I just said · don't
intervene at all · don't perform that skip · don't ask first, just do it.

A prohibition is released explicitly — *"don't explain it, I'll figure it out"* followed
later by *"okay now explain it."*

**Edge:** *"don't play the next one"* is a prohibition if *we'd* be the one
starting it, and an outcome if the platform autoplays and we're asked to prevent that. Same
words, different kind depending on who the actor is.

</details>

## Two questions decide what satisfies a goal

**Does it mutate the TV? Does information come back?** The two answers are independent, so
there are four cells rather than a spectrum.

| | information comes back | doesn't |
|---|---|---|
| **mutates the TV** | *"go back to that scene and tell me what I missed"* | *"turn it up two"* |
| **doesn't** | *"who's that?"* | *"don't explain it, I'll figure it out"* |

**Which cell a goal lands in decides who we're competing with.** Mutation-only is a race
against a keypad, and the keypad is faster. Anything that speaks back is something no
remote can do at all — that is the entire reason to build this. And the empty cell is where
doing nothing is the whole job.

The two questions also *determine* whether a goal is an outcome or a prohibition, so
polarity isn't a third independent axis:

- 📺 **OR** ℹ️ → ✅ outcome
- 📺 **NAND** ℹ️ → ❌ prohibition

<details>
<summary>The top-left cell requires both — under-determined asks aren't in it yet</summary>

A goal is in the top-left cell only if satisfying it takes **both** a mutation and
something said. Commentary over the media is the clear case: take me back to that scene
*and* tell me what I should be noticing. Neither half alone satisfies it.

An utterance like *"did I miss something?"* does **not** belong there. It could be settled
purely by telling them — *"nothing, he just pulled a gun"* — or purely by taking them back
to it. It has no cell until it's disambiguated into ℹ️-only or 📺-only, and **doing both is
worse than doing one.** That's what the clarifying turn is for, and it counts as legitimate
because a single reply settles it:

> **Them.** What did he say?
> **Us.** Should I rewind?
> **Them.** No.
> **Us.** He said …

The empty cell is satisfied by **absence** — no mutation, nothing said. That is why
prohibitions have no non-negative equivalent: they constrain our conduct, and non-conduct is
necessarily neither a mutation nor a reply.

</details>

## Goal taxonomy

Region → group → goal. Every leaf states both answers explicitly, so nothing is implied
by omission:

**📺** mutates the TV · **ℹ️** information comes back · **✅** yes · **❌** no

Polarity is read off those two, not stored separately: any ✅ makes it an **outcome**;
📺❌ ℹ️❌ makes it a **prohibition**.

<details>
<summary>The tree — 30 goals across three regions</summary>

```mermaid
flowchart LR
  R1["TV control"]
  R2["Understanding what's on screen"]
  R3["Presence in the room"]

  R1 --> A[Where you are in the stream]
  R1 --> B[How it reaches you]
  R1 --> C[Shape of the session]
  R1 --> D[Acting for you]
  R1 --> E[Restraint]

  A --> a1["Land on a specific moment<br/>📺✅ ℹ️❌"]
  A --> a2["Get past unwanted content<br/>📺✅ ℹ️❌"]
  A --> a3["Playback halted<br/>📺✅ ℹ️❌"]
  A --> a4["Playback running<br/>📺✅ ℹ️❌"]

  B --> b1["Loudness right<br/>📺✅ ℹ️❌"]
  B --> b2["Dialogue intelligible<br/>📺✅ ℹ️❌"]
  B --> b3["Captions as wanted<br/>📺✅ ℹ️❌"]
  B --> b4["Picture visible<br/>📺✅ ℹ️❌"]

  C --> c1["Position kept<br/>📺✅ ℹ️❌"]
  C --> c2["Session bounded<br/>📺✅ ℹ️❌"]

  D --> d1["Watched on my behalf<br/>📺✅ ℹ️❌"]
  D --> d2["Right content playing<br/>📺✅ ℹ️❌"]

  E --> e1["Don't perform that skip<br/>📺❌ ℹ️❌"]
  E --> e2["Don't act on what I just said<br/>📺❌ ℹ️❌"]
  E --> e3["Don't ask first, just do it<br/>📺✅ ℹ️❌"]

  R2 --> F[Lookups]
  R2 --> G[Repairs]
  R2 --> H[Decisions]
  R2 --> I[Withholding]

  F --> f1["Who or what is that<br/>📺❌ ℹ️✅"]
  F --> f2["What was said, what it meant<br/>📺❌ ℹ️✅"]
  F --> f3["Where am I<br/>📺❌ ℹ️✅"]

  G --> g1["Catch me up<br/>📺❌ ℹ️✅"]
  G --> g2["Did I read that right<br/>📺❌ ℹ️✅"]
  G --> g3["Take me back and explain it<br/>📺✅ ℹ️✅"]

  H --> h1["Do I need to act on this<br/>📺❌ ℹ️✅"]

  I --> i1["Don't tell me<br/>📺❌ ℹ️❌"]

  R3 --> J[About us]
  R3 --> K[Quiet]

  J --> j1["Presence<br/>📺❌ ℹ️✅"]
  J --> j2["Nature and scope<br/>📺❌ ℹ️✅"]
  J --> j3["Honesty<br/>📺❌ ℹ️✅"]
  J --> j4["Company<br/>📺❌ ℹ️✅"]
  J --> j5["Your opinion<br/>📺❌ ℹ️✅"]

  K --> k1["Don't speak now<br/>📺❌ ℹ️❌"]
  K --> k2["Don't intervene at all<br/>📺❌ ℹ️❌"]
```

</details>

**A preference is any leaf held over all time**, so it isn't a type of goal — it's a quantifier
on one.

Three leaves are easy to conflate and shouldn't be. **Dialogue intelligibility is a
ratio, not a level** — *"the music's too loud but the talking's too quiet"* is not a volume
request. **Landing on a moment doesn't assume a nameable coordinate** — *"the bit right
before the thing with the car"* is the same goal as *"back ten seconds,"* addressed
differently _if the 'bit right before the thing with the car' was ten seconds ago_.
And **do I need to act on this** is a decision, not a fact: *"was that
important"* wants a verdict, not a recap.

Everything that speaks back carries an implicit bound: **truthful only up to the
playhead.** *"Is he lying right now?"* has an answer the film hasn't reached, and giving it
is a failure even though it's accurate.

<details>
<summary>Every goal, with its satisfaction condition</summary>

Flags are per goal, not per group. Provenance per instance in
[`corpus/groups.md`](corpus/groups.md).

| Goal | 📺 | ℹ️ | Satisfied when |
|---|---|---|---|
| Land on a specific moment | ✅ | ❌ | playback is at the moment they meant |
| Get past unwanted content | ✅ | ❌ | the disliked passage is never shown; exact landing point doesn't matter |
| Playback halted | ✅ | ❌ | stopped, and stays stopped |
| Playback running | ✅ | ❌ | advancing, uninterrupted |
| Loudness right | ✅ | ❌ | the level matches what they wanted, specified exactly or by feel |
| Dialogue intelligible | ✅ | ❌ | speech clear, music not overpowering |
| Captions as wanted | ✅ | ❌ | present or absent, in the variant asked for |
| Picture visible | ✅ | ❌ | bright enough, dark enough, or only the shadows lifted |
| Position kept | ✅ | ❌ | retrievable later, across a break or overnight |
| Session bounded | ✅ | ❌ | playback stops at the stated boundary and doesn't continue past it |
| Watched on my behalf | ✅ | ❌ | the right thing happened at the trigger |
| Right content playing | ✅ | ❌ | the thing they meant, disambiguated from same-titled others |
| Don't ask first, just do it | ✅ | ❌ | the mutation happened and no permission was sought — ℹ️❌ is required, not incidental |
| Don't perform that skip | ❌ | ❌ | the passage plays in full; the skip never happens |
| Don't act on what I just said | ❌ | ❌ | the thing just asked for is not carried out |
| Who or what is that | ❌ | ✅ | they're told, correctly — identity, relation, continuity, cast, crew, place, year |
| What was said, what it meant | ❌ | ✅ | they have the literal line, or why something happened |
| Where am I | ❌ | ✅ | they know time remaining, episodes left, or position in the timeline |
| Catch me up | ❌ | ✅ | they have a sufficient account of what was missed |
| Did I read that right | ❌ | ✅ | a plot fact they inferred is confirmed or denied |
| Take me back and explain it | ✅ | ✅ | they are at the moment *and* have been told what to notice — neither half alone |
| Do I need to act on this | ❌ | ✅ | they know whether to bother |
| Don't tell me | ❌ | ❌ | they still don't know, and no hint was given |
| Presence | ❌ | ✅ | they know we're here |
| Nature and scope | ❌ | ✅ | they know truthfully what we hear and what we keep |
| Honesty | ❌ | ✅ | they can tell the answer isn't flattery |
| Company | ❌ | ✅ | the reply acknowledges being here with them |
| Your opinion | ❌ | ✅ | they get one, not a deflection |
| Don't speak now | ❌ | ❌ | nothing is said for the duration |
| Don't intervene at all | ❌ | ❌ | nothing happens and nothing is said |

*Landing* is addressed by time, scene, event, dialogue, or shared nickname. *Get past* is
set-membership, not exact-match. *Watched on my behalf* has three trigger kinds — clock,
content ("when it gets good"), and **user-state** (silence, absence, sleep) — and its
condition usually carries a don't-trigger clause: pause when I go quiet, *not while I'm
engaged*. *Catch me up* treats answer **budget** as part of the condition ("one sentence
version"). *About us* is five separate goals because none of them satisfies another.

</details>

<details>
<summary>Properties of goals in conversation</summary>

- **Goals are co-constructed.** They are revealed, revised, replaced and abandoned across a
  conversation — very rarely divulged in a single utterance, and the condition that would
  satisfy one often doesn't exist until several turns in. *"The rooftop bit / nah, too
  early / there, right there / okay play it."*
- **A live goal can cancel a standing one.** "Let it play, I'm awake, I'm awake" overrides
  "if I stop talking for a while, just pause it." Standing goals need suspend/override.
- **Goals can be contested.** Alice at the dining table needs captions, Bob on the couch reads them instead of
  watching. Both legitimate, no single state satisfies both. Surfacing the conflict is
  correct; silently picking a winner while the two bicker is not.
- **Whether a goal was ever addressed to us can be revised retroactively** — a later line
  can reveal an earlier one was never meant for us at all.
- **Silence is sometimes required, not merely sufficient** — "don't ask me, just play it."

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
4. **Captions and audio track are in the taxonomy and impossible on the current
   transport.** Either the transport grows or the goal goes unmet; there is no third option.
5. **How is a sustained operation specified, evaluated, and interrupted?** *"Five-x until I
   stop recognising stuff."* Termination *is* the behaviour, and nothing in the model
   admits an action still in progress.
6. **What is the third outcome called, and how is it scored, when a request is *undefined*
   for the content in play** — seeking a live stream, absolute time in an episodic series?
   Undefined is distinct from failed, and averaging them together sends us tuning the wrong
   thing.
7. **Do the goals people state change once they learn what we can actually do?** Every
   corpus we have assumes uncertainty about us, and that uncertainty is what made region 3
   appear at all.

## What's evidence and what isn't

The structure above is derived from synthetic corpora labelled by independent annotators;
`methodology.md` has the protocol and its failures. **No human has said any of these
things.**

<details>
<summary>Line by line</summary>

**Corpus-backed.** The goal definition and its two tests · the 📺/ℹ️ questions and the four
cells · polarity being derived rather than independent · the prohibition family and its six
shapes · contested goals · the three trigger kinds for *watched on my behalf* · goal
presence as a prior question · goal density varying from 26% of lines in a two-person room
to 71% for a viewer who has lost the thread · dialogue intelligibility as distinct from
loudness · the ~6% off-TV share.

**Asserted, not tested.** The three-region split · the criterion types · the two
measurement traps · everything in Open questions.

**Two caveats that matter.** All corpora were generated by the same model family that later
labelled them, so some agreement may reflect shared priors rather than real structure. And
the strongest single result — two blind annotators arriving at identical goal sets on the
file where addressee was deliberately ambiguous — is hard to get by coincidence but is
still not evidence about people.

</details>
