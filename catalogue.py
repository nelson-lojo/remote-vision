#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx>=0.27"]
# ///
"""Which AD-annotated films are streaming right now — the eval-set intersection.

We want films that (a) have an audio-description corpus we can lawfully use and
(b) are streaming on Netflix today, so the eval matches what a user is actually
watching.

Availability comes from Movie of the Night's `streaming-availability` API via
RapidAPI. The key is read at runtime from the monorepo's `.env.local` and is never
printed or written into any output file.

    uv run catalogue.py --mad --split EVAL       # MAD's 10-film eval subset
    uv run catalogue.py --mad                    # all 650
    uv run catalogue.py --mad --country gb -o catalogue/netflix-gb.json
    uv run catalogue.py --cc                     # CC tier, no key needed
    uv run catalogue.py --findings               # what sourcing turned up
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time

HOST = "streaming-availability.p.rapidapi.com"
# Path to the env file holding RAPID_API_KEY. Overridable, because the default is
# one developer's checkout — anyone else sets MOTN_ENV_FILE instead.
KEYFILE = pathlib.Path(os.environ.get(
    "MOTN_ENV_FILE",
    "/Users/nelson/Downloads/Rumi/code/monorepo/rumi/.env.local")).expanduser()
CATALOGUE = pathlib.Path(__file__).resolve().parent / "catalogue"


def api_key() -> str:
    """Read at runtime from the monorepo env. Never copied into this repo."""
    for line in KEYFILE.read_text().splitlines():
        if line.startswith("RAPID_API_KEY="):
            return line.split("=", 1)[1].strip()
    sys.exit(f"RAPID_API_KEY not found in {KEYFILE}")


# ═══════════════════════════════════════════════════════════════════════════
FINDINGS = """
1. EVERY audio-description corpus is access-gated by form or NDA. A signature
   step, not an engineering step.
     MAD    NDA + form  https://forms.gle/hxR4TrQPFuNGpzcr8
            "Due to copyright restrictions, we will not release the movies."
            -> annotations + pre-extracted features. The ANNOTATIONS are what we
            want (timestamped AD sentences); the CLIP features are not.
     LSMDC  202 films = MPII-MD + M-VAD fused; both need access forms.
            MAD builds atop LSMDC, so LSMDC is a subset of MAD.

2. The NDA gates the ANNOTATIONS, not the TITLE LIST. MAD's own repo omits the
   650 titles, but AutoAD (a separate group's follow-on) publishes the mapping:
   github.com/TengdaHan/AutoAD datasets/mad2imdb.json + mad_split.json.
   Materialised at catalogue/mad-films.json, so the intersection below is
   computable with nothing signed. Resolve by imdb_id -- titles are reconstructed
   from directory keys and their casing/punctuation is approximate.

3. CC-licensed n Netflix = EMPTY. Blender's open movies will never be on Netflix.
   Two tiers, not one intersection:
     tier A (today)     CC films      -> plumbing spike, no licensing friction
     tier B (post-NDA)  MAD n Netflix -> the real eval set
   Do not block A on B.

4. An NDA restricts redistribution: MAD annotations belong in `local/`
   (gitignored), never the committed tree. See DATA.md.

5. MAD's own method IS ad_pipeline.py's L0 diff -- "transcribing the audio
   description track of a movie and automatically detecting and removing sentences
   associated with the actor's speech." Independent validation.
"""

CC_FILMS = [
    ("Big Buck Bunny",    2008, "CC-BY 3.0", "peach.blender.org"),
    ("Sintel",            2010, "CC-BY 3.0", "durian.blender.org"),
    ("Tears of Steel",    2012, "CC-BY 3.0", "mango.blender.org"),
    ("Cosmos Laundromat", 2015, "CC-BY 4.0", "gooseberry.blender.org"),
    ("Spring",            2019, "CC-BY 4.0", "cloud.blender.org"),
    ("Coffee Run",        2020, "CC-BY 4.0", "cloud.blender.org"),
]


# ═══════════════════════════════════════════════════════════════════════════
def lookup(client, key, imdb_id, country):
    """-> dict | None. 404 means the API has no record of the title, which is a
    real answer (not on any service there) and is kept distinct from an error."""
    r = client.get(f"https://{HOST}/shows/{imdb_id}", params={"country": country},
                   headers={"X-RapidAPI-Key": key, "X-RapidAPI-Host": HOST},
                   timeout=30)
    if r.status_code == 404:
        return None
    if r.status_code == 429:
        time.sleep(2)
        return lookup(client, key, imdb_id, country)
    r.raise_for_status()
    return r.json()


# `addon` = a channel bought through another store (e.g. Netflix via a bundle).
# Kept separate from `subscription` because "on Netflix" for our purposes means a
# plain subscription a user already has.
SUBSCRIPTION = {"subscription", "free"}


# This API does NOT report audio-description availability. Verified: a streaming
# option carries only {service, type, link, videoLink, audios, subtitles,
# expiresSoon, availableSince}, and `audios` lists languages with no AD flag.
# An earlier version read a non-existent `audioDescription` key and so reported
# has_ad=False for all 3,866 options — a missing field rendered as a negative
# answer. AD presence is UNKNOWN from this source and must stay unknown.
AD_UNKNOWN = None


def options(show, country):
    out = []
    for o in (show.get("streamingOptions") or {}).get(country, []):
        out.append({"service": o["service"]["id"], "type": o.get("type"),
                    "audios": sorted({a.get("language") for a in (o.get("audios") or [])
                                      if a.get("language")}),
                    "link": o.get("link"),
                    "has_ad": AD_UNKNOWN})
    return out


def main() -> None:
    a = sys.argv

    if "--findings" in a:
        return print(FINDINGS)

    if "--cc" in a:
        print("CC-licensed tier — obtainable today, no form, no key\n")
        for t, y, lic, src in CC_FILMS:
            print(f"  {t:22}{y}  {lic:12}{src}")
        print(f"\n  {len(CC_FILMS)} films, none on Netflix (expected — findings 3).")
        return

    if "--mad" not in a:
        print(__doc__)
        return print(FINDINGS)

    country = (a[a.index("--country") + 1] if "--country" in a else "us").lower()
    service = a[a.index("--service") + 1] if "--service" in a else "netflix"

    cat = json.loads((CATALOGUE / "mad-films.json").read_text())
    films = cat["films"]
    if "--split" in a:
        want = a[a.index("--split") + 1]
        films = [f for f in films if want in f["splits"]]

    # 638 unique ids across 650 keys — dedupe so counts mean something.
    seen, uniq = set(), []
    for f in films:
        if f["imdb_id"] not in seen:
            seen.add(f["imdb_id"])
            uniq.append(f)
    dupes = len(films) - len(uniq)

    key = api_key()
    import httpx
    rows, missing, errors = [], [], []
    with httpx.Client() as client:
        for i, f in enumerate(uniq, 1):
            try:
                show = lookup(client, key, f["imdb_id"], country)
            except Exception as e:                     # noqa: BLE001
                errors.append((f["title"], type(e).__name__))
                continue
            if show is None:
                missing.append(f)
                continue
            opts = options(show, country)
            hit = next((o for o in opts if o["service"] == service), None)
            rows.append({**f, "resolved_title": show.get("title"),
                         "year": show.get("releaseYear"),
                         "options": opts,
                         "on_service": hit["type"] if hit else None,
                         "service_has_ad": hit["has_ad"] if hit else None})
            if i % 50 == 0:
                print(f"  ... {i}/{len(uniq)}", file=sys.stderr)

    on = [r for r in rows if r["on_service"] in SUBSCRIPTION]
    other = [r for r in rows if r["on_service"] and r["on_service"] not in SUBSCRIPTION]
    # deliberately not computed: see AD_UNKNOWN

    print(f"# MAD ∩ {service} · country {country} · {len(uniq)} unique films"
          f"{f' (deduped {dupes})' if dupes else ''}\n")
    for r in sorted(on, key=lambda r: (r["resolved_title"] or "")):
        sp = ",".join(x.replace("V1-", "") for x in r["splits"])
        print(f"  {sp:14}{(r['resolved_title'] or r['title'])[:44]:46}"
              f"{r['year'] or '':>5}")
    print(f"\n  on {service} by subscription      {len(on)}/{len(rows)}")
    print(f"  audio description available?      UNKNOWN — this API does not "
          f"report it (see AD_UNKNOWN)")
    if other:
        print(f"  on {service} but rent/buy/addon  {len(other)}")
    print(f"  no record in the availability API {len(missing)}")
    if errors:
        print(f"  errors                            {len(errors)}  {errors[:3]}")

    from collections import Counter
    svc = Counter(o["service"] for r in rows for o in r["options"]
                  if o["type"] in SUBSCRIPTION)
    print(f"\n  top subscription services across the {len(rows)} resolved films:")
    for s, n in svc.most_common(8):
        print(f"    {s:16}{n:>4}")

    if "-o" in a:
        p = pathlib.Path(a[a.index("-o") + 1])
        p.write_text(json.dumps(
            {"meta": {"service": service, "country": country,
                      "source": "Movie of the Night streaming-availability via RapidAPI",
                      "films_queried": len(uniq), "deduped": dupes,
                      "mad_catalogue": "catalogue/mad-films.json",
                      "note": "availability is time-varying; re-run before trusting"},
             "on_service": on, "other_availability": other,
             "no_record": missing, "all": rows}, indent=1) + "\n")
        print(f"\nwrote {p}")


if __name__ == "__main__":
    main()
