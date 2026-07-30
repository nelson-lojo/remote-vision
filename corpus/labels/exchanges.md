# Labeling: in-session-exchanges.md

Line numbers refer to the numbered lines as they appear in the source file
(blank lines and "N." headers included in the count).

---

## Exchange 1 (lines 2-4)

- **2-4** — **goal**. "Go back like ten seconds... No, further, before he stands up... There, yeah. Thanks."
  - a. Silent test: **silent**
  - b. Satisfaction condition: playback has been rewound to the moment just before he stands up (a point further back than the first ten-second guess), and it stays there until the person says otherwise.
  - c. Name: **precise-rewind-target**
  - d. Nearly right: rewound roughly ten seconds but stopped after the "before he stands up" point (needs further correction, as happened). Clearly wrong: no rewind at all, or a jump to a completely different scene.

## Exchange 2 (lines 7-9)

- **7-9** — **goal**. Whole exchange.
  - a. Silent test: **silent**
  - b. Satisfaction condition: volume sits at a level between "too far down" and the original "bit lower" setting, at which the dialogue is intelligible.
  - c. Name: **dialogue-audible-volume**
  - d. Nearly right: volume adjusted but still slightly too high/too low for comfortable dialogue. Clearly wrong: volume left unchanged, or dropped low enough to lose dialogue again.

## Exchange 3 (lines 12-13)

- **12-13** — **goal**. "Who's the guy in the coat? No, not the one talking, the one behind him by the door."
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person learns who the specific background character (behind the talking man, by the door) is.
  - c. Name: **character-identification**
- **14-15** — **no goal**. "Oh, him. I thought he was in that other thing about the boat. Okay, so I'm making that up." — self-correcting musing; the person retracts the claim themselves before any confirmation could matter.

## Exchange 4 (lines 18-21)

- **18-21** — **goal**. Whole exchange.
  - a. Silent test: **silent**
  - b. Satisfaction condition: subtitles are displayed, in English, showing dialogue only — not the closed-caption variant that includes bracketed sound descriptions (must not be that type).
  - c. Name: **plain-english-subtitles-state**
  - d. Nearly right: subtitles on but the noisy CC variant, or non-English — technically "on" but not what was asked, needing correction. Clearly wrong: subtitles off, or not displayed at all.

## Exchange 5 (lines 24-26)

- **24** — **goal**. "Is this the last episode of the season?"
  - a. **needs-a-reply**
  - b. Loose condition: person is told accurately how many episodes remain in the season.
  - c. Name: **remaining-episode-count-query**
- **26** — **goal**. "Don't play the next one automatically though. I'll say."
  - a. Silent test: **silent**
  - b. Satisfaction condition: the next episode does not begin unless/until this person explicitly asks for it; it must not start on its own.
  - c. Name: **no-autoplay-next-episode**
  - d. Nearly right: a passive "up next" prompt appears but nothing starts. Clearly wrong: the next episode begins playing without an explicit command from the person.
  - *Note: this is a prohibition/constraint on the listener's future behavior — see report section.*

## Exchange 6 (lines 29-31)

- **29-31** — **goal**. Whole exchange (pause, then cancel the pause).
  - a. Silent test: **silent**
  - b. Satisfaction condition: playback paused briefly, then resumed from the same point, with nothing skipped or lost.
  - c. Name: **playback-pause-resume-toggle**
  - d. Nearly right: resumed but a few seconds off from where it paused. Clearly wrong: stays paused, or resumes at a noticeably wrong point (skipped ahead/back).

## Exchange 7 (lines 34-36)

- **34** — **goal**. "What year did this come out?"
  - a. **needs-a-reply**
  - b. Loose condition: person is told the accurate release year.
  - c. Name: **release-year-lookup**
- **35-36** — **no goal**. "Huh, I would have guessed way older... it's the cars, I think" — the person is reasoning out loud about their own surprise, not asking for anything further.

## Exchange 8 (lines 39-41)

- **39-41** — **goal**. Whole exchange.
  - a. Silent test: **silent**
  - b. Satisfaction condition: the dark/shadow regions of the picture are brightened specifically (faces in dark scenes become visible); the rest of the picture's brightness is unaffected.
  - c. Name: **shadow-detail-brightness**
  - d. Nearly right: the right kind of adjustment (shadow-only) applied but not enough to make faces clearly visible. Clearly wrong: overall picture brightness changed instead (the dimension they explicitly rejected), or no change made.

## Exchange 9 (lines 44-46)

- **44-46** — **goal**. Whole exchange (evolves and is corrected mid-exchange).
  - a. Silent test: **silent**
  - b. Satisfaction condition: the intro is not shown/is skipped, AND the recap (if present) is shown, not skipped — the final instruction overrides the earlier one.
  - c. Name: **intro-skipped-recap-shown**
  - d. Nearly right: recap skipped along with the intro (matches the earlier, since-reversed instruction) — looks like compliance but contradicts the final word. Clearly wrong: the intro itself is played in full.

## Exchange 10 (lines 49-51)

- **49-50** — **goal**. "Do you know how this ends? No, don't tell me. I was just wondering if you knew."
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person receives an acknowledgment of whether the listener knows the ending.
  - c. Name: **ending-knowledge-acknowledgment**
- **49-50** (same span, second goal) — **goal**. The implicit prohibition riding along with the question.
  - a. Silent test: **silent**
  - b. Satisfaction condition: the ending is never stated or strongly implied to the person, in this exchange or after, regardless of what else is said.
  - c. Name: **no-ending-spoiler**
  - d. Nearly right: n/a (this is a prohibition, not a silent-completable positive state with a target value) — see report section on pure constraints.
  - **51** — no independent goal; "That's a good answer actually" is the person's approving reaction, not a new request.

## Exchange 11 (lines 54-56)

- **54** — **goal**. "Is she the same actress from the lawyer show?"
  - a. **needs-a-reply**
  - b. Loose condition: person is told correctly whether it's the same actress.
  - c. Name: **actress-crossover-confirmation**
- **55-56** — **no goal**. "Right, I knew it. Different hair though... I like her better mean." — reaction and opinion, nothing further asked.

## Exchange 12 (lines 59-62)

- **59-62** — **goal**. Whole exchange.
  - a. Silent test: **silent**
  - b. Satisfaction condition: playback rewinds to (and through) the phone-call scene so the voice on the other end is audible again, then continues playing forward past that point.
  - c. Name: **phone-call-scene-replay**
  - d. Nearly right: rewound to the right scene but not quite the right moment (needed the "There, yeah" correction). Clearly wrong: rewound to the wrong scene entirely, or stayed paused instead of resuming play.
  - *(Line 61, "we're supposed to think it's the brother," is commentary — no goal.)*

## Exchange 13 (lines 65-68)

- **65-67** — **goal**. "Hey, do you hear all of this?... Is it in there with me or is it just sound to you. Hm. I don't fully understand that but I'll take it."
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person receives a truthful answer about how/whether the listener perceives the show itself versus just ambient audio.
  - c. Name: **listening-nature-disclosure**
- **68** — **goal**. "Volume up two."
  - a. Silent test: **silent**
  - b. Satisfaction condition: volume increased by exactly two units from wherever it currently sits.
  - c. Name: **discrete-volume-increment**
  - d. Nearly right: increased by a close but not exact amount (e.g., one or three units). Clearly wrong: no change, or volume decreased.

## Exchange 14 (lines 71-73)

- **71** — **no goal**. "This part always gets me." — thinking aloud / emotional aside.
- **72** — **goal**. "No, I'm fine. Don't do anything."
  - a. Silent test: **silent**
  - b. Satisfaction condition: the listener takes no action at all in response to the previous remark — no pause, no check-in, no setting change.
  - c. Name: **no-intervention-on-emotional-remark**
  - d. Nearly right: n/a — see report section on pure constraints. Any proactive action, however small, is wrong.
- **73** — **no goal**. "I just say things out loud sometimes." — self-explanation, not a request.

## Exchange 15 (lines 76-78)

- **76** — part of a goal that is reversed later; see below.
- **77** — **goal**. "Actually, what time is it?"
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person is told the correct current time.
  - c. Name: **current-time-query**
- **76 + 78** — **goal** (span, evolving: "Put on the next one" → reversed by "Then no. Don't start it.").
  - a. Silent test: **silent**
  - b. Satisfaction condition: the next episode has not started playing (final instruction overrides the opening one).
  - c. Name: **deferred-episode-start**
  - d. Nearly right: episode queued/ready-to-play but not actually playing. Clearly wrong: the episode is actively playing.

## Exchange 16 (lines 81-83)

- **81** — **goal**. "What's the song in this scene?"
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person is told the correct song title (and ideally artist).
  - c. Name: **song-identification-query**
- **82-83** — **goal**. "Can you write that down somewhere I'll find it later? The list is fine."
  - a. Silent test: **silent**
  - b. Satisfaction condition: the song information is stored somewhere the person will be able to find again later, specifically the kind of place they'd recognize as "the list."
  - c. Name: **song-info-persisted-for-later**
  - d. Nearly right: saved, but somewhere less obviously "the list" (findable with effort). Clearly wrong: not saved anywhere, or saved somewhere the person has no way to locate later.

## Exchange 17 (lines 86-88)

- **86-88** — **goal**. Whole exchange. *(Physical lamp, not the television — see report section.)*
  - a. Silent test: **silent**
  - b. Satisfaction condition: the lamp behind the person is on, at a low level — dimmer than a "reading" brightness, but not so dim as pitch black.
  - c. Name: **ambient-lamp-level**
  - d. Nearly right: lamp on but at reading-level brightness (too bright) or near-off (too dim), needing adjustment. Clearly wrong: lamp left off, or set to full brightness.

## Exchange 18 (lines 91-93)

- **91-93** — **goal**. Whole exchange.
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person is told truthfully whether the listener is always attending to them or only activates on a wake phrase.
  - c. Name: **listening-scope-disclosure**

## Exchange 19 (lines 96-98)

- **96-97** — **goal**. "Mute it for a second, I'm on the phone. Leave the picture up."
  - a. Silent test: **silent**
  - b. Satisfaction condition: audio is muted while the video keeps playing and stays visible on screen (not paused, not turned off).
  - c. Name: **mute-audio-keep-picture**
  - d. Nearly right: audio lowered substantially but not fully muted. Clearly wrong: picture paused/stopped, or audio left unmuted.
- **98** — **goal**. "Okay, back on. Half volume for now, they're still talking to me."
  - a. Silent test: **silent**
  - b. Satisfaction condition: audio is unmuted and set to roughly half of the normal/previous volume level.
  - c. Name: **post-call-half-volume-restore**
  - d. Nearly right: unmuted at a volume noticeably different from half (too loud or too quiet, but not wildly so). Clearly wrong: remains muted, or restored to full volume.

## Exchange 20 (lines 101-103)

- **101-103** — **no goal**. "Wait, why did he lie about the keys? I know you can't know. I'm asking the room." — the person explicitly disclaims that this is directed at the listener; it's addressed to no one/everyone in the room, and line 103 answers their own question. Textbook case of talk aimed at another party (here, the room in general, not the listener).

## Exchange 21 (lines 106-108)

- **106-108** — **goal**. Whole exchange.
  - a. Silent test: **silent**
  - b. Satisfaction condition: playback lands at a point past the filler subplot but still within the current episode (not into the next episode).
  - c. Name: **precise-seek-past-filler**
  - d. Nearly right: overshot into the next episode (as happened, then corrected) or undershot, landing back inside the filler. Clearly wrong: playback jumps to a wrong episode/season entirely with no correction, or doesn't move at all.

## Exchange 22 (lines 111-113)

- **111-113** — **can't tell**. "Do you have a favorite one of these? I know, I know. I asked anyway. If you did have one I bet it'd be something with a lot of talking." The person seems to anticipate there's no real answer to get ("I know, I know") and asks anyway — playful/rhetorical. It's genuinely ambiguous whether they want any reply treated as accountable (something they'd be aggrieved by if handled "wrong") or whether this is just banter with no satisfaction condition at all. See report section.

## Exchange 23 (lines 116-119)

- **116-119** — **goal**. Whole exchange, converging through disambiguation.
  - a. Silent test: **silent**
  - b. Satisfaction condition: the show (not the movie of the same title) begins playing at season 2, episode 3 (the episode where they go to the lake).
  - c. Name: **disambiguated-episode-launch**
  - d. Nearly right: right title but wrong medium (the movie) or right show/season but wrong episode within it — each was a real intermediate miss corrected along the way. Clearly wrong: playing the movie, or a completely unrelated season/episode, with no correction.

## Exchange 24 (lines 122-124)

- **122-124** — **goal**. Whole exchange.
  - a. Silent test: **silent**
  - b. Satisfaction condition: volume raised enough to be heard clearly over the rain outside, but capped below a level that would disturb others sleeping in the house.
  - c. Name: **volume-above-rain-below-house-wake**
  - d. Nearly right: raised, but still competing with the rain (needed "more"), or slightly over the cap. Clearly wrong: no increase at all, or raised to a level plainly loud enough to wake the house.

## Exchange 25 (lines 127-129)

- **127** — **goal**. "Was that a real place they filmed at?"
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person is told correctly whether the filming location is a real place.
  - c. Name: **filming-location-authenticity-query**
- **128-129** — **no goal**. "It looks fake and it's real, that's the funny thing... I'd go there. Not in that weather." — reaction and idle wish, nothing further requested.

## Exchange 26 (lines 132-134)

- **132-134** — **goal**. Whole exchange.
  - a. Silent test: **silent**
  - b. Satisfaction condition: playback is stopped, and the exact position is retained/resumable, for however long the break turns out to be (person will say when to resume).
  - c. Name: **paused-position-preserved**
  - d. Nearly right: paused, but resumes a few seconds off from the true stopping point. Clearly wrong: playback keeps going, or the position is lost/reset by the time they return.

## Exchange 27 (lines 137-139)

- **137** — **goal**. "Who wrote this episode?"
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person is told the correct writer credit for this episode.
  - c. Name: **episode-writer-credit-query**
- **138** — **no goal**. "That name keeps coming up on the good ones." — observation, not a request.
- **139** — **goal**. "Are they the same person who did the one in the hospital? Right, thought so."
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person is told correctly whether the same writer is credited on the hospital episode.
  - c. Name: **writer-crossreference-confirmation**

## Exchange 28 (lines 142-144)

- **142-144** — **goal**. Whole exchange (request reversed mid-exchange).
  - a. Silent test: **silent**
  - b. Satisfaction condition: subtitles continue to display (the final "keep them" overrides the opening "turn off").
  - c. Name: **subtitles-remain-on**
  - d. Nearly right: n/a (binary, and the reversal happened cleanly). Clearly wrong: subtitles turned off.
  - *Related to Exchange 4's subtitle goal in topic, but the satisfaction conditions are not identical (that one specifies English/no-SDH; this one only specifies "stays on") — kept separate, not merged, per the no-merge-by-similarity rule.*

## Exchange 29 (lines 147-150)

- **147** — **goal**. "Play the last two minutes again."
  - a. Silent test: **silent**
  - b. Satisfaction condition: playback rewinds exactly two minutes from where it was and plays forward again from there.
  - c. Name: **replay-last-two-minutes**
  - d. Nearly right: replayed, but not quite a clean two-minute window (a bit short or long). Clearly wrong: no replay happens, or the wrong segment plays.
- **148** — **no goal**. "I want to make sure I saw what I think I saw." — explains motive, not a separate request.
- **149** — **no goal**. "Yeah. Okay. He knew the whole time." — realization/commentary about the show.
- **150** — **can't tell**. "Nothing, I was talking to myself. Sort of to you." The person explicitly hedges on who this was even addressed to. There's no actionable content, but the self-declared ambiguous addressee makes it worth flagging rather than confidently calling "no goal." See report section.

## Exchange 30 (lines 153-155)

- **153-154** — **goal**. "Are you bored, sitting through this with me? That's a very diplomatic thing to say."
  - a. Silent test: **needs-a-reply**
  - b. Loose condition: person receives some response to the question, and line 154 shows they registered its tone (implying a reply happened and its character mattered to them).
  - c. Name: **companion-wellbeing-check**
- **155** — **goal**. "Okay. Next episode then."
  - a. Silent test: **silent**
  - b. Satisfaction condition: the next episode begins playing.
  - c. Name: **advance-to-next-episode**
  - d. Nearly right: episode queued/loading but not yet actually playing. Clearly wrong: the current episode continues, or the wrong episode plays.
- **155** (tail) — **no goal**. "And thanks for the subtitles earlier, that helped." — retrospective gratitude, not forward-looking.

---

# Grouping

Per the rules, a merge is valid only when the satisfaction condition is genuinely
the same — not merely similar machinery (e.g., "adjust volume," "seek playback").
Across all 30 exchanges, almost no two goals share an actually identical
satisfaction condition, because each is tied to a specific point in specific
content or a specific numeric/qualitative target. The one merge I judge
defensible is among the **silent-test = needs-a-reply, loosely-specified**
goals, where the task explicitly permits low resolution: those all reduce to
the same abstract satisfaction condition — *the person receives a true,
responsive answer to exactly what they asked, and nothing else is asserted.*

## Group 1 — "Correct, responsive answer given" (needs-a-reply, merged)
Satisfaction condition (shared): the listener's reply is factually accurate and answers what was actually asked.
- Ex3 character-identification
- Ex5 remaining-episode-count-query
- Ex7 release-year-lookup
- Ex11 actress-crossover-confirmation
- Ex25 filming-location-authenticity-query
- Ex27 episode-writer-credit-query
- Ex27 writer-crossreference-confirmation
- Ex10 ending-knowledge-acknowledgment

## Group 2 — "Answer about the listener itself / the relationship" (needs-a-reply, kept adjacent to Group 1 but not merged into it)
These share Group 1's abstract shape (true, responsive answer) but the subject is the assistant's own nature or the pair's relationship, not the show — different enough in kind that I did not fold them in.
- Ex13 listening-nature-disclosure
- Ex18 listening-scope-disclosure
- Ex30 companion-wellbeing-check

## Groups 3+ — Silent goals (each kept separate; no genuine duplicates found)
- Ex1 precise-rewind-target
- Ex2 dialogue-audible-volume
- Ex4 plain-english-subtitles-state
- Ex5 no-autoplay-next-episode
- Ex6 playback-pause-resume-toggle
- Ex8 shadow-detail-brightness
- Ex9 intro-skipped-recap-shown
- Ex10 no-ending-spoiler
- Ex12 phone-call-scene-replay
- Ex13 discrete-volume-increment
- Ex14 no-intervention-on-emotional-remark
- Ex15 deferred-episode-start
- Ex16 song-info-persisted-for-later
- Ex17 ambient-lamp-level
- Ex19 mute-audio-keep-picture
- Ex19 post-call-half-volume-restore
- Ex21 precise-seek-past-filler
- Ex23 disambiguated-episode-launch
- Ex24 volume-above-rain-below-house-wake
- Ex26 paused-position-preserved
- Ex28 subtitles-remain-on
- Ex29 replay-last-two-minutes
- Ex30 advance-to-next-episode

I considered merging all "seek/rewind playback to a point" goals (Ex1, Ex12,
Ex21, Ex29) since they share a mechanism, and all "set the volume" goals
(Ex2, Ex13, Ex19, Ex24) similarly. I did **not** merge them: each has a
different concrete satisfaction target (audibility-based vs. ambient-noise-based
vs. discrete-increment-based vs. fixed-fraction-based for volume; a specific
narrative beat vs. a fixed time window vs. an episode boundary for seeking),
and sharing machinery is explicitly not sufficient grounds for merging.

---

# Report: items that resisted clean labeling

## Labeled "can't tell"
- **Exchange 22, lines 111-113** — "Do you have a favorite one of these? I know, I know. I asked anyway." The person seems to pre-empt any real answer ("I know, I know") before getting one, suggesting this may be pure banter with no satisfaction condition at all — yet it is phrased and followed up as a real question. I can't tell whether they'd actually be aggrieved by a bad/missing answer or whether any answer at all reads as fine.
- **Exchange 29, line 150** — "Nothing, I was talking to myself. Sort of to you." The person explicitly hedges on the addressee mid-sentence. There is no actionable content either way, but I flag it because it's a rare case where the speaker themselves seems uncertain who they're talking to — worth noting rather than silently folding into "no goal."

## Goals that are purely a constraint on the listener's behavior (not a state to reach)
- **Exchange 5, line 26** — "Don't play the next one automatically." A pure prohibition: nothing positive to achieve, just something to refrain from doing.
- **Exchange 10, lines 49-50** — the implicit no-spoiler rule. Also purely a "don't."
- **Exchange 14, line 72** — "Don't do anything." The purest case in the set — total restraint, no positive target state at all.

## Goals whose satisfaction plausibly depends on *who* is asking
None of the 30 goals unambiguously turn on room-occupant identity, but three
have a soft version of this property worth flagging: in Exchange 5 ("I'll
say"), Exchange 15 ("Then no... I'll say" — implicit), and Exchange 26 ("I'll
tell you"), the person frames the resumption/start trigger as *their own*
future utterance specifically — leaving it ambiguous whether a different
person in the room saying "play it" should count as satisfying the goal, or
whether only this speaker's word counts. I did not treat this as a full
"depends on who's asking" case since no other person is actually in the
scene, but it's the closest the corpus comes to it.

## Goals that have nothing to do with controlling a television
- **Exchange 17, lines 86-88** — turning on/dimming a lamp. Clearly a different device entirely.
- **Exchange 16, lines 82-83** — writing song info down somewhere findable later — a note-taking/memory goal, not playback or display control.
- Softer cases, about the assistant/relationship rather than the screen: Exchange 10's no-spoiler rule (a conversational constraint), Exchange 13 and Exchange 18 (questions about how the listener perceives/attends), and Exchange 30's wellbeing check — none of these change any television state even when "satisfied."

## Anything else that resisted grouping or fit badly
- Exchange 9 and Exchange 15 and Exchange 28 all involve a person reversing
  their own instruction mid-exchange (skip-then-play, start-then-don't,
  off-then-keep-on). I treated each as a single evolving goal whose
  satisfaction condition is defined by the *final* instruction, but this is a
  modeling choice — one could instead read each as two sequential goals
  (the first briefly "satisfied" before being superseded). I chose the single
  final-state reading because the person never treats the earlier state as
  something they needed acknowledged before reversing it.
- Exchange 6 is the cleanest case of a goal that nets out to "no net change
  happened" (pause then immediately un-pause) — it still counts as a real
  goal in the window where it was live, even though the end state matches
  the state before the exchange started.
