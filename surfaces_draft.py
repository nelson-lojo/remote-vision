#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""My assignment of surfaces to leaves, plus the short list I could not settle.

The sort tool asked the coder to do 25 screens over a 271-surface pool. Most of that
pool is not a judgement call — `the blinds` is `external mutation` and nobody needs
to rule on it. Presenting the whole thing as work was the error.

So: I assign what is decidable, and hand over only what is not. Three reasons a
surface lands in the OPEN list, and they need different answers:

  AMBIGUOUS   it plausibly names the thing for two leaves, and which one depends on
              a distinction the codebook may or may not intend. These are the
              valuable ones — each becomes a minimal pair.
  UNKNOWN     I cannot place it at all.
  JUNK?       extractor noise I would drop, listed so dropping it is the coder's
              call rather than mine — a filter that removes "a bit" also removes
              "the start".

  uv run surfaces_draft.py            # what I decided, and what I did not
  uv run surfaces_draft.py --open     # only the open questions
  uv run surfaces_draft.py --json     # local/surfaces-draft.json
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
LEAVES = {l["name"] for l in CB["leaves"]}
COND = {l["name"]: l["condition"] for l in CB["leaves"]}
CATEGORY = {l["name"]: l["category"] for l in CB["leaves"]}

# ═══════════════════════════════════════════════════════════════════════════
# SETTLED — no judgement needed
# ═══════════════════════════════════════════════════════════════════════════
ASSIGNED = {
 "adjust volume": [
   "the volume", "the sound", "the loudness", "the levels"],
 "adjust brightness (adjust device setting)": [
   "the brightness", "the screen", "the display", "the backlight", "the contrast"],
 "adjust device setting": [
   "the audio track", "the dub", "the english track", "the original language",
   "the speed", "the playback speed", "the frame rate", "the aspect",
   "the black bars", "the zoom", "the picture size", "HDR", "the colour"],
 "subtitles setting (player state edit)": [
   "the subtitles", "the subs", "the captions", "the closed captions", "the CC"],
 "timeline nav": [
   "the timeline", "the scrubber", "the last bit", "the beginning", "the start",
   "this scene", "the previous scene", "the next scene", "that scene",
   "the credits", "the end credits", "the intro", "the opening",
   "the title sequence", "chapter two", "the ad break", "the bit before the ads",
   "the part where they meet", "the bit you just skipped"],
 "player info": [
   "where we are", "how far in we are", "how much is left", "the runtime left",
   "the position"],
 "meta nav": [
   "the info page", "the about page", "search", "the search screen",
   "the search bar", "home", "the main menu", "the home screen",
   "the episode list", "the season", "the other episodes", "settings",
   "the settings menu", "the audio settings", "the subtitle settings",
   "the other app", "the other streamer", "Netflix", "iPlayer", "the app"],
 "cross-device nav": [
   "the Xbox", "the console", "the PlayStation", "the cable box",
   "the DVD player", "HDMI 2", "the other input", "the source", "the TV itself",
   "the bedroom TV", "the tablet"],
 "external mutation": [
   "the lights", "the lamp", "the overhead", "the big light", "the side light",
   "the blinds", "the curtains", "the shades", "the heating", "the aircon",
   "the fan", "the temperature", "the front door", "the doorbell"],
 "actor identification": ["the actor", "the actress"],
 "immediate factual query": [
   "the man in the grey coat", "that guy", "the woman at the bar", "her", "him",
   "the character", "the guy who just spoke", "the one in the hat", "the villain",
   "the main guy", "the one who died"],
 "story factual query": ["the plot", "the story", "the story so far", "the twist"],
 "recap or explanation": ["what just happened", "what I missed", "why she did that",
   "the part I missed"],
 "film level factual query": [
   "the director", "the release date", "the year", "the budget", "the box office",
   "the cast", "the crew", "the runtime", "the rating", "the certificate",
   "the soundtrack", "the reviews"],
 "out-of-film factual query": [
   "the book it's based on", "the real story behind it", "his other films",
   "her other films", "where else I've seen her", "the show she was in"],
 "rumi capabilities query": [
   "what you can do", "what you're able to do", "your features"],
 "embodiment/perception query": [
   "whether you can hear me", "whether you're watching"],
 "invitation to perception": ["whether you saw that", "his face", "the background"],
 "viewpoint query": ["what you think", "your opinion", "what you reckon"],
 "shut up": ["talking", "interrupting", "the noise you make", "saying anything"],
 "don't mutate tv": ["changing things", "touching the settings", "doing anything"],
 "content discovery": ["my list", "the watchlist"],
 "scheduled player mutation": ["the auto-play", "the next episode countdown"],
 "scheduled player/meta nav": ["continue watching"],
 "scheduled external mutation": [],
}

# ═══════════════════════════════════════════════════════════════════════════
# OPEN — the judgement calls, with what turns on each
# ═══════════════════════════════════════════════════════════════════════════
OPEN = [
 ("the audio", "AMBIGUOUS", ["adjust volume", "adjust device setting"],
  "loudness or which track — 'fix the audio' could be either"),
 ("the language", "AMBIGUOUS",
  ["subtitles setting (player state edit)", "adjust device setting"],
  "the sharpest pair in the set: subtitle language vs dub language"),
 ("the picture", "AMBIGUOUS",
  ["adjust brightness (adjust device setting)", "adjust device setting"],
  "brightness or aspect/zoom"),
 ("the noise", "AMBIGUOUS", ["adjust volume", "shut up"],
  "the TV's noise or Rumi's"),
 ("the audio description", "AMBIGUOUS",
  ["adjust device setting", "subtitles setting (player state edit)"],
  "an audio track by mechanism, an accessibility text stream by function"),
 ("the described audio", "AMBIGUOUS",
  ["adjust device setting", "subtitles setting (player state edit)"], "same as above"),
 ("the sleep timer", "AMBIGUOUS",
  ["adjust device setting", "scheduled player mutation"],
  "setting a timer IS the goal, vs deferring a stop — does naming the timer decide it?"),
 ("the timer", "AMBIGUOUS",
  ["adjust device setting", "scheduled player mutation"], "as above"),
 ("the next episode", "AMBIGUOUS",
  ["meta nav", "scheduled player/meta nav"],
  "going there now vs when this one ends"),
 ("the recap", "AMBIGUOUS", ["timeline nav", "recap or explanation"],
  "the recap SEGMENT to skip, or a recap you want told to you"),
 ("the synopsis", "AMBIGUOUS", ["meta nav", "film level factual query"],
  "the screen, or the information — you flagged this discriminator as unresolved"),
 ("the description", "AMBIGUOUS", ["meta nav", "film level factual query"], "as above"),
 ("the details", "AMBIGUOUS", ["meta nav", "film level factual query"], "as above"),
 ("the blurb", "AMBIGUOUS", ["meta nav", "film level factual query"], "as above"),
 ("the summary", "AMBIGUOUS",
  ["meta nav", "film level factual query", "recap or explanation"],
  "three-way: a screen, a fact about the film, or catch-me-up"),
 ("what this is about", "AMBIGUOUS",
  ["content discovery", "recap or explanation", "story factual query"],
  "deciding whether to watch, catching up, or a fact about the story"),
 ("what it's about", "AMBIGUOUS",
  ["content discovery", "recap or explanation", "story factual query"], "as above"),
 ("the point of it", "AMBIGUOUS", ["viewpoint query", "story factual query"],
  "an opinion or a fact"),
 ("the ending", "AMBIGUOUS", ["story factual query", "timeline nav"],
  "what happens at the end, or navigate there"),
 ("what that meant", "AMBIGUOUS",
  ["recap or explanation", "story factual query", "immediate factual query"],
  "three-way and probably decided by scope, not by the phrase"),
 ("that last line", "AMBIGUOUS", ["immediate factual query", "timeline nav"],
  "what was said, or go back to it"),
 ("the kitchen speaker", "AMBIGUOUS", ["cross-device nav", "external mutation"],
  "a playback target or a room device"),
 ("the soundbar", "AMBIGUOUS", ["cross-device nav", "external mutation",
  "adjust volume"], "three-way; you corrected me once already on the device stack"),
 ("my phone", "AMBIGUOUS", ["cross-device nav", "external mutation"],
  "cast target, or not a TV thing at all"),
 ("the sequel", "AMBIGUOUS",
  ["film level factual query", "out-of-film factual query", "content discovery"],
  "a fact about this film, a fact about another, or something to watch next"),
 ("that one", "AMBIGUOUS", ["immediate factual query", "content discovery"],
  "a person on screen or a title in a list"),
 ("the one who died", "AMBIGUOUS",
  ["immediate factual query", "story factual query"],
  "on screen now vs established earlier — the time-index problem in miniature"),
 ("the door", "UNKNOWN", ["invitation to perception", "external mutation"],
  "mined from your labels under invitation to perception, which I cannot see"),
 ("the whole time", "UNKNOWN", ["invitation to perception"],
  "mined under invitation to perception; I do not understand it as a surface"),
 ("what you noticed", "AMBIGUOUS",
  ["invitation to perception", "embodiment/perception query", "viewpoint query"],
  "three companion-ness leaves that all plausibly own it"),
 ("continue watching", "AMBIGUOUS", ["meta nav", "scheduled player/meta nav",
  "content discovery"], "a row on the home screen, a resume, or a browse surface"),
 ("a bit", "JUNK?", ["timeline nav"], "mined under timeline nav; a degree, not a thing"),
 ("a little", "JUNK?", ["timeline nav"], "as above"),
 ("a sec", "JUNK?", ["timeline nav"], "as above — though 'give it a sec' may be real"),
 ("my bad", "JUNK?", ["timeline nav"], "mined under timeline nav; I think it is noise"),
 ("the thing", "JUNK?", [], "too underspecified to be a surface, but very common"),
]


def main():
    assigned_n = sum(len(v) for v in ASSIGNED.values())
    unknown_leaves = set(ASSIGNED) - LEAVES
    assert not unknown_leaves, unknown_leaves

    if "--json" in sys.argv:
        (ROOT / "local").mkdir(exist_ok=True)
        (ROOT / "local" / "surfaces-draft.json").write_text(json.dumps(
            {"meta": {"assigned": assigned_n, "open": len(OPEN),
                      "note": "ASSIGNED is my call and is not a measurement. OPEN "
                              "needs the coder."},
             "assigned": ASSIGNED,
             "open": [{"surface": s, "kind": k, "candidates": c, "why": w}
                      for s, k, c, w in OPEN]}, indent=1) + "\n")
        print("wrote local/surfaces-draft.json")
        return

    if "--open" not in sys.argv:
        print(f"# Surfaces assigned by me: {assigned_n} across "
              f"{sum(1 for v in ASSIGNED.values() if v)} leaves\n")
        for leaf in sorted(ASSIGNED, key=lambda l: (CATEGORY[l], l)):
            v = ASSIGNED[leaf]
            print(f"  {leaf}  ({len(v)})")
            if v:
                print(f"     {' · '.join(v)}")
        thin = [l for l, v in ASSIGNED.items() if len(v) < 3]
        print(f"\n  thin or empty ({len(thin)}) — these need surfaces I could not "
              f"invent:\n     {' · '.join(sorted(thin))}")
        print()

    print(f"# Open questions: {len(OPEN)}\n")
    for kind in ("AMBIGUOUS", "UNKNOWN", "JUNK?"):
        rows = [o for o in OPEN if o[1] == kind]
        print(f"## {kind}  ({len(rows)})\n")
        for s, _, cands, why in rows:
            print(f"  {s!r}")
            print(f"     {' | '.join(cands) if cands else '(no candidate)'}")
            print(f"     {why}\n")


if __name__ == "__main__":
    main()
