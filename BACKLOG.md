# Backlog

Deferred deliberately. Each entry has enough detail to resume without redoing the
sourcing work.

---

## Other event streams (deferred 2026-08-11)

We have one stream: audio description for MAD's 10 eval films, text included, via
AutoAD-Zero (see [`fetch_ad.py`](fetch_ad.py)). That is enough to build and test
against. The rest are known-good and cost nothing but time.

| stream | labels | where it comes from | cost |
|---|---|---|---|
| **subtitle dialogue** | "the bit where she says…" — exact timecodes, and closer to how people actually refer to moments than AD narration | the caption track we already render. Source decision pending: SDH from the stream vs OpenSubtitles (unlicensed) | low |
| **SDH bracket cues** | `sound` events — `[door slams]`, `[gunshot]` | parse brackets out of the same caption track | days |
| **chapter marks** | coarse `scene` nav | container metadata | low |
| **shot boundaries** | "start of this scene", and the backwards anchor that fixes AD's narration lag | TransNetV2 — prior art on `DEPRECATED/kolo-description` | medium |
| **VLM keyframe captions** | `visual` events for titles with no AD | generate; expensive per title | high |

Rationale for all of it is in [`timeline-sources.md`](timeline-sources.md).

## Reference tables, not streams (deferred same day)

- **`MAD_charbank_2023mar.json`** — 1.1 MB of character→actor mappings per MAD film,
  plus `cast_list_for_eval.json`, in `github.com/TengdaHan/AutoAD`. This is
  `actor identification`'s reference answer for exactly our 10 films. One fetch.
- **TMDB / IMDb metadata** — production date, box office, casting: real references for
  `film level factual query`. API path already working in [`catalogue.py`](catalogue.py).
- **Player state** — labels `player info` and all nine 📺 assert-state leaves; the
  reference *is* the state, so there is nothing to annotate.

## Outcome labels — the only unbuilt axis that matters

**Telemetry, specifically user repair.** If Rumi acts and the user immediately undoes
it or repeats the request, that is a labelled *failure*, and the turns and seconds to
recover are a **measured** cost of recovery rather than a hand-assigned one. Everything
else above labels the goal side; this is the only source that labels the outcome side.
It closes the axis [`evals.md`](evals.md) currently lists as unbuilt, and it depends on
the replay work in [`STRATEGY.md`](STRATEGY.md).

## Scope decisions taken

- **Netflix only.** 47 of 637 MAD films. Pluto (115) / Disney (101) / Prime (95) /
  Tubi (80) would more than double the pool and have easier-to-reach AD, but we only
  work with Netflix for now. Probably never revisited.
- **MAD NDA not pursued.** The eval-split annotations we need are already public under
  Apache-2.0; the NDA gates the other 640 films, which we do not need yet.
