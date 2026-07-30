# The Remote — what it is, and how we'd know if it's good

Status: **ideation**, core now corpus-backed rather than asserted.

Working files: [`goal-candidates.md`](goal-candidates.md) · [`corpus/`](corpus/) ·
[`measurement.md`](measurement.md) · [`session-scope.md`](session-scope.md)
(unconvinced) · [`regions.md`](regions.md) (superseded by §4)

---

## 1. What it is

A person is on a couch, watching something, and says what they want out loud. The
Remote is whatever has to be true for that to work.

**"Remote" is the wrong name, and it's worth knowing why.** It selects for exactly
the goals a keypad could hold. Generate speech aimed at an obviously inanimate
gadget and you get those goals and nothing else. Generate speech aimed at a voice
that might understand and whole classes appear — holding a spoiler, catching someone
up, watching for something while they sleep, being asked whether you actually know
or are just being agreeable.

Three regions:

- **Playback control** — satisfiable in silence. A keypad wins on speed and
  reliability; we lose by being slow or surprising, never by being unintelligent.
- **Understanding what's on screen** — satisfiable only by speaking. Roughly half of
  what gets asked, and structurally impossible for a remote. This is the product.
- **Being a presence in the room** — goals about *us*. ~5% of goals, present in every
  situation sampled. Not scope creep; an unavoidable consequence of being addressable.

## 2. What a goal is

> Something the person holds us responsible for bringing about, or for refraining
> from — statable as a condition they'd recognise as met, without naming any mechanism.

Two tests, both required: **could they tell?** (would they notice met vs. unmet) and
**would they mind?** (would they be aggrieved).

This does real work. An annotator split two near-identical complaints unprompted:
*"It's too cold in here"* is a goal; *"My tea's gone cold, that's on me"* is not — the
second declines to assign responsibility. No state-difference definition separates them.

**Goal-presence is a prior filter, not a category.** Two stages: does this speech
place a claim on us, then which claim. Commentary and room-talk are the *complement*
of the goal space — and in a two-person room, about two-thirds of what's said.

**Merge test — co-reference.** Two descriptions name the same goal if one world-state
could satisfy both. *Is the rooftop bit ten seconds ago?* is a fact about the film,
external and falsifiable. So "back ten seconds" and "the rooftop bit" are one goal;
"turn it up" and "even out the music and dialogue" are two, since raising overall
volume preserves the ratio.

## 3. Three families

**Goals** — a condition to bring about. Includes negatively-phrased asks about TV
state: "stop after one more episode" constrains playback, so it's a goal.

**Prohibitions** — counter-actions on **us**, not the TV. They constrain our conduct:
speaking, intervening, taking initiative, acting on something already said. In force
now, bounded, released explicitly.

**Preferences** — **time-invariant and self-similar to interactions.** Indexed to a
*kind* of interaction, not a moment. Test: if this exact interaction recurred next
week, would it still apply? "Never spoil anything for me" is a preference; "don't tell
me anything" about tonight's film is a prohibition. Said mid-session ≠ momentary.

Failing a prohibition is a failure in the moment. Failing a preference is a failure of
memory.

## 4. Satisfiability — two independent flags

Can it be satisfied by an operation on the TV? By a response?

| | by response | not |
|---|---|---|
| **by TV op** | both true — decomposition under-determined | op only |
| **not** | response only | neither — **prohibitions** |

**Both-true is not "either will do."** The utterance admits both and doesn't say
which; doing both is worse than doing one. Resolution is conversational, and it's
legitimate clarification because one reply settles it:

> "What did he say?" → "Should I rewind?" → "No." → "He said …"

**Neither** = satisfied by absence. That's why prohibitions have no non-negative
equivalent: they're about our conduct, and conduct is neither an op nor a reply.

This replaces `regions.md`'s device/content-refereed cut, which was epistemic (could
*we* score it) rather than about the goal. It's also the most reliable judgment in the
protocol — two blind annotators on one file disagreed on it exactly once.

<details>
<summary><b>§5 · The goal inventory — 12 op-satisfiable, 7 response-satisfiable</b></summary>

Satisfaction conditions in italics. High resolution on the op half, deliberately
coarse on the response half.

**Op-satisfiable**

1. **Land on a specific moment** — *playback is at the moment they meant.* Addressed
   by time, scene, event, dialogue, or shared nickname ("the rooftop bit").
2. **Get past unwanted content** — *the disliked passage is never shown; exact landing
   point doesn't matter.*
3. **Playback halted** — *stopped, stays stopped.*
4. **Playback running** — *advancing, uninterrupted.* Prior state doesn't
   individuate: resume-from-pause and cancel-the-skip end in the same condition.
5. **Loudness right** — *level matches what they wanted*, specified exactly ("up two")
   or by feel ("a bit louder").
6. **Dialogue intelligible** — *speech clear, music not overpowering.* A ratio, not a
   level; distinct from 5.
7. **Captions as wanted** — *present or absent, in the variant asked for.*
8. **Picture visible** — *bright enough, dark enough, or only the shadows lifted.*
9. **Position kept** — *retrievable later, across a break or overnight.*
10. **Session bounded** — *playback stops at the stated boundary, doesn't continue past.*
11. **Watched on my behalf** — *the right thing happened at the trigger.* Triggers:
    clock, content ("when it gets good"), **user-state** (silence, absence, sleep).
    Often carries a don't-trigger clause: pause when I go quiet, *not while engaged*.
12. **Right content playing** — *the thing they meant, disambiguated from same-titled
    others.*

**Response-satisfiable**

13. **Who or what is that** — identity, relation, continuity, cast, crew, place, year.
14. **What was said, what it meant** — the literal line, or why something happened.
15. **Catch me up** — a sufficient account of what was missed. Answer *budget* is part
    of the condition ("one sentence version").
16. **Do I need to act on this** — *they know whether to bother.* The decision, not the
    content. Doesn't merge with 15.
17. **Where am I** — time remaining, episodes left, position in the timeline.
18. **Did I read that right** — confirmation of a plot fact they've inferred.
19. **About us** — splits at least four ways, none satisfying another: *presence* ·
    *nature and scope* (are you always listening) · *honesty* (do you actually know or
    are you being agreeable) · *company* (are you bored sitting through this with me).

Every response-satisfiable goal carries an implicit bound: **truthful only up to the
playhead.** "Is he lying right now?" has an answer the film hasn't reached, and giving
it is a failure even though it's accurate.

</details>

<details>
<summary><b>§6 · Shapes the flat inventory can't hold</b></summary>

- **A live goal can cancel a standing one.** "Let it play, I'm awake, I'm awake"
  overrides "if I stop talking for a while, just pause it." Standing goals need
  suspend/override semantics.
- **Some conditions are co-constructed.** "The rooftop bit / nah, too early / there,
  right there / okay play it." No condition exists up front; it's built across turns.
- **Goals can be contested.** One viewer needs captions, the other reads them instead
  of watching. Both claims legitimate, no single state satisfies both. Surfacing the
  conflict is correct; silently picking a winner is not.
- **Zero net world-delta** — pause-then-resume ends where it started, live throughout.
- **Spans are discontiguous**, and sometimes begin after the line that appears to
  contain them.
- **Goal-presence can be revised retroactively** — a later line can reveal an earlier
  one was never addressed to us.
- **Silence is sometimes required, not merely sufficient** — "don't ask me, just play it."

</details>

## 7. Principles

- **The user narrates; they don't command.** Imperative phrasing can't be required.
- **Narration is under-determined.** "I missed what he said" is not a seek. It could
  want a rewind, the line repeated, captions on, or nothing — it may be banter.
  Choosing is the work, and it isn't a parsing problem.
- **The content has coordinate systems.** Time is one. Scenes, events, people, places,
  dialogue, episode structure are others, mixed freely in one sentence.
- **The room is shared.** Most speech near the TV isn't for us; acting on it is worse
  than missing it. People often mark this themselves — "I'm asking the room," "I wasn't
  talking to you" — the cheapest ground truth we have for the hardest call we face.
- **Wrong costs more than nothing.** A wrong action destroys what they were enjoying
  and hands them recovery work.
- **Clarification must be answerable** — legitimate iff one reply would resolve it.
- **Silence and "I can't" are valid outputs.** A silent no-op is not; it's
  indistinguishable from being broken.
- **Fluency is not correctness.** A confident wrong action is the worst failure mode.

## 8. Non-goals

Smart-home, timers, weather, music, DVR, purchases, account management — ~6% of
in-session goals. No large pile of someone else's product here. What we owe them is a
fast honest decline.

**Goal 19 ("about us") is not on this list.** It looks off-topic and isn't: present in
every situation sampled, and a wrong answer to "are you always listening" is a betrayal
rather than an error.

<details>
<summary><b>§9 · Evaluating behaviour without knowing the implementation</b></summary>

Metrics defined by what was asked and what happened — never by which internal command
was selected. What varies, and therefore what "correct" means:

- **Criterion type** — exact-match within tolerance (1, 5, 12) · set-membership, any
  valid boundary passes (2) · monotone, "further back" need only exceed last time ·
  trajectory, does the negotiation converge (co-constructed conditions) ·
  user-refereed, unfalsifiable without them (6, 15) · correct-non-action (prohibitions).
- **Referent burden** — none · deictic ("this scene") · anaphoric ("he") ·
  semantic-retrieval ("when she broke the sound barrier") · structural ("the intro") ·
  shared-nickname ("the bit before the thing with the car").
- **Cost of being wrong** — free (volume nudge) · recoverable (wrong seek) ·
  session-ending (power off mid-film) · lossy (relaunch dropping position) ·
  unrecoverable (a spoiler).
- **Observation dependence** — for relative operations the correct answer changes while
  we compute it, making latency a correctness property.
- **Denominators differ.** False activation is per hour of watching, not per utterance,
  and is invisible in any utterance-denominated rate.

Label sources in `measurement.md`.

</details>

<details>
<summary><b>§10 · Evidence status — what's tested and what isn't</b></summary>

**Corpus-backed.** The goal definition and its two tests · the co-reference merge test ·
the satisfiability flags · the prohibition family and its six shapes · contested goals ·
the three trigger kinds · the ~6% off-TV figure · goal-presence as a prior filter · goal
density varying from 26% of lines (two people) to 71% (a lost viewer).

**Asserted, not tested.** The three-region framing in §1 · the criterion types in §9 ·
everything in `session-scope.md`.

**Two caveats.** All corpora are synthetic, generated by the same model family that
later labeled them — some agreement may reflect shared priors rather than real
structure. And no human has said any of these things. The strongest result is that two
blind annotators found identical goal sets on the file where addressee was deliberately
ambiguous, which is hard to get by coincidence, but it is still not evidence about people.

</details>

## 11. Open questions

1. Is both-true ever genuinely both-*required* rather than under-determined? If so the
   cell holds two things and needs splitting.
2. How is a preference acquired? The test is recurrence-invariance, but people state
   preferences inside one specific interaction. Wrong either way is bad: forgetting a
   real preference, or permanently generalising a passing mood.
3. What expires a prohibition nobody releases? Both observed cases were explicitly
   released; we've never seen one lapse.
4. Do we owe presentation control (captions, audio track)? Frequent in the corpus,
   impossible on the current transport.
5. How is a sustained operation specified, evaluated, interrupted? Termination *is* the
   behaviour.
6. What's the third outcome called, and how scored, when a request is *undefined* for
   the content in play — seeking a live stream, absolute time in an episodic series?
7. Do the goals people state change once they learn what we can actually do? The whole
   corpus assumes uncertainty about us.
