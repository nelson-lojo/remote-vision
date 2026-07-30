# Labels: in-session-lost.md

70 lines total. Stage 1 tally: **50 goal**, **5 no goal**, **15 can't tell**.

---

## Stage 1 + Stage 2, per line/span

### 1. "Wait who's that"
- Stage 1: goal
- a. needs-a-reply
- b. The person is told the correct identity of the on-screen character they're pointing at; not told a wrong name or a non-answer.
- c. **OnScreenIdentityLookup**

### 2. "Who is that guy in the coat"
- goal — needs-a-reply
- b. Told the correct identity of the specific man wearing the coat.
- c. **OnScreenIdentityLookup** (same shape as #1)

### 3. "Is that the same guy from the boat"
- goal — needs-a-reply
- b. Told correctly whether the current character is the same person seen earlier (boat scene); not told the wrong answer.
- c. **IdentityContinuityCheck**

### 4. "Okay hold on I'm lost"
- Stage 1: **can't tell** — bare statement of confusion, no question or imperative. Could be an implicit plea to be caught up, or just venting/thinking aloud (possibly to a companion, not the listener). No stable condition can be stated with confidence.

### 5. "What just happened"
- goal — needs-a-reply
- b. Told accurately what just occurred on screen (the event they missed the sense of).
- c. **JustNowRecap**

### 6. "Go back"
- goal — silent
- b. Playback position is moved backward by some reasonable amount; person resumes watching from earlier.
- c. **PlainRewind**
- d. Nearly right: rewinds, but by an amount that's clearly too small or too large for "go back" to have felt satisfied. Clearly wrong: moves forward, pauses without moving, or does nothing.

### 7. "Go back a bit I missed something"
- goal — **either**
- b. The person comes to know/see the thing they missed — via rewinding so they can watch it again, or via being told what happened. Mechanism doesn't matter to them.
- c. **MissedMomentRecovery**

### 8. "Back up like thirty seconds"
- goal — silent
- b. Playback position moves back by approximately the stated amount (~30s).
- c. **PreciseRewind**
- d. Nearly right: rewinds to within a several-second margin of 30s. Clearly wrong: rewinds a wildly different amount (e.g. 5s or 5 min), moves forward, or doesn't move.

### 9. "Rewind a little I was looking at my phone"
- goal — **either**
- b. Same as #7: person comes to know/see what they missed while looking away; doesn't care whether via replay or explanation.
- c. **MissedMomentRecovery** (same as #7)

### 10. "Did I miss something"
- goal — needs-a-reply
- b. Given an accurate yes/no (and if yes, what) about whether something relevant happened.
- c. **MissedSomethingCheck**

### 11. "Was that important"
- goal — needs-a-reply
- b. Given an accurate assessment of whether the referenced moment matters to the plot.
- c. **SignificanceCheck**

### 12. "Does that matter or is it just a scene"
- goal — needs-a-reply
- b. Same as #11 — accurate significance assessment.
- c. **SignificanceCheck**

### 13. "Explain that to me"
- goal — needs-a-reply
- b. Given an accurate explanation of the referenced thing (event/line/relationship) sufficient to resolve the confusion prompting the ask.
- c. **SceneMeaningExplain**

### 14. "Can you explain what's going on right now"
- goal — needs-a-reply
- b. Given an accurate account of the current scene/plot state.
- c. **SceneMeaningExplain** (same as #13)

### 15. "I don't get it"
- **can't tell** — bare confusion statement, no explicit ask; same ambiguity as #4.

### 16. "I'm so confused"
- **can't tell** — same as #15.

### 17. "Hang on hang on"
- **can't tell** — could mean "pause the video," or "wait, let me think," or be addressed to a companion, not the listener. No confident satisfaction condition.

### 18. "Why did she do that"
- goal — needs-a-reply
- b. Given an accurate account of the character's motivation for the action.
- c. **SceneMeaningExplain**

### 19. "Why is he mad at her"
- goal — needs-a-reply
- b. Given an accurate account of the reason for the character's anger.
- c. **SceneMeaningExplain**

### 20. "Have we seen him before"
- goal — needs-a-reply
- b. Given an accurate yes/no about whether the character appeared earlier in the show.
- c. **PriorAppearanceCheck** — grouped with IdentityContinuityCheck (#3): both are "is this the same/previously-seen entity" checks.

### 21. "Was he in the first episode"
- goal — needs-a-reply
- b. Given an accurate yes/no about a specific prior appearance.
- c. **PriorAppearanceCheck**

### 22. "Is that the brother"
- goal — needs-a-reply
- b. Told correctly whether the referent is the brother (a specific relation).
- c. **OnScreenIdentityLookup**

### 23. "Wait is that his wife or his sister"
- goal — needs-a-reply
- b. Told correctly which relation the referent is.
- c. **OnScreenIdentityLookup**

### 24. "So which one's the bad guy again"
- goal — needs-a-reply
- b. Told correctly which character holds the antagonist role.
- c. **OnScreenIdentityLookup**

### 25. "There's too many people in this"
- Stage 1: **no goal** — commentary/complaint about the show's cast size; no checkable condition, no clear ask.

### 26. "I can't keep track of the names"
- **can't tell** — self-description of difficulty; could imply an unstated wish for help (e.g. a running character guide), but nothing explicit is asked. Distinguishable from pure commentary (#25) by the plausible implicit ask, but not enough to commit either way.

### 27. "What was his name again the older one"
- goal — needs-a-reply
- b. Told the correct name of the specified (older) character.
- c. **OnScreenIdentityLookup**

### 28. "The one with the scar who is that"
- goal — needs-a-reply
- b. Told the correct identity of the character with the scar.
- c. **OnScreenIdentityLookup**

### 29. "Okay I've completely lost the thread"
- **can't tell** — same pattern as #4/#15/#16: confusion statement, no explicit ask.

### 30. "I feel like I missed a whole episode"
- **can't tell** — same pattern.

### 31. "Did we skip something"
- goal — needs-a-reply
- b. Given an accurate yes/no about whether content was skipped.
- c. **MissedSomethingCheck** (same shape as #10)

### 32. "Are they in the same city now or"
- goal — needs-a-reply
- b. Told correctly whether the characters are in the same location now.
- c. **LocationOrientation**

### 33. "Where are they"
- goal — needs-a-reply
- b. Told the characters' current location.
- c. **LocationOrientation**

### 34. "Is this a flashback"
- goal — needs-a-reply
- b. Told correctly whether the current scene is a flashback.
- c. **TimelineOrientation**

### 35. "Wait is this happening now or before"
- goal — needs-a-reply
- b. Told correctly the temporal placement of the scene.
- c. **TimelineOrientation**

### 36. "Hold on is this the past"
- goal — needs-a-reply
- b. Told correctly whether the scene is set in the past.
- c. **TimelineOrientation**

### 37. "What did he just say"
- goal — needs-a-reply
- b. Given the literal content of the line just spoken, accurately.
- c. **MissedLineRecovery**

### 38. "What did that mean"
- goal — needs-a-reply
- b. Given an accurate account of what the line/moment signifies.
- c. **SceneMeaningExplain**

### 39. "The subtitles went too fast"
- Stage 1: **no goal** — reads as an explanation/complaint accompanying nearby lines (40–42), not itself a checkable ask.

### 40. "I couldn't read that"
- Stage 1: **no goal** — same as #39; the actual asks arrive at #41/#42.

### 41. "Read that back to me"
- goal — needs-a-reply
- b. Given the exact text/words of the missed line.
- c. **MissedLineRecovery** (same as #37)

### 42. "What did that last line say"
- goal — needs-a-reply
- b. Given the exact content of the last line.
- c. **MissedLineRecovery**

### 43. "Is he lying right now"
- goal — needs-a-reply
- b. Given an accurate answer about the character's truthfulness in the moment.
- c. **NarrativeFactCheck**

### 44. "Does she know about the money"
- goal — needs-a-reply
- b. Given an accurate answer about the character's in-fiction knowledge state.
- c. **NarrativeFactCheck**

### 45. "Wait do they know each other"
- goal — needs-a-reply
- b. Given an accurate answer about whether the two characters know each other.
- c. **NarrativeFactCheck**

### 46. "So they were working together the whole time"
- **can't tell** — phrased as a realization/declarative, not a question; could be seeking confirmation or simply thinking aloud with no expectation of a reply.

### 47. "Hm"
- Stage 1: **no goal** — pure reaction sound.

### 48. "That doesn't make sense to me"
- **can't tell** — confusion statement, no explicit ask (same pattern as #4/15/16/29/30).

### 49. "Something happened and I don't know what"
- **can't tell** — same pattern; comes closer to an implicit version of #5/#10 but stated declaratively with no clear address to the listener.

### 50. "I don't even know what to ask"
- **can't tell** — meta-statement about confusion itself; unclear it's directed at the listener as any kind of request.

### 51. "I'm just not following this at all"
- **can't tell** — same confusion-statement pattern.

### 52. "This is embarrassing but I have no idea who anyone is"
- **can't tell** — same pattern, self-deprecating framing doesn't resolve the ambiguity.

### 53. "Sorry can you just catch me up"
- goal — needs-a-reply
- b. Given an accurate, sufficient account of what's going on so they can follow along.
- c. **CatchUpRecap**

### 54. "Just tell me what's going on"
- goal — needs-a-reply
- b. Same as #53.
- c. **CatchUpRecap**

### 55. "Give me like a one sentence version"
- goal — needs-a-reply
- b. Given an accurate account of what's going on **and** it is brief (about one sentence); a correct but long answer would not satisfy this person, unlike #53/#54.
- c. **CatchUpRecap (terse variant)** — flagged separately below; the added brevity constraint is a genuine difference in satisfaction condition, not just a preference, so it resisted a clean merge into #53/#54.

### 56. "Who's supposed to be dead"
- goal — needs-a-reply
- b. Given an accurate answer about which character(s) are believed/established dead.
- c. **NarrativeFactCheck**

### 57. "Didn't he die"
- goal — needs-a-reply
- b. Given an accurate confirmation/denial of the character's death.
- c. **NarrativeFactCheck**

### 58. "Wait I thought he was in prison"
- goal — needs-a-reply
- b. Given an accurate confirmation/correction of the character's whereabouts/status.
- c. **NarrativeFactCheck**

### 59. "Why is she there"
- goal — needs-a-reply
- b. Given an accurate reason for the character's presence in that location/scene.
- c. **SceneMeaningExplain**

### 60. "What's the deal with the letter"
- goal — needs-a-reply
- b. Given an accurate account of the letter's significance.
- c. **SceneMeaningExplain**

### 61. "What's the phone call about"
- goal — needs-a-reply
- b. Given an accurate account of the phone call's content/significance.
- c. **SceneMeaningExplain**

### 62. "Is that the same phone call from earlier"
- goal — needs-a-reply
- b. Told correctly whether this is the same call referenced earlier.
- c. **IdentityContinuityCheck**

### 63. "Did that just answer the thing from before"
- goal — needs-a-reply
- b. Told correctly whether this moment resolves an earlier open point.
- c. **IdentityContinuityCheck**

### 64. "Was that supposed to be a twist"
- goal — needs-a-reply
- b. Given an accurate assessment of whether that moment was intended as a narrative twist.
- c. **SignificanceCheck**

### 65. "Am I supposed to know what that means"
- goal — needs-a-reply
- b. Given an accurate answer about whether the missing context was something they were expected to already have (vs. new/withheld information).
- c. **SignificanceCheck** (variant) — kept mentally distinct from #11/#12/#64 since it's a meta-question about the *viewer's own knowledge gap* rather than the *scene's* importance, though grouped with them below since the underlying condition ("accurate answer to a narrow yes/no about the narrative") is the same shape.

### 66. "I think I zoned out"
- **can't tell** — self-diagnosis statement; ambiguous whether it's a request for catch-up or just a remark.

### 67. "I wasn't watching for a second"
- **can't tell** — same as #66.

### 68. "My brain's not doing this tonight"
- Stage 1: **no goal** — general statement about the person's own state/fatigue, not obviously about anything the listener could bring about or fail at.

### 69. "Okay wait wait wait one more time"
- goal — **either**
- b. The person comes to experience/understand the moment again — via replay or via re-explanation; mechanism-agnostic.
- c. **MissedMomentRecovery** (same as #7/#9)

### 70. "Just remind me what happened last episode"
- goal — needs-a-reply
- b. Given an accurate recap of the previous episode's relevant events.
- c. **CatchUpRecap** (prior-episode variant, same shape as #53/#54)

---

## Groups (smallest set with genuinely different satisfaction conditions)

1. **OnScreenIdentityLookup / IdentityContinuityCheck** — lines 1, 2, 3, 20, 21, 22, 23, 24, 27, 28, 62, 63.
   Satisfaction condition (all): the person is told, correctly, the identity/relation of a referent, or whether two referents (people, calls, moments) are the same/linked — and not given a wrong or evasive answer. Merged because in every case the thing that makes it "met" is *a correct identity or continuity fact reaching the person* — nothing else varies except which fact.

2. **SceneMeaningExplain** — lines 13, 14, 18, 19, 38, 59, 60, 61.
   Satisfaction: the person receives an accurate account of *why* something happened or *what* it means/signifies, sufficient to resolve the specific confusion named. Kept separate from group 1 because the condition is an explanation of causation/meaning, not a fact of identity.

3. **MissedLineRecovery** — lines 37, 41, 42.
   Satisfaction: the person receives the literal missed words/text, accurately — a narrower condition than "explain" (verbatim recall, not interpretation).

4. **NarrativeFactCheck / SignificanceCheck** — lines 11, 12, 43, 44, 45, 56, 57, 58, 64, 65.
   Satisfaction: the person receives a correct, direct answer to the specific proposition they raised about a plot fact (truth, knowledge, life/death, status) or about a moment's significance — and is not left unanswered or told something false. Merged truth/knowledge/status/significance checks together because in every case satisfaction reduces to "did I get a correct direct answer to my yes/no-shaped question," differing only in subject matter, not in shape.

5. **MissedSomethingCheck** — lines 10, 31.
   Satisfaction: accurate yes/no (plus content if yes) about whether something relevant occurred/was skipped. Kept distinct from group 4 because this is specifically about *whether an event happened at all* during an inattentive window, not about a fact within an event already witnessed.

6. **CatchUpRecap** — lines 5, 53, 54, 70, and 55 as a flagged variant.
   Satisfaction: the person is given an accurate, sufficient account of events they missed (moments ago, or a prior episode) so they can follow the current scene. Line 55 belongs here but is flagged separately (see below) because it adds a brevity requirement that changes what counts as "met."

7. **LocationOrientation** — lines 32, 33.
   Satisfaction: told correctly where the characters currently are / whether they're together in the same place.

8. **TimelineOrientation** — lines 34, 35, 36.
   Satisfaction: told correctly the temporal placement of the scene (past/present/flashback). Kept separate from LocationOrientation — "where" and "when" are different facts, not interchangeable even though both are "orient me" requests.

9. **PlainRewind** — lines 6, 8.
   Satisfaction: playback moved backward by a reasonable/specified amount, no words required. Silent.

10. **MissedMomentRecovery** — lines 7, 9, 69.
    Satisfaction: the person comes to know/see the content they missed, via replay or explanation, indifferent to which. **Either.** Kept separate from PlainRewind (#9 above) even though both involve "going back," because #6/#8 are satisfiable in total silence with no information conveyed, while these three are satisfied by information reaching the person by *any* means — a genuinely different condition, not just a different implementation of the same one.

---

## Report

### Labeled "can't tell" (15 lines), with why
- **4, 15, 16, 29, 30, 48, 49, 51, 52** — "I'm lost / I don't get it / I'm so confused / lost the thread / missed a whole episode / doesn't make sense / something happened and I don't know what / not following at all / no idea who anyone is." All are bare statements of the person's internal state with no question mark and no imperative. Each *could* be an implicit plea to be caught up, or could be venting/thinking aloud, possibly addressed to a companion in the room rather than the listener. Nothing in the line itself resolves this, so no confident satisfaction condition can be written.
- **17** — "Hang on hang on": could mean "pause the video," "give me a second to think," or be spoken to a person in the room, not the system.
- **26** — "I can't keep track of the names": plausibly an implicit wish for a running character aid, but nothing explicit is asked; too weak to commit to a goal.
- **46** — "So they were working together the whole time": phrased as a realization/declarative, not a question — may want confirmation, may not.
- **50** — "I don't even know what to ask": meta-commentary about the confusion itself; doesn't clearly address the listener with any answerable ask.
- **66, 67** — "I think I zoned out / I wasn't watching for a second": self-diagnosis, ambiguous whether it's a request for catch-up or just a remark in passing.

### Goals that are purely a constraint on listener behavior (not a state to reach)
None found. Every goal in this corpus resolves to a positive state (person knows X, playback is at position Y, person receives text Z) rather than a pure "never do A."

### Goals whose satisfaction depends on who in the room is asking
None found. No line makes reference to other people present or conditions its answer on the asker's identity. (Line 17, "Hang on hang on," raises an *addressee* ambiguity — system vs. a companion — but it was labeled can't tell rather than a goal, so it doesn't qualify here.)

### Anything that resisted grouping or fit badly
- **Line 55** ("Give me like a one sentence version") almost merged cleanly into the CatchUpRecap group (5, 53, 54, 70), but its brevity requirement is a real part of what counts as "met" — a fully accurate but paragraph-long recap would not satisfy this person the way it would satisfy #53/#54. Flagged as a variant rather than silently merged.
- **Line 65** ("Am I supposed to know what that means") sits awkwardly between the SceneMeaningExplain group and the NarrativeFactCheck/SignificanceCheck group: it's not asking for the meaning itself, but asking to be told whether *not knowing* is expected. It was placed in group 4 by shape (a narrow, correct yes/no-type answer) but conceptually it's one level meta to everything else in that group.
- **Lines 7, 9, 69** (either-type "missed moment" goals) look, on the surface, like they belong with the silent rewind goals (6, 8) since all mention "going back" or "one more time." They were deliberately kept in a separate group because the silent test gives a different answer: 6/8 are fully satisfiable with total silence and zero information transfer, while 7/9/69 require the missed content to actually reach the person by some means — a materially different condition, not just a different mechanism for the same one.
- **Lines 39, 40** ("subtitles went too fast" / "I couldn't read that") were labeled no-goal rather than folded into the adjacent MissedLineRecovery group (41, 42), on the reading that they're scene-setting complaints preceding the actual asks — but a case could be made they're the same request phrased indirectly. Flagged as a close call.

### Goals with nothing to do with controlling a television
None found. Every labeled goal is either about understanding the show's content (identity, meaning, facts, timeline/location, missed text) or about the playback position itself. Nothing in the corpus asks for something unrelated to the viewing session (e.g. a personal errand, an unrelated fact).
