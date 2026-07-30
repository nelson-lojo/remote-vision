# The Remote

A person is on a couch, watching something, and says what they want out loud. The Remote
is whatever has to be true for that to work.

**"Remote" is the wrong name.** It selects for exactly the goals a keypad could hold.

- [`methodology.md`](methodology.md) — how this was derived, and how to redo it
- [`corpus/`](corpus/) — viewable corpus: personas, utterances, rollouts, goal groups
- [`corpus-raw/`](corpus-raw/) — unedited subagent output

---

## Three regions

| | satisfiable | share | who wins |
|---|---|---|---|
| **Playback control** | in silence | — | a keypad, on speed and reliability |
| **Understanding what's on screen** | only by speaking | ~half of asks | only us |
| **Being a presence in the room** | only by speaking | ~5% of goals | only us |

<details>
<summary>Why three, and why the third isn't scope creep</summary>

Generate speech aimed at an obviously inanimate gadget and you get playback control and
nothing else. Generate speech aimed at a voice that might understand and whole classes
appear — holding a spoiler, catching someone up, watching for something while they sleep,
being asked whether you actually know or are just being agreeable.

The third region is goals about *us*: presence, nature and scope ("are you always
listening"), honesty ("do you actually know or are you being agreeable"), company ("are
you bored sitting through this with me"). It appeared in every situation we sampled. It's
not adjacent-product creep — it's an unavoidable consequence of being addressable at all.
A wrong answer to "are you always listening" is a betrayal, not an error.

This replaces an earlier parity/capability split, which assumed the whole space was
reachable-by-remote plus content-understanding.

</details>

## What a goal is

> Something the person holds us responsible for bringing about, or for refraining from —
> statable as a condition they'd recognise as met, without naming any mechanism.

Two tests, both required: **could they tell?** · **would they mind?**

<details>
<summary>Why this definition, and the case that validates it</summary>

An annotator split two near-identical complaints unprompted: *"It's too cold in here"* is
a goal; *"My tea's gone cold, that's on me"* is not — the second explicitly declines to
assign responsibility. No state-difference definition separates those.

It's also the only candidate that natively handles prohibitions (responsibility for
refraining), contested goals (two incompatible claims on one agent), delegated authority
with the action left unspecified, and goals about the listener. And it carries
*prohibitions inside satisfaction*, which is what "catch me up, but don't spoil it"
actually is.

**Goal-presence is a prior filter, not a category.** Two stages: does this speech place a
claim on us, then which claim. Commentary and room-talk are the *complement* of the goal
space — and in a two-person room, about two-thirds of what's said.

A rival "measurement" definition — the latent variable predicting what the person does
next — was discarded as unfalsifiable by construction.

</details>

**Merge test — co-reference.** Two descriptions name the same goal if one world-state
could satisfy both. *Is the rooftop bit ten seconds ago?* is external and falsifiable.

<details>
<summary>What it merges and what it doesn't</summary>

Merges: "back ten seconds" with "the rooftop bit" (addressing mode is a property, not an
individuator) · "up two" with "a bit louder" (precision is a property) · resume-from-pause
with cancel-the-skip (prior state doesn't individuate; the satisfying state is identical).

Doesn't merge: "turn it up" with "even out the music and dialogue" — raising overall
volume preserves the ratio, so no single state satisfies both.

Rejected alternative: interchangeability ("would swapping one satisfy?"). Co-reference is
better because it's a fact about the film rather than a judgment about intent.

</details>

## Three families

- **Goals** — a condition to bring about. Includes negatively-phrased asks about TV state:
  "stop after one more episode" constrains playback, so it's a goal.
- **Prohibitions** — counter-actions on **us**, not the TV. Constrain our conduct:
  speaking, intervening, taking initiative, acting on something already said.
- **Preferences** — **time-invariant and self-similar to interactions.** Indexed to a
  *kind* of interaction, not a moment.

Failing a prohibition is a failure in the moment. Failing a preference is a failure of memory.

<details>
<summary>The tests, and the six prohibition shapes</summary>

**Preference test:** if this exact interaction recurred next week, would the constraint
still apply? "Never spoil anything for me" is a preference; "don't tell me anything" about
tonight's film is a prohibition. Said mid-session ≠ momentary — "don't do it every time,
it kills it" is already a preference when uttered.

**Observed prohibition shapes:** don't tell me · don't speak now · don't act on what I
just said · don't intervene at all · don't perform that skip · don't ask first, just do it.

Released explicitly in both observed cases, twice independently (withhold → later granted).

**Edge:** "don't play the next one automatically" is a prohibition if *we'd* be starting
it, a goal if the platform autoplays and we're asked to prevent that. Same words,
different family depending on who the actor is.

</details>

## Satisfiability — two independent flags

| | by response | not |
|---|---|---|
| **by TV op** | both true — under-determined | op only |
| **not** | response only | neither — **prohibitions** |

<details>
<summary>Why both-true is not "either will do"</summary>

The utterance admits both and doesn't say which; **doing both is worse than doing one** —
rewinding *and* narrating the missed line serves nobody. Resolution is conversational, and
it's legitimate clarification because one reply settles it:

> "What did he say?" → "Should I rewind?" → "No." → "He said …"

**Neither** = satisfied by absence. That's why prohibitions have no non-negative
equivalent: they're about our conduct, and conduct is neither an op nor a reply.

This is the most reliable judgment in the protocol — two blind annotators on the same file
disagreed on it exactly once. It replaces an earlier device-refereed/content-refereed cut,
which was epistemic (could *we* score it) rather than about the goal itself.

</details>

## Goals

**Op-satisfiable (12).** Land on a specific moment · get past unwanted content · playback
halted · playback running · loudness right · dialogue intelligible · captions as wanted ·
picture visible · position kept · session bounded · watched on my behalf · right content
playing.

**Response-satisfiable (7).** Who or what is that · what was said and what it meant ·
catch me up · do I need to act on this · where am I · did I read that right · about us.

Full conditions and provenance: [`corpus/groups.md`](corpus/groups.md).

<details>
<summary>Conditions, and the ones that are easy to get wrong</summary>

**Land on a specific moment** — *playback is at the moment they meant.* Addressed by time,
scene, event, dialogue, or shared nickname ("the bit before the thing with the car").

**Get past unwanted content** — *the disliked passage is never shown; exact landing point
doesn't matter.* Set-membership, not exact-match.

**Loudness right** vs **dialogue intelligible** — the second is a *ratio*, not a level.
"The music's too loud but the talking's too quiet" is not a volume request.

**Watched on my behalf** — *the right thing happened at the trigger.* Three trigger kinds:
clock, content ("when it gets good"), and **user-state** (silence, absence, sleep).
Satisfaction often carries a don't-trigger clause: pause when I go quiet, *not while I'm
engaged*.

**Catch me up** — answer *budget* is part of the condition ("one sentence version").

**Do I need to act on this** — *they know whether to bother.* The decision, not the
content. Doesn't merge with catch-me-up.

**About us** — splits at least four ways (presence · nature and scope · honesty ·
company); none satisfies another.

Every response-satisfiable goal carries an implicit bound: **truthful only up to the
playhead.** "Is he lying right now?" has an answer the film hasn't reached, and giving it
is a failure even though it's accurate.

</details>

<details>
<summary>Shapes a flat inventory can't hold</summary>

- **A live goal can cancel a standing one.** "Let it play, I'm awake, I'm awake" overrides
  "if I stop talking for a while, just pause it." Standing goals need suspend/override.
- **Some conditions are co-constructed.** "The rooftop bit / nah, too early / there, right
  there / okay play it." No condition exists up front; it's built across turns.
- **Goals can be contested.** One viewer needs captions, the other reads them instead of
  watching. Both legitimate, no single state satisfies both. Surfacing the conflict is
  correct; silently picking a winner is not.
- **Zero net world-delta** — pause-then-resume ends where it started, live throughout.
- **Spans are discontiguous**, and sometimes begin after the line that appears to contain them.
- **Goal-presence can be revised retroactively** — a later line can reveal an earlier one
  was never addressed to us.
- **Silence is sometimes required, not merely sufficient** — "don't ask me, just play it."

</details>

## Principles

- **The user narrates; they don't command.** Imperative phrasing can't be required.
- **Narration is under-determined.** "I missed what he said" is not a seek.
- **The content has coordinate systems.** Time is one of several, mixed freely in a sentence.
- **The room is shared.** Most speech near the TV isn't for us.
- **Wrong costs more than nothing.**
- **Clarification must be answerable** — legitimate iff one reply would resolve it.
- **Silence and "I can't" are valid outputs.** A silent no-op is not.
- **Fluency is not correctness.**

<details>
<summary>Longer form</summary>

**Narration is under-determined.** "I missed what he said" could want a rewind, the line
repeated, captions on, or nothing — it may be banter. Choosing among them is the work, and
it isn't a parsing problem.

**The content has coordinate systems.** Scenes, events, people, places, dialogue and
episode structure are all addressable, and users mix them freely in one sentence.

**The room is shared.** Acting on speech that isn't for us is worse than missing it. People
often mark this themselves — "I'm asking the room," "I wasn't talking to you" — which is
the cheapest ground truth we have for the hardest call we face.

**Wrong costs more than nothing.** A wrong action destroys what they were enjoying and
hands them recovery work. A confident wrong action is the worst failure mode, not a
near-miss.

</details>

## Non-goals

Smart-home, timers, weather, music, DVR, purchases, account management — ~6% of in-session
goals. What we owe them is a fast honest decline. **"About us" is not on this list.**

<details>
<summary>Evaluating behaviour without knowing the implementation</summary>

Metrics defined by what was asked and what happened — never by which internal command was
selected. Command-slot accuracy is the reward-hacking metric: it can read high while the
product is unusable.

**What varies, and therefore what "correct" means:**

- **Criterion type** — exact-match within tolerance · set-membership (any valid boundary
  passes) · monotone ("further back" need only exceed last time) · trajectory (does the
  negotiation converge) · user-refereed (unfalsifiable without them) · correct-non-action.
- **Referent burden** — none · deictic · anaphoric · semantic-retrieval · structural ·
  shared-nickname.
- **Cost of being wrong** — free (volume nudge) · recoverable (wrong seek) · session-ending
  (power off mid-film) · lossy (relaunch dropping position) · unrecoverable (a spoiler).
- **Observation dependence** — for relative operations the correct answer changes while we
  compute it, making latency a correctness property.
- **Denominators differ** — false activation is per hour of watching, not per utterance.

**Consequences:** attribute per stage rather than publishing one pass rate · weight by cost
of being wrong · non-action and decline score as *passes* · report latency percentiles
beside correctness.

**Candidate label sources**, best first:
1. **Voice action followed by manual correction** — the correction reveals the true target,
   direction and magnitude. The only self-labeling mechanism for response-satisfiable goals.
2. **Repair adjacency** — a second same-goal utterance within N seconds is a near-certain
   failure label.
3. **Cross-install consensus** — same title, similar utterance, many households; the modal
   landing point is a pseudo-label.
4. **Acceptance by silence** — the only label we get for successes.

</details>

<details>
<summary>Parked hypotheses (unconvinced)</summary>

**Session-scope metrics.** Goal-completion rate, turns-to-completion, and
abandonment-before-completion. The strong claim — abandonment is the truest measure of
whether The Remote is good — did not survive: it's an *outcome*, not an intent, and
plausibly sometimes the intended path (people ask out of habit while already reaching for
the phone). Also undefined session boundaries, and no discriminator between us-caused and
unrelated abandonment. Treat as a hypothesis worth instrumenting for, not a metric worth
reporting.

**Capitulation looks like goal revision.** "Skip the ad" → *turn everything off*;
"screen-mirror my phone" → *just play something else*. Not a changed mind; a surrender with
a consolation prize. A naive completion metric scores the consolation as a success on the
interaction where we failed hardest.

</details>

## Open questions

1. Is both-true ever genuinely both-*required* rather than under-determined?
2. How is a preference acquired? Wrong either way is bad: forgetting a real preference, or
   permanently generalising a passing mood.
3. What expires a prohibition nobody releases? Both observed cases were explicitly released.
4. Do we owe presentation control (captions, audio track)? Frequent in the corpus,
   impossible on the current transport.
5. How is a sustained operation specified, evaluated, interrupted? Termination *is* the
   behaviour.
6. What's the third outcome called, and how scored, when a request is *undefined* for the
   content in play — seeking a live stream, absolute time in an episodic series?
7. Do the goals people state change once they learn what we can actually do? The whole
   corpus assumes uncertainty about us.

<details>
<summary>Evidence status</summary>

**Corpus-backed.** The goal definition and its two tests · co-reference · the
satisfiability flags · the prohibition family and its six shapes · contested goals · the
three trigger kinds · the ~6% off-TV figure · goal-presence as a prior filter · goal
density varying from 26% of lines (two people) to 71% (a lost viewer) · intelligibility as
distinct from loudness.

**Asserted, not tested.** The three-region framing · the criterion types · everything under
parked hypotheses.

**Two caveats.** All corpora are synthetic, generated by the same model family that later
labeled them, so some agreement may reflect shared priors rather than real structure. And
no human has said any of these things. The strongest result is that two blind annotators
found identical goal sets on the file where addressee was deliberately ambiguous — hard to
get by coincidence, still not evidence about people.

</details>
