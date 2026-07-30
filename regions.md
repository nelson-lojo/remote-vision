# The two regions ⚠

Proposed: **couch operations** vs **film operations**.

The intuition is real, but the boundary as first drawn doesn't hold, and the
reason is instructive. "Jump to 1:15:30" got filed under *couch* — yet it names a
coordinate inside the film. It was sorted there because it can be *checked without
knowing anything about the film*, not because it's couch-shaped.

So the cut we're actually reaching for is about **who referees**:

- **Device-refereed** — the success criterion is contained in the utterance.
  "1:15:30" → position ≈ 4530s. "Open Netflix" → that app is foreground. "Louder"
  → volume increased. Checkable from device state alone, for every event, with no
  labels and no humans.
- **Content-refereed** — the criterion lives outside the utterance. "When she
  broke the sound barrier" cannot be scored without the content's timeline, a
  label, or a consensus. This is where Moss earns its existence.

⚠ **Unresolved: is the referee cut the right primary axis, or just the most
*measurable* one?** It's excellent for conformance rates and it makes membership a
testable question instead of a taste one. But it is an epistemic axis, not a user
axis — it groups "jump to 1:15:30" with "mute" and separates it from "jump to the
kitchen scene," which is backwards from how a user thinks about their own request.
There may be a better primary axis (user-goal-shaped) with the referee cut riding
underneath it as a scoring property. Worth one more pass before committing.

Provisional membership, with straddlers called out honestly:

| | Device-refereed | Content-refereed |
|---|---|---|
| **Time** | absolute seek; relative seek *(needs a logged anchor)* | scene-relative, event-relative, structural ("the intro", "the good part") |
| **Transport** | play, pause, ff, rw | — |
| **Selection** | *execution*: did that app+content launch | *resolution*: was that the right title, episode, provider |
| **System** | volume, mute, home, back, power | — |
| **Speech** | declines ("can't do that") | every query ("what did he say", "who's that") |

**Straddlers are telemetry requirements, not classification disputes:**

- *Relative seek* is device-refereed **only if we log the anchor position and its
  staleness at utterance time.** Without that, "back 30 seconds" has no ground
  truth and silently becomes content-refereed.
- *Volume / mute / power* are device-refereed in principle but **unobservable in
  practice** — no volume query exists, and real volume may live on a soundbar.
  What we can measure is "we sent it," which is transport health, not behavior.
- *Selection* splits mid-flight: execution is checkable, resolution isn't.
- ⚠ **Region is `(utterance × content-kind)`, not utterance.** "Back to the start
  of this scene" is content-refereed for a film and *undefined* for a live stream.
  Undefined is a third outcome, distinct from failure, and if content-kind isn't a
  dimension we'll average live-content nonsense into resolver failure and go tune
  the wrong thing.

Does the system need to know its own region assignment at runtime, or is it purely
an offline analysis lens? (Current assumption: offline. Worth re-checking against
the clarification policy — asking well may require knowing which kind of thing you're
unsure about.)
