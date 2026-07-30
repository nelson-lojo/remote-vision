# The Remote — what it is, and how we'd know if it's good

Status: **ideation.**

Split out, unconvinced: [`regions.md`](regions.md), [`session-scope.md`](session-scope.md),
[`measurement.md`](measurement.md).

---

## 1. What it is

A person is on a couch, watching something, and says what they want out loud. The
Remote is whatever has to be true for that to work.

It is not a voice interface to a keypad. The plastic remote already exists and
beats us at everything a keypad does — instant, never mishears, works when the
network is down. If we ship a slower keypad with a microphone, we lose.

Two distinct products wear the name:

**Parity.** What the plastic remote does. Volume, pause, home, launch an app, jump
to a timestamp. We lose here by being slow, unreliable, or surprising — never by
being unintelligent. Nobody is impressed; everybody notices when it breaks.

**Capability.** What the plastic remote can't do, because it requires
understanding what's on screen. "Go back to when she broke the sound barrier."
"The last time he said that." This is the product, and the only half where being
wrong is interesting rather than embarrassing.

They share almost nothing: different failure costs, latency budgets, notions of
correct, and evaluation machinery. Split first, then subdivide.

## 2. Principles

- **The user narrates; they don't command.** We can't require imperative phrasing.
- **Narration is under-determined.** "I missed what he said" is not a seek. It
  could want a rewind, the line repeated, subtitles turned on, or nothing at all —
  it may be banter, or an invitation to talk about the film. One utterance, several
  correct responses. Choosing among them *is* the work, and it is not a parsing
  problem.
- **The content has coordinate systems.** Time is one. Scenes, events, people,
  places, dialogue, and episode structure are others, and users mix them freely in
  a single sentence.
- **The room is shared.** Most speech near the TV is not for us. Acting on it is
  worse than missing it.
- **Wrong costs more than nothing.** A wrong action destroys what the user was
  enjoying and hands them recovery work.
- **Clarification must be answerable.** "I'm not sure which part you mean" is
  legitimate *if and only if* a follow-up would actually resolve it. Asking a
  question whose answer we couldn't act on spends the user's turn and returns
  nothing — worse than acting or declining.
- **Silence and "I can't" are valid outputs.** A silent no-op is not; it's
  indistinguishable from being broken.
- **Fluency is not correctness.** A confident wrong action is the worst failure
  mode, not a near-miss.

## 3. Non-goals (for now)

Smart-home, timers, weather, music, DVR, purchases, account management,
recommendations-as-a-service. All appear unprompted in the corpus, so what we owe
them is a fast honest decline — not silence, and not a feature.

## 4. The behavior surface

The original four categories (seek / contextual nav / timeline ops / system ops)
were named after the keypresses they bottom out in, mirroring the implementation's
command switch. That's why they can't support implementation-independent
evaluation: the boundaries *are* the implementation. Fuller inventory, from the
corpus:

1. **Absolute seek** — "one hour fifteen thirty"
2. **Relative seek** — "back thirty seconds", "a bit further"
3. **Semantic navigation** — "when he was born", "the last time he said that"
4. **Structural navigation** — "skip the intro", "the last scene", "the good part"
5. **Transport** — play, pause, ff, rw, and *sustained* forms ("skim this scene",
   "5x until I stop recognizing stuff")
6. **Content selection** — "put on Severance", "next episode", "the one I was
   watching before", "close Netflix"
7. **Presentation** — subtitles, audio language. Frequent in the corpus,
   impossible on the current transport. The original taxonomy silently ratified
   that gap.
8. **System** — volume, mute, home, back, power
9. **Queries** — "what did he just say", "how much longer", "who's that actor".
   Not commands, but they run the entire referent-resolution path with no side
   effect — our cheapest and safest instrument for measuring the hardest subsystem.
10. **Non-action** — commentary, room chatter, self-abandoned utterances. Correct
    behavior is to do nothing. Highest-volume behavior in an always-on room.

Two things cut across all ten rather than sitting beside them:

- **Repair** — "no, further back", "that's not what I meant." Only interpretable
  relative to what the system just did. Dominates the multi-turn corpus.
- **Decline** — owed to §3, and to anything undefined for the content kind in play
  (seeking a live stream, absolute time in an episodic series).

## 5. Evaluation criterion

Categories say what a request is. These say what *correct* means for it — the part
that survives an implementation swap.

1. **Referent burden** — none / deictic ("here", "this scene") / anaphoric ("he",
   "that") / semantic-retrieval / structural. The original "contextual navigation"
   collapsed the last three, which fail in unrelated ways.
2. **Target specification** — exact / bounded-vague ("a bit", "five minutes") /
   unbounded ("the good part") / user-terminated ("until I say stop").
3. **Criterion type** — the crux. Which of these applies is a property of the
   request, not of the code:
   - *exact-match within tolerance* — absolute seek, transport, system ops,
     selection-execution
   - *set-membership* (any of these boundaries passes) — structural navigation
   - *monotone* ("further back" need only exceed last time) — vague-magnitude
     relative seek and volume
   - *trajectory* (does the negotiation converge) — repair sequences
   - *user-refereed*, unfalsifiable without them — "something calm", "the good part"
   - *correct-non-action* — room chatter, banter, abandoned utterances

   Semantic navigation is the hard case: set-membership when the content has a
   labeled timeline, user-refereed when it doesn't. Defaulting the whole surface to
   exact-match is the error — it fits the parity half and misscores the capability
   half as failure.
4. **Cost of being wrong** — free (volume nudge) / recoverable (wrong seek) /
   session-ending (power off mid-film) / lossy (relaunch that drops position).
   Aggregate accuracy without this axis is meaningless.
5. **Observation dependence** — does correctness require reading device state
   first? For relative operations the correct answer changes while we compute it,
   making latency a correctness property rather than a nonfunctional one.

## 6. Open questions

1. Do we owe presentation control (subtitles, audio track) at all — frequent in
   the corpus, impossible on the current transport?
2. Confidence-threshold policy: when does acting beat asking? Given the
   answerability constraint in §2, what's the cost of a clarifying turn in a
   living room?
3. How is a sustained operation ("5x until I stop recognizing stuff") specified,
   evaluated, and interrupted? Termination *is* the behavior, and nothing in the
   model admits an action still in progress.
4. What is the third outcome called — and how is it scored — when a request is
   *undefined* for the current content kind rather than failed?
