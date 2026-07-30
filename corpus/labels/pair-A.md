# Labeling: in-session-pair.md

## Stage 1 — per-line labels

Judgment on addressee is mine, using the given tags only as evidence, not ground truth.

| Line | Text (abridged) | Addressee (my read) | Label |
|---|---|---|---|
| 1 | Turn it up a bit. | system | goal |
| 2 | It's already loud. | partner | no goal |
| 3 | Not for me it isn't... | partner | no goal |
| 4 | Up two. | system | goal |
| 5 | That's plenty. Stop there. | ambiguous (system? partner?) | **can't tell** |
| 6 | Who's the guy in the coat? | partner | no goal |
| 7 | He's the brother. | partner | no goal |
| 8 | Don't do that. | partner | no goal |
| 9 | That's not a spoiler... | partner | no goal |
| 10 | Who plays the man in the grey coat? | system | goal |
| 11 | Wilkins or Wilkinson, something. | partner | no goal |
| 12 | I said I'd ask it. | partner | no goal |
| 13 | Well it was taking a while. | partner | no goal |
| 14 | What else has he been in? | system | goal |
| 15 | Oh, the boat one! With the dog. | partner | no goal |
| 16 | Back fifteen seconds. | system | goal |
| 17 | Why, what did you miss? | partner | no goal |
| 18 | She said a name and I didn't catch it. | partner | no goal |
| 19 | Fine, but don't do it every time, it kills it. | partner | no goal (see note below) |
| 20 | Sorry, could you go back fifteen seconds, please. | system | goal |
| 21 | See, that's what I thought she said. | partner | no goal |
| 22 | Subtitles. | system | goal |
| 23 | No. No subtitles, I read them instead of watching. | partner | no goal (see note below) |
| 24 | Then you can hear it and I'll read it. | partner | no goal |
| 25 | That's not how it works, my eyes just go there. | partner | no goal |
| 26 | Off again. | system | goal |
| 27 | Thank you. | system | no goal (courtesy, not a request) |
| 28 | You don't have to thank it. | partner | no goal |
| 29 | I know I don't have to. | partner | no goal |
| 30 | It's not keeping score. | partner | no goal |
| 31 | How much is left? | ambiguous, leaning partner | **can't tell** |
| 32 | Twenty-two minutes. | partner | no goal |
| 33 | She's guessing, I want the real number. | partner | no goal |
| 34 | How long is left in the episode? | system | goal |
| 35 | Ha. Twenty-three. Close enough. | partner | no goal |
| 36 | Skip this bit. | system | goal |
| 37 | Don't skip, I've never seen it. | partner | no goal |
| 38 | It's four minutes of a man walking. | partner | no goal |
| 39 | It's four minutes of him deciding. | partner | no goal |
| 40 | Ignore that, keep playing. | system | goal |
| 41 | Fine. But when he gets in the car... | partner | no goal |
| 42 | Pause. | system | goal |
| 43 | What now? | partner | no goal |
| 44 | Tea. Do you want tea. | partner | no goal (unrelated to TV) |
| 45 | Not if it means pausing for ten minutes. | partner | no goal |
| 46 | Set a timer for three minutes. | system | goal |
| 47 | Is she in this one or does she come in later? | partner | no goal |
| 48 | Later. Episode after, I think. | partner | no goal |
| 49 | You think, or you know? | partner | no goal |
| 50 | Resume. | system | goal |
| 51 | Did it hear me? | partner | no goal |
| 52 | It heard you, it's just slow tonight. | partner | no goal |
| 53 | It's been weird since the update. | partner | no goal |
| 54 | Play. | system | goal |
| 55 | There. See. Car. | partner | no goal |
| 56 | That's not the same as you being right. | partner | no goal |
| 57 | Wait, is that the same house from the start? | partner | no goal |
| 58 | It is. Look at the door. | partner | no goal |
| 59 | Don't tell me. | partner | no goal |
| 60 | I'm looking at a door. | partner | no goal |
| 61 | What year is this set in? | system | goal |
| 62 | Nineteen seventy-something... | partner | no goal |
| 63 | It says nineteen sixty-eight. | partner | no goal |
| 64 | Then the cars are wrong. | partner | no goal |
| 65 | Volume down one. This bit's shouty. | system | goal |
| 66 | Now you want it quieter. | partner | no goal |
| 67 | Now it's shouting, that's different. | partner | no goal |
| 68 | Ask it who directed this, I keep meaning to look. | partner (request to relay) | no goal (addressee is the human, not the system) |
| 69 | Who directed this? | system | goal |
| 70 | Don't say anything, don't say anything, this is the bit. | ambiguous (system? partner?) | **can't tell** |

**Stage 1 counts: 18 goal, 49 no goal, 3 can't tell (lines 5, 31, 70).**

---

## Stage 2 — per-goal analysis

### Line 1 — "Turn it up a bit."
- Silent test: **silent**
- Satisfaction condition: the volume level after the request is audibly higher than it was immediately before, by a modest amount.
- Name: **NudgeVolumeUp**
- Nearly right: raises volume but overshoots far past "a bit"; or takes several seconds to take effect. Clearly wrong: volume unchanged, decreased, or muted.

### Line 4 — "Up two."
- Silent test: **silent**
- Satisfaction condition: volume level is exactly two units higher than before the request.
- Name: **VolumeUpByTwo**
- Nearly right: moves by one adjacent unit (1 or 3) in the right direction. Clearly wrong: moves in the wrong direction, mutes, or doesn't move.

### Line 10 — "Who plays the man in the grey coat?"
- Silent test: **needs-a-reply**
- Satisfaction condition (loose): the asker is told the correct actor's name for that character.
- Name: **IdentifyActorQuery**

### Line 14 — "What else has he been in?"
- Silent test: **needs-a-reply**
- Satisfaction condition (loose): the asker is told accurate other credits for that same actor.
- Name: **ActorFilmographyQuery**

### Lines 16 & 20 — "Back fifteen seconds." / "Sorry, could you go back fifteen seconds, please."
(Treated as one goal — see grouping.)
- Silent test: **silent**
- Satisfaction condition: playback position is moved backward by fifteen seconds from where it stood at the moment of the request, then continues normally.
- Name: **Rewind15**
- Nearly right: rewinds the right direction but by a visibly different amount (e.g. 5s or 30s), or with a couple seconds' timing slop. Clearly wrong: fast-forwards, restarts the episode, pauses instead of seeking, or does nothing.

### Line 22 — "Subtitles."
- Silent test: **silent**
- Satisfaction condition: captions become visible on screen, in the show's spoken language, without changing anything else (audio untouched).
- Name: **SubtitlesOn**
- Nearly right: captions appear but in the wrong language or out of sync. Clearly wrong: audio description turns on instead, audio mutes, or nothing changes.
- **Note:** the two people in the room want opposite things here (see line 23) — flagged below as an addressee-dependent goal.

### Line 26 — "Off again."
- Silent test: **silent**
- Satisfaction condition: captions are no longer visible on screen.
- Name: **SubtitlesOff**
- Nearly right: captions disappear after a short delay. Clearly wrong: captions remain, or an unrelated setting changes instead (e.g. volume mutes).

### Line 34 — "How long is left in the episode?"
- Silent test: **needs-a-reply**
- Satisfaction condition (loose): the asker is told the accurate remaining runtime of the current episode.
- Name: **RemainingTimeQuery**

### Line 36 — "Skip this bit."
- Silent test: **silent**
- Satisfaction condition: playback jumps forward past the currently-referenced scene, landing at the start of a distinctly different scene.
- Name: **SkipSceneForward**
- Nearly right: skips forward but lands slightly before/after the scene boundary. Clearly wrong: skips backward, pauses, or does nothing.

### Line 40 — "Ignore that, keep playing."
- Silent test: **silent**
- Satisfaction condition: the just-issued skip (line 36) does not happen; playback continues uninterrupted, in place, at normal speed.
- Name: **CancelSkipKeepPlaying**
- Nearly right: a brief stutter/pause before settling back into normal continuous playback. Clearly wrong: the skip happens anyway, or playback stops/pauses.

### Line 42 — "Pause."
- Silent test: **silent**
- Satisfaction condition: playback stops advancing and holds on the current frame until told otherwise.
- Name: **PauseNow**
- Nearly right: pauses after a short perceptible lag. Clearly wrong: keeps playing, skips, or exits/closes the show.

### Line 46 — "Set a timer for three minutes."
- Silent test: **silent** (a chime/notification satisfies it without any words being said)
- Satisfaction condition: exactly three minutes after the request, the person receives a noticeable alert; no alert fires before that.
- Name: **ThreeMinuteTimer**
- Nearly right: alerts a handful of seconds early/late, or the alert is too quiet to notice easily. Clearly wrong: no alert ever fires, the duration is wildly off, or it alerts immediately.
- **Note:** this goal has nothing to do with controlling the television — see report below.

### Lines 50 & 54 — "Resume." / "Play."
(Treated as one goal — see grouping.)
- Silent test: **silent**
- Satisfaction condition: playback continues moving forward from the paused position.
- Name: **ResumePlayback**
- Nearly right: resumes after a short delay. Clearly wrong: stays paused, restarts from the beginning, or jumps to a different position.

### Line 61 — "What year is this set in?"
- Silent test: **needs-a-reply**
- Satisfaction condition (loose): the asker is told the correct year the show is set in.
- Name: **SettingYearQuery**

### Line 65 — "Volume down one. This bit's shouty."
- Silent test: **silent**
- Satisfaction condition: volume level is exactly one unit lower than before the request.
- Name: **VolumeDownByOne**
- Nearly right: moves down by a different small amount (e.g. 2). Clearly wrong: volume increases, mutes entirely, or is unchanged.

### Line 69 — "Who directed this?"
- Silent test: **needs-a-reply**
- Satisfaction condition (loose): the asker is told the correct director's name.
- Name: **DirectorQuery**

---

## Grouping

Smallest set of genuinely distinct satisfaction conditions (16 groups from 18 goal instances):

1. **NudgeVolumeUp** (L1) — volume rises by a modest, unspecified amount.
2. **VolumeUpByTwo** (L4) — volume rises by exactly 2.
3. **Rewind15** (L16, L20 — merged: identical condition, "back 15s") — playback moves back exactly 15s.
4. **SubtitlesOn** (L22) — captions visible.
5. **SubtitlesOff** (L26) — captions not visible.
6. **IdentifyActorQuery** (L10) — correct actor name conveyed.
7. **ActorFilmographyQuery** (L14) — correct other-credits conveyed.
8. **RemainingTimeQuery** (L34) — correct remaining runtime conveyed.
9. **SkipSceneForward** (L36) — playback jumps past current scene.
10. **CancelSkipKeepPlaying** (L40) — no skip; continuous playback maintained.
11. **PauseNow** (L42) — playback held/frozen.
12. **ThreeMinuteTimer** (L46) — alert fires at the 3-minute mark, not before.
13. **ResumePlayback** (L50, L54 — merged: identical condition, "continue forward from paused") — playback resumes forward.
14. **SettingYearQuery** (L61) — correct setting year conveyed.
15. **VolumeDownByOne** (L65) — volume falls by exactly 1.
16. **DirectorQuery** (L69) — correct director conveyed.

Merges made: only the two literal repeats (L16/L20 rewind; L50/L54 resume), because in each case the world-state that counts as "met" is identical between the two lines, not merely similar in mechanism.

Merges explicitly rejected:
- **SkipSceneForward** vs. **CancelSkipKeepPlaying** — opposite outcomes (jump vs. no-jump), not a merge candidate despite both being playback-navigation commands.
- **SubtitlesOn** vs. **SubtitlesOff** — opposite display states.
- **CancelSkipKeepPlaying** vs. **ResumePlayback** — surface-similar ("get the show playing") but rejected: CancelSkipKeepPlaying's condition is about *not interrupting* an already-playing stream, while ResumePlayback's condition is about *transitioning* a stopped stream back into motion. Different prior states, different thing being verified.
- The five informational queries (actor, filmography, remaining-time, setting-year, director) are not merged into one "answer the question" bucket. They share a shallow schema (system says a true fact back), but that's a mechanism observation, not a shared satisfaction condition — the actual fact asserted, and thus what counts as "met," differs in content for each.

---

## Report — items not to tidy away

### Labeled `can't tell`, with why
- **Line 5** ("That's plenty. Stop there.") — could be a command to the system to halt a volume ramp in progress, or an aside to the partner about the previous exchange. No clean disambiguator; the two readings imply different addressees entirely.
- **Line 31** ("How much is left?") — no marked addressee cue; the follow-through (a partner's guess at L32, then dissatisfaction at L33, then an explicit system-directed rephrase at L34) is consistent with either "asked the room generally" or "asked the partner specifically." I leaned toward partner for the writeup but don't think it's resolvable from the text.
- **Line 70** ("Don't say anything, don't say anything, this is the bit.") — could be hushing the partner (stop talking, we're at the climax) or suppressing the system's pending spoken answer to the L69 director question. Both are completely ordinary things to say in this exact spot; I could not find a tiebreaker.

### Goal that is purely a constraint on the listener's behavior, not a state to reach
- **Line 70**, if read as system-directed (see above), is this exactly: "don't say anything" specifies no target state to bring about, only an ongoing prohibition on speaking during an unspecified interval. Flagging even though it landed in `can't tell` rather than `goal`, because if it is a goal, it's a clean example of this category — it can't be restated as "reach condition X," only as "refrain from Y for a while."
- **Line 19** ("Fine, but don't do it every time, it kills it.") was labeled no-goal / addressed-to-partner, but it is worth a second look: read as a standing instruction about the system's future behavior (don't over-trigger rewinds), it would also be a pure behavioral constraint with no terminal state — there's no "done," just a continuous restriction. I did not label it a goal because the tag and surrounding lines read as a complaint about the partner's decision to interrupt the show, not an instruction to the system, but the sentence would work equally well addressed either way.

### Goal whose satisfaction depends on who in the room is asking
- **SubtitlesOn / SubtitlesOff** (L22, L26) is a direct case: line 23 shows one person in the room actively does not want subtitles ("I read them instead of watching"), while the other evidently does. "Subtitles satisfied" for one person is "subtitles violated" for the other — the same on/off state cannot satisfy both, and which one counts depends entirely on who you'd ask. Line 24's proposed compromise ("you can hear it and I'll read it") is itself an attempt to route around this rather than resolve it.

### Goal that's purely interpersonal (addressee is a person, not the system)
- **Line 68** ("Ask it who directed this, I keep meaning to look.") is a request, but its addressee is the partner, not the system — it's asking a human to perform an action (relay a question), which the partner then does at line 69. I did not count line 68 itself as a system-directed goal for that reason, even though it's clearly a real request with a real satisfaction condition ("the other person asks the system").

### Goal that has nothing to do with controlling a television
- **ThreeMinuteTimer** (L46) — a kitchen/tea timer, prompted by the tea conversation at L44–45, not by anything about the show or the playback device. It happens to be routed through the same voice interface as all the TV commands, but its satisfaction condition has zero connection to the television.
- Relatedly, **line 44** ("Tea. Do you want tea.") is the clearest non-TV content in the whole transcript — flagged even though it's a no-goal line, since it's the thing that motivates the one goal above that's off-topic for TV control.

### Anything that resisted grouping or fit badly
- The near-merge of **CancelSkipKeepPlaying** and **ResumePlayback**, discussed above under rejected merges — both are "make the video play," and it's tempting to fold them together, but they start from different states (interrupted-mid-play vs. paused) and I judged that difference to be about satisfaction, not just mechanism, so I kept them apart. This is the one place I went back and forth.
- **Line 33** ("She's guessing, I want the real number.") sits right at the boundary between a complaint-to-partner and an implicit demand-to-system; I called it no-goal/partner but it's a soft call, one line before the actual system-directed rephrase at L34 makes the same request explicit.
