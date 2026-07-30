# Late-night session — goal labels

Source: `corpus/in-session-latenight.md` (70 lines).

## Stage 1 — per-line labels

| Line | Text | Label | Span |
|---|---|---|---|
| 1 | Wait, back up a little. | goal | 1-3 |
| 2 | No, further than that. | goal | 1-3 |
| 3 | Okay, too far, come forward. | goal | 1-3 |
| 4 | What did she just say to him? | goal | 4 |
| 5 | Sorry, I think I closed my eyes for a second. | no goal | — |
| 6 | Was that the same guy from before or a different one. | goal | 6 |
| 7 | Hold on. Hold on. | goal | 7 |
| 8 | Who's that. | goal | 8 |
| 9 | Turn it down a bit. | goal | 9-11 |
| 10 | A little more. | goal | 9-11 |
| 11 | Yeah, that's good. | goal | 9-11 |
| 12 | I don't know where I stopped paying attention. | goal | 12-14 |
| 13 | Somewhere around when they were in the car, I think. | goal | 12-14 |
| 14 | Just take me back to the car part. | goal | 12-14 |
| 15 | Mmm. | no goal | — |
| 16 | Was I asleep for that whole thing? | goal | 16 |
| 17 | Don't let it keep going if I go out. | goal | 17-19 |
| 18 | Like, if I stop talking for a while, just pause it. | goal | 17-19 |
| 19 | Keep an eye on it for me. | goal | 17-19 |
| 20 | Not now, but when this one ends, stop. | goal | 20-22, 26 (discontiguous) |
| 21 | Actually one more after this. | goal | 20-22, 26 |
| 22 | Okay this is the last one, for real. | goal | 20-22, 26 |
| 23 | I said that last time, I know. | no goal | — |
| 24 | What time is it. | goal | 24 |
| 25 | Ugh. Don't tell me that. | no goal | — |
| 26 | Fine. One more. | goal | 20-22, 26 |
| 27 | Softer. | goal | 27-30 |
| 28 | The music's too loud but the talking's too quiet, that's the thing. | goal | 27-30 |
| 29 | Can you just, like, even it out. | goal | 27-30 |
| 30 | Better. | goal | 27-30 |
| 31 | Did he die? Is he dead? | goal | 31 |
| 32 | Oh. Okay. | no goal | — |
| 33 | I knew that was coming. | no goal | — |
| 34 | No I didn't. | no goal | — |
| 35 | Hah. | no goal | — |
| 36 | Shh, I want to hear this part. | no goal | 36-37 |
| 37 | Nothing, sorry, I wasn't talking to you. | no goal | 36-37 |
| 38 | Just leave it. | can't tell | — |
| 39 | Stop, don't say anything. | goal | 39-40 |
| 40 | Don't explain it, I'll figure it out. | goal | 39-40 |
| 41 | Okay now explain it. | goal | 41-42 |
| 42 | Small words. I'm barely here. | goal | 41-42 |
| 43 | Who is she to him again. | goal | 43 |
| 44 | I keep forgetting she's the sister. | no goal | — |
| 45 | That's so sad. | no goal | — |
| 46 | This part always gets me. | no goal | — |
| 47 | Remind me tomorrow to tell Dana about this one. | goal | 47-49 |
| 48 | Not now, tomorrow. | goal | 47-49 |
| 49 | Write that down or whatever you do. | goal | 47-49 |
| 50 | Mm-hm. | no goal | — |
| 51 | What. | goal | 51-54 |
| 52 | I thought you said something. | goal | 51-54 |
| 53 | Are you still there. | goal | 51-54 |
| 54 | Just checking. | goal | 51-54 |
| 55 | You can stay on, I don't mind. | no goal | 55-58 |
| 56 | It's nice having somebody in here. | no goal | 55-58 |
| 57 | That's a weird thing to say to a speaker. | no goal | 55-58 |
| 58 | Whatever, it's late. | no goal | 55-58 |
| 59 | Back ten seconds. | goal | 59-60 |
| 60 | Again. | goal | 59-60 |
| 61 | I heard it, I just didn't understand it. | can't tell | — |
| 62 | This is the third one tonight, isn't it. | goal | 62 |
| 63 | Don't judge me. | can't tell | — |
| 64 | My eyes hurt. | goal | 64-65 |
| 65 | Dim, like, all of it. Everything's too bright. | goal | 64-65 |
| 66 | If I fall asleep don't start the next one. | goal | 66 |
| 67 | Let it play, I'm awake, I'm awake. | goal | 67 |
| 68 | ...where were they going. | can't tell | — |
| 69 | Okay. Okay stop it here. | goal | 69-70 |
| 70 | Leave it right there, I'll come back to it. | goal | 69-70 |

**Counts:** goal = 48 lines, no goal = 18 lines, can't tell = 4 lines (38, 61, 63, 68).

## Stage 2 — per-goal analysis

### A. Lines 1-3 — scrub to a remembered point, corrected live
- Silent test: **silent**
- Satisfaction: playback ends up at the position the person is trying to get back to, as confirmed by their own real-time correction ("too far, come forward") — not any named timestamp, just wherever they stop objecting.
- Name: **ScrubToRememberedSpot**
- Nearly right: stops close but slightly over/undershoots, needing one more small nudge (as actually happened here).
- Wrong: jumps to a position far from any of the corrected range, or doesn't move at all.

### B. Line 4 — what did she just say
- Silent test: needs-a-reply
- Loose condition: person is told what the line of dialogue was.
- Name: **RecapMissedLine**

### C. Line 6 — same or different character
- Silent test: needs-a-reply
- Loose condition: person is told whether the person on screen now is the same one seen earlier.
- Name: **CharacterContinuityCheck**

### D. Line 7 — "Hold on. Hold on."
- Silent test: **silent**
- Satisfaction: playback halts immediately and stays halted until told otherwise.
- Name: **ImmediatePause**
- Nearly right: pause lands a beat late (a second or two of extra playback before it stops).
- Wrong: playback continues, or it pauses and then resumes on its own shortly after.

### E. Line 8 — who's that
- Silent test: needs-a-reply
- Loose condition: person is told the identity of the character on screen.
- Name: **IdentifyOnscreenCharacter**

### F. Lines 9-11 — turn it down / a little more / that's good
- Silent test: **silent**
- Satisfaction: volume settles at the level implicitly approved by "that's good" — a specific loudness reached through live negotiation, not a fixed number.
- Name: **VolumeStepDown**
- Nearly right: lands close to the approved level but requires one more small tweak (as happened between "a bit" and "a little more").
- Wrong: volume increases, or drops so far it's inaudible/mutes.

### G. Lines 12-14 — take me back to the car part
- Silent test: **silent**
- Satisfaction: playback resumes from the specific scene depicting the car ride that immediately preceded when they stopped paying attention — semantic content match, not a timestamp.
- Name: **SeekToCarScene**
- Nearly right: lands in a car scene, but the wrong one (if the show has more than one), or a little before/after the exact right moment.
- Wrong: lands in a scene with no car at all.

### H. Line 16 — was I asleep for that whole thing
- Silent test: needs-a-reply
- Loose condition: person is told whether/how much of the preceding stretch they missed.
- Name: **AskedHowMuchMissed**

### I. Lines 17-19 — don't let it keep going / pause if I stop talking / keep an eye on it
- Silent test: **silent**
- Satisfaction: whenever the person goes quiet/unresponsive for a sustained stretch (signalling they've fallen asleep), playback pauses on its own; while they're still engaged, it does not pause.
- Name: **SleepGuardPause**
- Nearly right: pauses, but only after a long delay past when they actually went quiet; or resumes/re-pauses erratically.
- Wrong: never pauses despite prolonged silence, or pauses while they're actively talking/engaged.

### J. Lines 20-22, 26 — stop when this one ends / actually one more / this is the last one / fine, one more
- Discontiguous span: negotiation is interrupted by an unrelated question (24) and reactions (23, 25).
- Silent test: **silent**
- Satisfaction: playback continues through exactly one more full episode after the one playing when line 20 was said, then does not continue to any further episode — the final agreed count, not any of the intermediate ones.
- Name: **StopAfterOneMore**
- Nearly right: stops one episode early or lets one extra episode play beyond the final agreement.
- Wrong: stops immediately mid-episode, or keeps autoplaying indefinitely.

### K. Line 24 — what time is it
- Silent test: needs-a-reply
- Loose condition: person is told the current time.
- Name: **TimeCheck**
- Not TV control — see report below.

### L. Lines 27-30 — softer / balance complaint / even it out / better
- Silent test: **silent**
- Satisfaction: dialogue becomes clearly audible while the music/score is no longer overpowering it — a *relative balance* between two audio components, independent of overall volume level, confirmed by "better."
- Name: **DialogueMusicBalance**
- Nearly right: overall volume changes (up or down) without fixing the relative imbalance between dialogue and music.
- Wrong: the imbalance gets worse, or one track (dialogue or music) is cut entirely.

### M. Line 31 — did he die, is he dead
- Silent test: needs-a-reply
- Loose condition: person is told the character's fate.
- Name: **CharacterFateCheck**

### N. Lines 39-40 — stop, don't say anything / don't explain it, I'll figure it out
- Silent test: **silent** (satisfaction *is* the absence of speech)
- Satisfaction: the listener does not interject and offers no unsolicited explanation of the plot event; the person is left to work it out themselves.
- Name: **WithholdExplanation**
- Nearly right: a brief neutral sound/ack with no actual content.
- Wrong: launching into an explanation of the plot point unprompted.
- **Flag:** this is purely a constraint on the listener's behavior ("don't do X"), not a state of the world to bring about — see report below.

### O. Lines 41-42 — okay now explain it / small words, I'm barely here
- Silent test: needs-a-reply
- Loose condition: person is given an explanation of the plot point, in simple/short language appropriate for someone who is very tired and only half-following.
- Name: **SimpleExplainNow**

### P. Line 43 — who is she to him again
- Silent test: needs-a-reply
- Loose condition: person is told the character's relationship to him (confirmed elsewhere as "the sister").
- Name: **RelationshipCheck**

### Q. Lines 47-49 — remind me tomorrow to tell Dana / not now, tomorrow / write that down
- Silent test: **either** (could be satisfied by a silent logged reminder delivered tomorrow, or by a spoken one — genuinely ambiguous which the person wants)
- Loose condition: tomorrow, the person is reminded to tell Dana about this episode/moment; nothing about it happens tonight.
- Name: **DeferredReminder**
- Not TV control — see report below.

### R. Lines 51-54 — what / I thought you said something / are you still there / just checking
- Silent test: needs-a-reply
- Loose condition: person is told/reassured that the listener is still present and listening.
- Name: **PresenceCheck**

### S. Lines 59-60 — back ten seconds / again
- Silent test: **silent**
- Satisfaction: playback position moves back roughly ten seconds from wherever it currently is, done twice in succession — landing at roughly twenty seconds before the pre-59 position.
- Name: **IncrementalRewind**
- Nearly right: lands a few seconds off from the requested ten-second increment.
- Wrong: moves forward, or jumps a very different amount of time.

### T. Line 62 — this is the third one tonight, isn't it
- Silent test: needs-a-reply
- Loose condition: person is told/confirmed how many episodes they've watched tonight.
- Name: **EpisodeCountCheck**

### U. Lines 64-65 — my eyes hurt / dim, all of it, everything's too bright
- Silent test: **silent**
- Satisfaction: ambient brightness — screen and/or room, per "all of it, everything" — is reduced to a comfortable level.
- Name: **DimEverything**
- Nearly right: only the screen is dimmed and not the room (or vice versa), when "everything" implied both.
- Wrong: brightness increases, or nothing changes.

### V. Line 66 — if I fall asleep don't start the next one
- Silent test: **silent**
- Satisfaction: if the person falls asleep, no new episode is started automatically; the current one may run to its natural end, but nothing new begins without them.
- Name: **NoAutoplayIfAsleep**
- Nearly right: the next episode is delayed briefly, or starts at very low volume, instead of not starting at all.
- Wrong: the next episode autoplays at full volume while they're asleep.

### W. Line 67 — let it play, I'm awake, I'm awake
- Silent test: **silent**
- Satisfaction: playback continues uninterrupted right now, with no pause triggered despite the person's silence — a real-time override of goal I (SleepGuardPause).
- Name: **OverrideStayPlaying**
- Nearly right: a brief hesitation/near-pause that self-corrects almost immediately.
- Wrong: playback pauses or stops.
- Note: this goal only makes sense read against goal I; it doesn't stand alone.

### X. Lines 69-70 — okay stop it here / leave it right there, I'll come back to it
- Silent test: **silent**
- Satisfaction: playback stops at this exact point, and the position is preserved so the person can resume from here later — explicitly durable, not just an in-the-moment pause.
- Name: **PauseAndBookmark**
- Nearly right: stops at the right point but the resume position isn't reliably preserved (drifts or resets later).
- Wrong: playback continues, or the position is lost/changed.

## Grouping

All 24 goals above were checked for merge candidates. **No merges were made.** Every pair that looked superficially similar (all the seek/rewind goals A/G/S; all three sleep-related goals I/V/W; both audio goals F/L; both pause goals D/X) turned out to have genuinely different satisfaction conditions once stated precisely — see the notes inline above. Grouping by shared *mechanism* (e.g. "these are all seek operations" or "these are all sleep-detection logic") was explicitly rejected per the instructions, since that is not a difference in what the person would recognize as met.

Final group list = the 24 goals A-X listed above, one group each.

## Report — items not to tidy away

**Can't tell (4):**
- Line 38, "Just leave it." — no clear referent (volume? brightness? something off-page?); not enough context to state any satisfaction condition.
- Line 61, "I heard it, I just didn't understand it." — ambiguous whether this is just a reflection on the just-completed rewind (goal S) or an implicit new request for an explanation; no explicit ask is stated.
- Line 63, "Don't judge me." — ambiguous whether serious (a real request that the listener not express judgment) or rhetorical, self-deprecating aside with no actionable content. If serious, it would also belong in the "pure behavioral constraint" bucket below.
- Line 68, "...where were they going." — trailing, drowsy ellipsis; unclear whether directed at the listener as a real question or spoken sleepily with no expectation of a reply.

**Goals that are purely a constraint on the listener's behavior, not a state to reach:**
- N (lines 39-40), "Stop, don't say anything. Don't explain it, I'll figure it out." — the whole content of this goal is a prohibition on the listener's speech, not any state of the world being brought about.
- Line 63 ("Don't judge me"), if taken seriously rather than as a can't-tell rhetorical aside, is the same shape: a constraint on the listener's conduct, not a state to reach.

**Goals whose satisfaction depends on who in the room is asking:** none found. The nearest candidate, lines 36-37 ("Shh, I want to hear this part" / "Nothing, sorry, I wasn't talking to you"), establishes that someone else is in the room and being addressed instead of the listener — but that pair was labeled "no goal" (talk aimed at another person), not a goal with room-dependent satisfaction.

**Things that resisted grouping or fit badly:**
- J (lines 20-22, 26) is discontiguous — the "when to stop watching" negotiation is interrupted by an unrelated time-check (24) and two non-goal reactions (23, 25), so it can't be stated as one clean line range the way most other goals can.
- Q (lines 47-49) resisted the silent/needs-a-reply binary — it was genuinely ambiguous which the person wants, hence labeled "either" rather than picked one way.
- W (line 67) doesn't stand alone; it's only interpretable as a real-time override of goal I (lines 17-19), so evaluating it in isolation from that earlier goal doesn't really make sense.

**Goals that have nothing to do with controlling a television:**
- K (line 24), "What time is it." — a general information query.
- Q (lines 47-49), "Remind me tomorrow to tell Dana about this one... Write that down or whatever you do." — a deferred personal reminder/note-taking request.
- R (lines 51-54), "What. / I thought you said something. / Are you still there. / Just checking." — a check on the listener's own presence/attentiveness, not on anything the television is doing.
