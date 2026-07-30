# Goal candidates — all 8 labelings, unmerged

~200 goal instances from `corpus/labels/*.md`. Clusters below are **proposed, not
decided**. Merge decisions for us are at the bottom.

Sources: `alone-A` (29), `alone-B` (25), `pair-A` (16), `pair-B` (16, identical set
to pair-A), `lost` (10 groups / 50 instances), `rewatch` (12), `latenight` (24),
`exchanges` (~26).

---

## Merge test

Two descriptions name the **same goal** if a single world-state could satisfy both.
Falsifiable and external to the user: "is the rooftop bit ten seconds ago?" is a
fact about the film, not a judgment about intent. Where the answer can be yes, merge.

## Satisfiability — two independent flags, not a spectrum

Can this goal be satisfied by an operation on the TV? Can it be satisfied by a
response? Either, both, or neither.

| | satisfiable by response | not |
|---|---|---|
| **satisfiable by TV op** | *both flags true — decomposition under-determined* | *op only* — seek, pause, volume, captions, brightness, bookmark, keep-it-playing, ambient company |
| **not** | *response only* — who's that · what year · how much longer · was that important · are you still there · do you actually know | *neither* — **prohibitions** |

**The both-true cell is not "either will do."** The goal admits both kinds of
satisfier and the utterance doesn't say which is wanted. Doing both is not safety —
rewinding *and* narrating the line is worse than either. The resolution is
conversational, and it qualifies as answerable clarification because a single reply
settles it:

> "What did he say?" → "Should I rewind?" → "No." → "He said …"

Members: "go back, I missed what she said" · "did I miss something" · deferred
reminder. Found independently by the `lost` labeler, which split PlainRewind (op
only) from MissedMomentRecovery (both), and by `latenight` on DeferredReminder.

The `neither` cell is why prohibitions have no non-negative equivalent: they are
satisfied by **absence** — no op, no reply.

## Prohibitions vs. preferences

- **Prohibition** — an explicit counter-action **for the agent**, not for the TV.
  It constrains what we do: speaking, intervening, taking initiative, acting on
  something already said. In force now, bounded, released explicitly. Failing one is
  a failure in the moment.
- **Preference** — **time-invariant and self-similar to interactions.** A preference
  set today applies to the same interaction three days from now; it is indexed to a
  *kind* of interaction rather than to a moment. Failing one is a failure of memory.

Test for preference: if this exact interaction recurred next week, would the
constraint still apply? Yes → preference. "Never spoil anything for me" is a
preference; "don't tell me anything" about tonight's film is a prohibition.

Under this test `pair` L19 — "don't do it every time, it kills it" — is a
**preference**, not a prohibition mutating into one. It is already indexed to a
recurring interaction kind (rewinding for missed dialogue). Preferences can be
uttered in the moment; being said mid-session doesn't make something momentary.

**A negatively-phrased ask about TV state is a goal, not a prohibition.** "Stop
after one more episode" and "don't start the next one if I fall asleep" constrain
playback, not us. They belong with the goals.

---

## Silent-satisfiable — high resolution wanted here

**S1 · Land on a specific moment**
precise-scene-targeting (rewatch) · SeekToCarScene, ScrubToRememberedSpot, IncrementalRewind (latenight) · Rewind15 (pair) · short-rewind, overshoot-corrected-skip (alone-B) · rewind~10s-replay-missed-line (alone-A) · PlainRewind (lost) · precise-rewind-target, phone-call-replay, replay-last-2-min (exchanges)
→ spans "back ten seconds", "back to the start of that scene", "the rooftop bit", "the bit right before the thing with the car". **See decision 1.**

**S2 · Get past unwanted content**
skip-past-unwanted (rewatch) · SkipSceneForward (pair) · skip-past-known-scene (alone-A) · seek-past-filler, intro-skip (exchanges)

**S3 · Playback halted**
PauseNow (pair) · ImmediatePause (latenight) · hold-position (rewatch) · pause (alone-A/B, merged across 4 scattered lines) · pause/resume (exchanges)

**S4 · Playback running**
ResumePlayback (pair) · continuous-playback (rewatch) · CancelSkipKeepPlaying (pair) · OverrideStayPlaying (latenight) · resume (alone-A/B) · advance-next-episode (exchanges)
→ **decision 6** on whether prior state distinguishes these.

**S5 · Loudness right**
NudgeVolumeUp, VolumeUpByTwo, VolumeDownByOne (pair) · VolumeStepDown (latenight) · ambient-volume-adjustment (rewatch) · comfortable-volume (alone-A) · volume-bump-up, volume-walkback (alone-B) · dialogue-audible-volume, +2-volume, volume-vs-rain-capped, half-volume-restore, mute-keep-picture (exchanges)
→ **decision 2.**

**S6 · Dialogue intelligible**
DialogueMusicBalance (latenight — flagged "relative, not overall volume")
→ **decision 3.**

**S7 · Captions in the state I want**
SubtitlesOn, SubtitlesOff (pair) · subtitles-suppressed (alone-B) · subtitles-off (alone-A) · plain-english-subtitles, subtitles-stay-on (exchanges)

**S8 · Picture visible**
brightness-raise (alone-B) · adequate-brightness (alone-A) · DimEverything (latenight) · shadow-only-brightness (exchanges) · lamp-level (exchanges, off-TV)

**S9 · Position kept for later**
bookmark-for-later (rewatch) · PauseAndBookmark (latenight) · paused-position-preserved (exchanges)

**S10 · Session bounded**
StopAfterOneMore, NoAutoplayIfAsleep (latenight) · no-autoplay, deferred-episode-start (exchanges) · stop-before-credits (alone-A) · credits-skip-stop (alone-B)
→ **decision 7.**

**S11 · Watch on my behalf**
SleepGuardPause (latenight, user-state trigger) · stay-awake-watch (alone-A/B) · DeferredReminder (latenight, clock) · ThreeMinuteTimer (pair, clock) · reminder-for-later (rewatch) · song-saved-for-later (exchanges)
→ mixed trigger kinds: clock / content / user-state.

**S12 · Right content playing**
disambiguated-launch (exchanges — "not the movie, the show, same title")

---

## Needs-a-reply — deliberately coarse

**R1 · Who or what is that**
identity/continuity lookup (lost) · character-identity-check (alone-B) · IdentifyOnscreenCharacter, CharacterContinuityCheck, RelationshipCheck (latenight) · IdentifyActorQuery, ActorFilmographyQuery, DirectorQuery, SettingYearQuery (pair) · actor-cross-reference, filmography-lookup, face-recognition-reveal, setting-verification (alone-B) · status/content-query (rewatch) · correct-responsive-answer group (exchanges: character ID, release year, actress crossover, filming location, writer credit)

**R2 · What was said / what did it mean**
SceneMeaningExplain, MissedLineRecovery (lost) · RecapMissedLine, SimpleExplainNow (latenight) · learn-what-was-just-said (alone-A) · missed-line-recovery (alone-B)

**R3 · Catch me up**
CatchUpRecap + brevity variant (lost) · MissedSomethingCheck (lost) · AskedHowMuchMissed (latenight) · recap-of-what-was-missed, reorientation-after-losing-thread (alone-A)

**R4 · Do I need to act on this**
NarrativeFactCheck / SignificanceCheck (lost — "was that important", "does that matter or is it just a scene")
→ **decision 8.**

**R5 · Where am I**
RemainingTimeQuery (pair) · true-runtime-remaining (alone-B) · accurate-remaining-runtime-excl-credits (alone-A) · EpisodeCountCheck (latenight) · episode-count (exchanges) · LocationOrientation, TimelineOrientation (lost)

**R6 · Did I read that right**
plot-fact-confirmation (alone-B) · CharacterFateCheck (latenight) · timeline-untangling (alone-B) · resolve-death/flashback-timeline (alone-A)

**R7 · About the listener**
presence-check (latenight, alone-B) · confirm-listener-engaged (alone-A) · honesty-check (rewatch) · listening-nature, listening-scope, companion-wellbeing (exchanges) · did-you-see-that (alone-A, can't-tell) · meta-questions-about-listener (alone-A, can't-tell)
→ **decision 5.**

---

## Prohibitions — counter-actions on the agent only

- **don't tell me / withhold** — no-spoilers (alone-A) · spoiler-silence (alone-B) · WithholdExplanation (latenight) · no-spoiler (exchanges)
- **don't speak now** — hush-window (alone-B) · listener-quiet-during-key-scene (alone-A) · L70 don't-say-anything (pair, both labelers)
- **don't act on what I just said** — retraction-silence (alone-B) · don't-need-to-rewind (rewatch, retroactive)
- **don't intervene at all** — no-intervention (exchanges, "the purest case, total restraint")
- **don't perform that skip** — protected-segment (rewatch, "this one's mine")
- **don't ask first, just do it** — autonomous-continue (rewatch — *silence is mandatory, not merely sufficient*)

Release pattern, twice independently: withhold → later granted.
`alone` 22–24 → 34 · `latenight` 39–40 → 41–42.

**Reclassified out of this family:**
- L19 don't-do-it-every-time → **preference** (time-invariant, indexed to a
  recurring interaction kind)
- StopAfterOneMore, NoAutoplayIfAsleep, no-autoplay, deferred-episode-start →
  **goals** in S10 (they constrain playback, not the agent)

⚠ Open edge: "don't play the next one automatically, I'll say" is a prohibition if
*we* would be the one starting it, and a goal if the platform autoplays and the ask
is to prevent that. Same words, different family depending on who the actor is.

---

## Off-TV (~6% of goals)

room-warmth (alone-A, alone-B) · room-comfort (rewatch) · lamp-level (exchanges) · ThreeMinuteTimer (pair) · DeferredReminder-tell-Dana (latenight) · reminder-for-later-elevator-scene (rewatch) · song-saved-for-later (exchanges) · TimeCheck (latenight) · confirm-door-noise (alone-A, can't-tell)

R7 is arguably also off-TV — appears in every file, ~5% of goals, and is a consequence of being addressable rather than of controlling a television.

---

## Shapes that don't fit a flat list

- **standing goal + live override** — SleepGuardPause (latenight 17–19) cancelled by OverrideStayPlaying (67). Labeler: 67 "doesn't stand alone."
- **condition co-constructed, not stated** — rewatch 55–58 rooftop negotiation. Labeler: "a bad fit for stating the condition up front."
- **zero net world-delta** — exchanges ex6 pause-then-resume; counted live during its window.
- **discontiguous span** — StopAfterOneMore, latenight 20–22 + 26.
- **false-positive clause inside satisfaction** — "auto-pauses when they go quiet, *not while engaged*."
- **answer budget as part of satisfaction** — "give me like a one sentence version" (lost 55).
- **silence required vs. silence sufficient** — autonomous-continue.
- **goal-presence revised retroactively** — alone 1–2 thrown into doubt by line 12.
- **explicit non-assignment of responsibility** — rewatch 43 "my tea's gone cold, that's on me": clean no-goal, mirror of "it's freezing in here."

---

## Decisions — resolved

1. **Addressing mode → merged.** "Back ten seconds" and "the rooftop bit" can name
   the same moment, so S1 is one goal; addressing mode is a property of the
   request, not an individuator.
2. **Magnitude → merged into S5.** A two-step increase can be exactly the "bit
   louder" wanted, so they co-refer. Specification precision is a property.
3. **Intelligibility → stays separate (S6).** Raising overall volume preserves the
   music/dialogue ratio, so no single state satisfies both. Cannot co-refer.
4. **Prohibitions → own shape.** They occupy the `neither` satisfiability cell.
   Further split from preferences by scope (above).
5. **R7 → splits.** A presence confirmation doesn't satisfy the honesty question,
   and neither satisfies "are you bored sitting through this with me." At minimum:
   presence · nature/scope · honesty · company.
6. **Prior state → does not individuate; merge into S4.** Both pair labelers kept
   CancelSkipKeepPlaying and ResumePlayback apart on differing prior states, but the
   *satisfying* state is identical, so they co-refer. This overrides them.
8. **Triage → stays separate (R4).** A recap yields "I know what happened"; triage
   yields "I know whether to bother." Different satisfying states.

7. **Session-bounding → goal.** "Stop after one more episode" constrains playback,
   not the agent, so it isn't a prohibition. Not time-invariant either — it's about
   tonight — so not a preference. Stays in S10.

## Still open

9. **Are the two flags ever genuinely both-required rather than under-determined?**
   Everything in that cell so far resolves to one satisfier once elicited. If some
   goal needs the op *and* the reply to be satisfied, the cell has two distinct
   meanings and needs splitting.

10. **How is a preference acquired?** The test is recurrence-invariance, but people
    state preferences mid-session in the middle of a specific interaction. Deciding
    that "don't do it every time" is a standing rule rather than tonight's complaint
    is an inference, and getting it wrong in either direction is bad: forgetting a
    real preference, or permanently generalising a passing mood.

11. **Prohibition scope and expiry.** Released explicitly in both observed cases —
    but what expires a prohibition nobody releases? "Quiet, this is the bit" ends
    when the bit ends; "don't tell me anything" plausibly ends with the film. Neither
    was ever stated.
