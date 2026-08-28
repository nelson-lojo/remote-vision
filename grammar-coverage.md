# What a full-coverage grammar actually needs

The fixture exercises 6 of 25 leaves. This is what the other 19 need, stated as
concrete artifacts rather than "a world model".

A grammar needs exactly three things per leaf: **slot domains** (what values the
sentence can talk about), a **binding function** (slots → the checker's parameters),
and a **reference resolver** (what the right answer is, for ℹ️ leaves). The binding
function is a few lines. Everything called "world model" is the other two — and it
is not one thing.

**Five of the 19 should not get grammars at all.** `content discovery`,
`recap or explanation`, `invitation to perception`, `embodiment/perception query`
and `viewpoint query` are `judge-sufficiency`: their conditions assert a change in
the user's head with nothing to check against ([`evals.md`](evals.md)). Generating
them produces cases with no verdict. That leaves **14**.

---

## The six artifacts

| # | artifact | what it is, concretely | unlocks | cost |
|---|---|---|---|---|
| 1 | **capability manifest** | the settable properties and their domains: `volume 0–100`, `brightness 0–100`, `subtitles {lang, on/off}`, `audio track`, `playback speed`, `aspect`, `sleep timer`, `HDR` | `adjust brightness`, `adjust device setting`, `rumi capabilities query` | write it down |
| 2 | **home entity manifest** | the same shape, one layer out: `lights {on,off,dim%}`, `blinds {up,down,%}`, `thermostat`, `lock` | `external mutation` | write it down |
| 3 | **screen graph** | navigable surfaces and the layer each sits on — `device OS > app > player`: `home`, `search`, `details/synopsis`, `episode list`, `settings`, `profile`, plus sibling apps and sibling *devices* | `meta nav`, `cross-device nav` | write it down |
| 4 | **trigger grammar** | how a deferral is expressed and what it binds to: absolute (`at nine`), relative (`in ten minutes`), event-conditioned (`when this episode ends`, `after the credits`, `when I fall asleep`) → binding is `(target state, trigger predicate)` | `scheduled player mutation`, `scheduled player/meta nav`, `scheduled external mutation` | write it down + (5) |
| 5 | **timecoded event stream** | **already have it** — `local/events/*.json`, 6,520 AD cues over 10 films | `timeline nav` (have), and the event-conditioned half of (4) and (6) | done |
| 6 | **film metadata** | non-diegetic facts: production date, box office, casting, runtime, director | `film level factual query` | TMDB, API path already working |

Two leaves need a bounded slice of something larger rather than a new artifact:

- **`out-of-film factual query`** — the reference is open-domain in principle. Bound it:
  facts about *this film's* cast in *other* films, or the real events a film depicts.
  TMDB covers the first; that is enough for a grammar.
- **`story factual query`** — "a falsifiable fact about the overall story". The event
  stream plus the character registry we already have covers the diegetic facts an AD
  track states outright.

And two need the artifact the codebook itself is missing:

- **`don't mutate tv`, `shut up`** — the condition omits the duration, which *is* the
  predicate ([`evals.md`](evals.md)). A **prohibition-window vocabulary** — `for a
  minute`, `until the scene ends`, `during this song`, `till I say` — supplies it, and
  the event-conditioned forms lean on (5). This is a codebook gap the grammar exposes,
  not a grammar gap.

## Coverage this buys

| artifact | leaves |
|---|---|
| capability manifest | 3 |
| trigger grammar | 3 |
| screen graph | 2 |
| prohibition windows | 2 |
| home entity manifest | 1 |
| film metadata | 1 |
| bounded out-of-film | 1 |
| event stream + registry | 1 |
| **total** | **14 of 14 buildable leaves** |

Four of the six are manifests — enumerations of what the product can do and what it
can talk to. They are not research; they are a page each, and they should be sourced
from the platform's real API surface rather than invented, or the grammar generates
requests the system could never satisfy.

## The one genuinely hard thing, and we dodge it

**Time-indexed story state** — a function from timecode to the facts established by
then. It is what `recap or explanation` needs, because the correct answer to *"what
did I miss"* is different at 00:12 and 01:40, and an answer that leaks a later fact is
wrong in a way no static reference catches.

We dodge it only because `recap or explanation` is `judge-sufficiency` and is out of
scope on independent grounds. If that leaf is ever built, this is the blocker, and it
is a real research problem — not a manifest.

`story factual query` is the shallow version: facts stated by the AD track, no
monotonicity requirement. Worth keeping the two apart, because they look similar and
one is a page of JSON while the other is not.

## Order to build

1. **Capability + home manifests** (4 leaves). Pure enumeration, and (1) does double
   duty as the *reference* for `rumi capabilities query` — asking what Rumi can do is
   answered by the same list that says what it can do.
2. **Screen graph** (2 leaves). Also the thing that makes `cross-device nav` expressible
   at all — it has **0 instances** in the corpus and was chosen 0 times in 5,850 rater
   choices, so a grammar is the only way it ever gets tested.
3. **Trigger grammar** (3 leaves). Needs the deferred-verdict path in the evaluation harness,
   which is currently stubbed — `⏰` cases cannot conclude at end of turn.
4. **Metadata-backed queries** (2 leaves). TMDB is wired.
5. **Prohibition windows** (2 leaves). Blocked on a codebook decision about duration,
   not on data.

Steps 1–2 are six leaves for two pages of JSON, which is the cheapest coverage
available and roughly doubles the benchmark's span.
