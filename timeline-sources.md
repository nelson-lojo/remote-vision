# Sourcing a timecoded event stream

`timeline nav` is the second-largest leaf (69 entries) and the generator currently
can't produce a realistic case for it. `generate.py` emits *"go back thirty seconds"*
because a delta binds to a number with no world knowledge. What we actually need is
*"go back to where he finds the letter"* — which requires resolving a description to
a timecode, and that needs an **event stream**.

---

## What the stream has to be

A list of typed, timecoded spans. The type matters because different goals resolve
against different types.

| type | source | resolves |
|---|---|---|
| `dialogue` | subtitle track | "the bit where she says she's leaving" |
| `sound` | SDH bracket cues — `[door slams]`, `[gunshot]` | "right before the explosion" |
| `visual` | audio description | "when he finds the letter" |
| `scene` | shot/scene boundaries | "start of this scene", "back a scene" |
| `character` | AD mentions + face/voice ID | "when she first shows up" |
| `chapter` | container chapter marks | coarse fallback |

`timeline nav` and `recap or explanation` resolve against this; `story factual query`
and `actor identification` mostly don't need timecodes at all, just facts.

## The five real sources, ranked by cost to obtain

**1. Subtitles / SDH captions — start here.** Already in the player, exactly
timecoded, no alignment step. Delivered as [WebVTT or TTML in the streaming
manifest](https://medium.com/netflix-techblog/a-scalable-system-for-ingestion-and-delivery-of-timed-text-6f4287a8a600)
(Netflix authors TTML1 and serves WebVTT to iOS). The underrated part is **SDH**, not
plain subtitles: the bracketed non-speech cues are a free, hand-authored event stream
of exactly the kind above. Cheapest possible win — parse brackets out of the caption
track we already render.

Limit: dialogue plus sound only. Silent visual action is invisible, and that is a lot
of what people ask to navigate back to.

**2. Audio description — the best semantic match, and the least obvious.** AD is a
narrator describing *visual* action in the gaps between dialogue, for blind viewers.
That is precisely "what is happening on screen" as timecoded text. Streaming manifests
mark descriptive renditions as a separate audio track, so it can be pulled and
transcribed. It exists for most major-platform catalogue titles because of
accessibility mandates.

Already done at scale by
[**MAD**](https://arxiv.org/abs/2112.00431) (CVPR 2022): 384K sentences grounded in
1,207 hours across **650 movies**, average grounded moment 4.1 seconds — that
granularity is the right order for timeline nav.
[MADv2](https://github.com/Soldelli/MAD) re-transcribes with Whisper. Its ancestors
[LSMDC / MPII-MD](https://arxiv.org/pdf/1501.02530) are the same idea.

**3. Screenplays — rich, but not timecoded, and that is the whole problem.** They
carry what nothing else does: scene headings, action lines, and character *intent*.
But a script has no timestamps, and shooting scripts diverge from the final cut —
scenes are cut, reordered, and rewritten.

The standard fix is to align the script's dialogue against the subtitle track by
dynamic programming, then transfer the timecodes onto the surrounding action lines.
[MovieNet](https://arxiv.org/pdf/2007.10937) documents exactly this (parse the script
into scene cells by regex, then DP-align dialogue to subtitles); the technique goes
back to [Cour et al., Movie/Script](https://link.springer.com/chapter/10.1007/978-3-540-88693-8_12).

Where to get them:
- **Studio FYC / awards PDFs** — final shooting scripts, align far better than drafts.
  Best quality, seasonal availability.
- **Script Slug**, **IMSDb**, **SimplyScripts**, **Daily Script** — large fan archives,
  mixed draft provenance, **no clean licence**.
- Pre-aligned already: **MovieNet** (1,100 movies, 318 with scene-segmentation
  annotations), **ScriptBase** (Gorinski & Lapata).

Verdict: worth it for a handful of reference films, not as the backbone. The
alignment step is the cost, and AD gives you most of the semantic value without it.

**4. Shot / scene boundaries — the grid, not the meaning.** Needed for *"back to the
start of this scene"*, which is a common and currently unservable ask. We have prior
art in-house: `DEPRECATED/kolo-description` sits on a TransNetV2 shot-detection
branch.

**5. VLM captions over keyframes — the fallback.** Generate the stream when none
exists. Expensive per title, but it is the only option for content with no AD and no
script, and it is presumably what Storybase already approximates.

## The sourcing bar is much lower for fixtures than for prod

Worth separating, because it changes what to do first:

**For generated eval fixtures, the event stream is *definitional*, not factual.**
`generate.py` builds the utterance *from* the stream, and the checker reads the same
stream, so a wrong description still produces a correct test — it just produces a less
realistic sentence. Even VLM captions, or a hand-written table for one film, are
sufficient to unblock `timeline nav` generation today.

**For prod, the stream has to be right**, because retrieval quality is the product.
That is where AD and licensing actually matter.

So: don't block the generator on sourcing. Extend `WORLD` with a timecoded event list
for one film, generate against it, and treat source acquisition as the separate track
it is.

## Suggested order

1. **Parse SDH brackets** out of the caption track we already have. Days, not weeks,
   and it yields a real `sound` + `dialogue` stream.
2. **Pull one film's AD track** end to end as a spike — manifest → descriptive
   rendition → ASR → spans. This is the highest-value unknown.
3. **Hand-author a `WORLD` event table for one reference film** so `timeline nav`
   generation is unblocked immediately, independent of 1 and 2.
4. Evaluate **MAD** for offline benchmark use; check its licence before anything
   touches a product path.
5. Script alignment only if scene-level structure turns out to be needed beyond what
   shot detection gives.
