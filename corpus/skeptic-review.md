# Adversarial review: what a naive "utterance → TV command" eval misses

Synthetic (LLM-generated 2026-07-30). Prompt: act as skeptical evaluation lead for
a voice assistant that controls a TV and understands what's being watched;
enumerate what a naive command-mapping test plan misses. No product context given.

Kept mostly verbatim. Not all points survive scrutiny — the ones that most changed
our thinking are §1.7, §5, §6.35, §9.49, §9.51, §9.52.

## 1. "Correct" is underspecified
1. "Turn it down" — down from what reference, by how much? No ground truth without asking the user's intent.
2. "Put on something funny" — any comedy is "correct" by literal mapping but may be wildly wrong for the user's actual mood.
3. "Go back to what I was watching" — ambiguous between last channel, last app, or last title if user tab-switched twice.
4. "Skip this part" — skip to when? End of scene, end of ad block, next chapter — all "valid" completions of one utterance.
5. "Make it louder" issued at already-max volume: correct behavior (no-op + notice) vs. naive "map to volume+1" scoring as failure.
6. Pronoun resolution across turns ("play that", "the other one") has multiple plausible referents; grading needs a rubric, not exact-match.
7. Scoring by command-slot accuracy (intent+slots matched) ignores whether the *result* was what a human would call correct — reward hacking on the wrong metric.

## 2. Requests that are not commands at all
8. "Ugh, this show is so boring" — commentary, not a command; correct behavior may be silence, not a channel change.
9. "What's this actor's name?" — an information query the TV should answer, not route to a channel-search command.
10. "Can you believe this ending?" — rhetorical; naive parser may misfire "search: this ending".
11. Talking to another person in the room while the assistant is listening ("hey did you eat?") — must not trigger any action.
12. Singing along with a show's theme song — must not be parsed as a search query for that song.
13. A phone ringing / a person answering "hello?" picked up by the mic — must not be treated as a wake command.
14. Self-correction speech ("no wait, I meant— actually never mind") — needs to detect abandonment, not execute the pre-correction fragment.

## 3. Timing and latency
15. Command issued mid-action (change channel while channel is still loading) — is the second command queued, dropped, or does it interrupt?
16. Rapid double-utterance ("volume up... volume up") — should this be idempotent-additive or does the second get swallowed as an echo/duplicate?
17. Latency budget: a "pause" command that lands 2 seconds late during a climactic scene is a functionally different (worse) outcome than the same delay during a static menu.
18. Time-of-utterance mismatch: user says "record this" but by the time it's processed the scene has changed — did it record the right segment?
19. Barge-in: user starts a new command before the TV finishes acting on the previous one — does the assistant cancel, queue, or ignore?
20. Debounce vs. responsiveness tradeoff: is a 400ms wake-word confirmation delay acceptable, and does the test plan even measure perceived latency vs. just eventual correctness?

## 4. State the user can see but the system can't (or vice versa)
21. "Why is it doing that?" — user sees an on-screen error dialog the assistant may not have visual/state access to; correct behavior is to acknowledge uncertainty, not guess.
22. "Turn off the thing in the corner" — referring to an on-screen overlay (closed captions box, PiP window) that isn't in the assistant's tracked state model.
23. User says "it's frozen" — is the picture actually frozen (needs restart) or is it a slow-loading spinner (needs to wait)? System may not be able to tell without a health probe, but the eval should check it attempts one rather than blindly restarting.
24. Multi-input state: user is on the TV's built-in tuner watching cable, assistant thinks "input" means the streaming app that's backgrounded — divergent state models.
25. HDMI-CEC state race: user manually changed volume on the physical remote a second ago; assistant's internal volume model is now stale — does "turn it up one more" compound correctly on real state or stale state?
26. Parental/profile state: "play something appropriate" depends on which family member's profile is active — is that visible to the assistant, and does behavior change per profile correctly?
27. Multiple TVs/rooms: "turn this off" spoken near TV B might get routed to TV A if mic/speaker topology isn't 1:1 — the eval needs a room-attribution check, not just command correctness.

## 5. Irreversibility and risk-weighted actions
28. "Delete my recordings" / "cancel my subscription" / "uninstall this app" — irreversible or costly actions must be gated behind confirmation; a test plan scoring only "did it execute the mapped command" rewards a dangerous system.
29. "Buy this movie" — financial commitment; correct behavior is confirmation-seeking even if intent-parsing was 100% accurate.
30. Factory reset / clearing watch history via voice — should require extra friction (a second explicit confirmation utterance), and the eval should verify friction exists.
31. Overwriting an existing scheduled recording when it conflicts — correct behavior is to warn, not silently clobber.
32. A child's voice issuing an irreversible purchase or content-rating override — voice-based authorization is weaker than the naive test assumes.
33. "Turn off the whole system" during an active recording — should the system explain the tradeoff before complying?

## 6. Requests correct to refuse or need clarification on
34. "Put on something for the kids" when a mature-rated show is currently playing — should ask who's watching, not guess.
35. Underage user asking for R-rated content — refusal is the *correct* behavior; a naive eval treating refusal as "command not executed = fail" is scoring backward.
36. "Turn up the volume to max" at 2am in a household with sleep-schedule settings — correct behavior may be a soft warning/clarify, not blind compliance.
37. Ambiguous negation: "don't skip the ads" vs. "skip, don't— the ads" — asking for clarification is strictly better than a 50/50 guess, but naive scoring only credits guessing right.
38. Contradictory rapid-fire commands ("play it — no, pause — actually just play") — correct behavior is resolving to final stated intent, but eval must define what "final" means under overlapping ASR windows.
39. Command referencing content the system has no rights/access to — refusal or graceful fallback is correct, not a "command failure."
40. A request that's actually a complaint requiring escalation ("this keeps crashing, I want a refund") — a command-mapper has no slot for it.

## 7. Multi-turn / conversational context
41. Context decay: does "play that again" work correctly 30 seconds after the referent vs. 10 minutes later vs. after a channel change in between?
42. Interleaved topics: user asks TV question, then makes small talk, then returns to "so pause that" — does context survive the interruption?
43. Correcting the system ("no, the other Avengers movie") — must not restart search from scratch; must narrow within established context.
44. False-positive wake detection followed by real silence — did the system take a spurious action, and does the eval even sample for false activations?

## 8. Environmental / adversarial robustness
45. Accents, code-switching mid-sentence, whispered commands (common at night), commands shouted over show audio — a clean-audio test set won't surface the degradation modes that matter most in real living rooms.
46. TV's own audio drowning out the command ("turn it down" spoken while the show is loud) — echo cancellation, tested specifically.
47. Cross-talk from another smart speaker in the room reacting to the same utterance — does double-execution occur?
48. Non-native/ungrammatical phrasing ("channel change to sports one") — the *type* of failure (silent no-op vs. wrong action vs. clarify) matters more than binary pass/fail.

## 9. Scoring methodology critique
49. Binary exact-match slot scoring can't express "acceptable range of correct responses" — need a rubric with partial credit and a "correctly declined to act" category as a *pass*.
50. No held-out set for negative/adversarial utterances means the eval measures the easy 80% and is blind to the 20% causing user-visible harm.
51. No severity-weighted scoring — a wrong "volume +1" and a wrongly-executed "delete recordings" should not count equally in an aggregate accuracy number.
52. No latency percentile tracking (p50/p95 time-to-action) alongside correctness — a "correct but 4 seconds late" pause during live sports is a real failure the eval marks as a pass.
