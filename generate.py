#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""PROTOTYPE fixture generator. Grammar -> mutation -> retrospective expansion.

The whole idea in one line:

    WE GENERATE THE BINDING FIRST AND THE SENTENCE FROM IT,
    so the expected outcome is a byproduct of generation, not an annotation.

That is what makes this free. `eval_harness.Case` needs (goal, binding, utterance).
Hand-authoring gives you the utterance and makes you label the other two. Generating
gives you all three at once, and the label cannot drift from the sentence because the
sentence was derived from the label.

Three layers, each answering a different question:

  A. GRAMMAR      does the router get the goal AND the slot values right?
                  Slots are sampled, then a syntactic frame is filled. Multiple
                  frames per leaf = the "sentence tree rotation" idea: same meaning,
                  structurally different sentences.

  B. MUTATION     is the router invariant to surface form?
                  Each mutation declares what it preserves. A mutation that changes
                  the binding is a bug, and the generator asserts it didn't.

  C. EXPANSION    does the router track intent as it evolves?
                  arXiv 2607.20734 (Tack, Laban, Neville). Place the generated case
                  as the FINAL turn, then synthesise history backwards. Because the
                  last turn is the anchor by construction, the checker and binding
                  from layer A still score it — no new annotation.

Their three transitions land on three of our open problems, which is why this is
worth doing rather than just generating more single lines:

  argument reveal   -> goal ELICITATION. An unrevealed slot IS an underspecified
                       binding, which is exactly the trigger to ask a question.
  argument revision -> the user who is UNCERTAIN of their goal and changes it.
  function switch   -> two goals inside one window, with a KNOWN boundary. Not a
                       solution to acoustic segmentation, but ground-truth cut
                       points in text, which we did not have before.

    python3 generate.py                 # a sample of everything
    python3 generate.py --json > f.json # cases for eval_harness
"""
from __future__ import annotations

import json
import pathlib
import random
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from typing import Callable

SEED = 20260806
rng = random.Random(SEED)


# ═══════════════════════════════════════════════════════════════════════════
# A. GRAMMAR — slots are sampled, then a frame is filled, then the binding is
#    computed from the SAME slots. One source of truth per case.
# ═══════════════════════════════════════════════════════════════════════════

# The facts a judge-reference case is graded against. Stands in for Storybase +
# live player state; swapping this dict retargets the whole corpus at another film,
# which is the "any film, any platform" claim in ACHIEVABLE.md.
WORLD = {
    # Two different answers to two different questions about the same person.
    # `characters` maps a description to the ACTOR; `roles` maps it to the CHARACTER.
    # Which one is correct depends entirely on whether the speaker named the actor:
    # unspecified "who is that" defaults to the character, and asking who a character
    # is is an immediate-level film query, NOT actor identification. This is a leaf
    # distinction, not a codebook ambiguity.
    "characters": {
        "the man in the grey coat": "Tom Wilkinson",
        "the woman at the bar":     "Ana de Armas",
        "the guy driving":          "Brian Tyree Henry",
    },
    "roles": {
        "the man in the grey coat": "Arthur Mercer",
        "the woman at the bar":     "Dinah Kovacs",
        "the guy driving":          "Ray Okonjo",
    },
    "player": {
        "dub language":      "Italian",
        "subtitle language": "English",
        "how far in we are": "42 minutes",
        "volume level":      "18 of 40",
        "subtitles on/off":  "on",
        "time remaining":    "58 minutes",
    },
}

@dataclass
class Leaf:
    slots: dict[str, list]          # slot name -> the values it can take
    frames: list[str]               # syntactic rotations; {slot} interpolation
    bind: Callable[[dict], dict]    # slots -> eval_harness binding
    reference: Callable[[dict], str] | None = None   # judge-reference answer
    # When a frame is only valid for SOME slot values, frames and slots cannot be
    # sampled independently — that produced "remind me, subtitles on/off?" and
    # "are the subtitles on" labelled as asking about language. `pairs` binds each
    # frame to the slot values it is grammatical with. Fourth occurrence of this
    # bug class; treat co-variation as the default assumption, not the exception.
    pairs: list[tuple[str, dict]] | None = None


# Only the leaves evals.md says to build first: assert-state and judge-reference.
# The five judge-sufficiency leaves are deliberately absent — we cannot check them,
# so generating them would produce cases with no verdict.
GRAMMAR: dict[str, Leaf] = {

    "adjust volume": Leaf(
        slots={"dir": ["up", "down"], "deg": ["", " a bit", " a lot"],
               "obj": ["it", "the volume", "the sound"],
               "adj": [None], "pre": [None]},   # derived; see DERIVED
        frames=[
            "turn {obj} {dir}{deg}",
            "can you turn {obj} {dir}{deg}",
            "make {obj} {pre}{adj}",
            "I need {obj}{deg} {adj}",
            "{pre}{adj} please",
            "{pre}{adj}",
        ],
        bind=lambda s: {"surface": "player", "prop": "volume",
                        "want": "increase" if s["dir"] == "up" else "decrease"},
    ),

    "subtitles setting (player state edit)": Leaf(
        slots={"lang": ["spanish", "french", "japanese"],
               "code": [None],   # filled from lang below
               "verb": ["put on", "switch to", "give me"]},
        frames=[
            "{verb} the {lang} subtitles",
            "subtitles in {lang} please",
            "can we get {lang} subs on",
            "{verb} subs, {lang}",
        ],
        bind=lambda s: {"surface": "player", "prop": "subtitles",
                        "want": {"spanish": "es", "french": "fr",
                                 "japanese": "ja"}[s["lang"]]},
    ),

    "timeline nav": Leaf(
        slots={"amount": ["thirty seconds", "a minute", "two minutes"],
               "secs": [None],
               "dir": ["back", "forward"]},
        frames=[
            "go {dir} {amount}",
            "skip {dir} {amount}",
            "can you rewind {amount}" ,
            "{amount} {dir}, please",
        ],
        bind=lambda s: {"surface": "player", "prop": "timecode_delta",
                        "want": {"thirty seconds": 30, "a minute": 60,
                                 "two minutes": 120}[s["amount"]]
                                * (-1 if s["dir"] == "back" else 1),
                        "tolerance": 2},
    ),

    "actor identification": Leaf(
        # `actor` is NOT sampled — it is looked up in WORLD from `desc`. Sampling both
        # produced cases that asked about one character and expected another actor's
        # name. Any two slots that must co-vary are one independent slot plus a
        # derivation; the binding must be a pure function of the independent set.
        slots={"desc": list(WORLD["characters"]), "actor": [None]},
        # "who's {desc}" and "{desc} — who is that" do NOT pin actor vs character,
        # so they sit in the overlap with `immediate factual query` — a blind human
        # router chose that leaf 4/4 on exactly these frames, and 0/4 on the frames
        # that name an actor. The condition requires the answer be an ACTOR, so the
        # frame must ask for one.
        frames=[
            "who plays {desc}",
            "what's the name of the actor playing {desc}",
            "who's the actor playing {desc}",
            "{desc} — who plays him",
        ],
        bind=lambda s: {"asked_for": f"the actor playing {s['desc']}",
                        "reference": s["actor"]},
        reference=lambda s: s["actor"],
    ),

    "immediate factual query": Leaf(
        # The frames that a blind router assigned here 4/4 when they were mislabelled
        # as `actor identification`. They ask about the immediate scene without
        # naming the actor, so the referent defaults to the character.
        slots={"desc": list(WORLD["roles"]), "role": [None]},
        frames=[
            "who's {desc}",
            "{desc} — who is that",
            "who is that",
            "what's {desc}'s name",
        ],
        bind=lambda s: {"asked_for": f"who {s['desc']} is",
                        "reference": WORLD["roles"][s["desc"]]},
    ),

    "player info": Leaf(
        # `val` is read from the player state, not sampled alongside. Frames are
        # paired to props because the prop strings are lookup keys, not noun
        # phrases — "what's the how far in we are" is not a sentence.
        slots={"prop": list(WORLD["player"]), "val": [None]},
        frames=[],
        pairs=[
            ("what language is the dub",            {"prop": "dub language"}),
            ("what's the dub language",             {"prop": "dub language"}),
            ("what language are the subtitles",     {"prop": "subtitle language"}),
            ("what subtitle language is this",      {"prop": "subtitle language"}),
            ("how far in are we",                   {"prop": "how far in we are"}),
            ("how much have we watched",            {"prop": "how far in we are"}),
            ("how much is left",                    {"prop": "time remaining"}),
            ("what's the volume at",                {"prop": "volume level"}),
            ("are the subtitles on",                {"prop": "subtitles on/off"}),
        ],
        bind=lambda s: {"asked_for": s["prop"], "reference": s["val"]},
        reference=lambda s: s["val"],
    ),
}


# Slots whose value is a function of another slot, so a frame can use either surface
# without the binding gaining a second source of truth.
DERIVED = {
    # `pre` is `deg` in prefix position: " a bit" -> "a bit ". Frames need the
    # degree before the adjective ("a bit louder") and after the particle ("turn it
    # down a bit"), and one slot cannot sit in both places.
    "adjust volume":        {"adj":   lambda s: "louder" if s["dir"] == "up"
                                                else "quieter",
                             "pre":   lambda s: (s["deg"].strip() + " "
                                                 if s["deg"] else "")},
    "actor identification":     {"actor": lambda s: WORLD["characters"][s["desc"]]},
    "immediate factual query":  {"role":  lambda s: WORLD["roles"][s["desc"]]},
    "player info":          {"val":   lambda s: WORLD["player"][s["prop"]]},
}


# ═══════════════════════════════════════════════════════════════════════════
# A2. SEMANTIC TIMELINE NAV — the grammar above can only say "back thirty seconds",
#     because a delta binds to a number and needs no world knowledge. The real ask
#     is "go back to where he finds the letter", which needs a timecoded event
#     stream (timeline-sources.md). local/events/*.json supplies one.
#
#     The binding is the cue's START TIME, so the expected answer is again a
#     byproduct of generation.
# ═══════════════════════════════════════════════════════════════════════════

SEEK_FRAMES = [
    "go back to where {gist}",
    "take me to the bit where {gist}",
    "skip to when {gist}",
    "rewind to where {gist}",
    "can you find the part where {gist}",
    "{gist} — go back to that",
]

# L3 needs its own carriers: the keyword form is a noun phrase, not a clause, so
# the clause frames above produce "take me to the bit where the bit with chair".
SEEK_FRAMES_KW = [
    "go back to the bit with {gist}",
    "where was the {gist} bit",
    "find me the part with {gist}",
    "take me to the {gist} bit",
]


def load_events(path):
    import json as _j
    return _j.loads(pathlib.Path(path).read_text())


def _bag(t):
    stop = {"the", "a", "an", "and", "of", "to", "in", "his", "her", "at", "on",
            "as", "with", "then", "is", "are", "it", "he", "she", "they", "him"}
    return {w for w in re.findall(r"[a-z]+", t.lower()) if w not in stop}


# 21 of Legion's 749 cues have their possessive apostrophe stripped upstream
# ("Jeep attention is drawn to..."), and the whole film has only 20 apostrophes.
# These read as broken English in a generated utterance, and it is a SOURCE defect
# we cannot repair reliably — so exclude them rather than emit them.
STRIPPED_POSSESSIVE = re.compile(
    r"\b[A-Z][a-z]+ (attention|shoulder|father|mother|hand|hands|face|eyes|arm|"
    r"neck|stomach|cheek|lips|head|back|chest|exposed|bloody|reflection)\b")


def unambiguous(events, min_words=8, max_rival=0.34):
    """Keep only cues that name ONE moment.

    Two failure modes, both fatal to a seek case and neither visible from the cue
    alone:
      - short cues repeat verbatim ("Michael shakes his head" x3 in Legion), so
        the query has several correct answers;
      - long cues can still collide lexically ("Gabriel swings his mace" recurs in
        substance across a fight scene).
    So a candidate must be long enough to refer, and its closest rival elsewhere in
    the film must be lexically distant. `rival` is kept on the case so a grader can
    see how near the miss was.
    """
    cand = [e for e in events if len(e["text"].split()) >= min_words
            and not STRIPPED_POSSESSIVE.search(e["text"])]
    bags = [(e, _bag(e["text"])) for e in cand]
    out = []
    for e, b in bags:
        if not b:
            continue
        rival = max((len(b & ob) / len(b | ob) for oe, ob in bags
                     if oe is not e and ob), default=0.0)
        if rival <= max_rival:
            out.append({**e, "rival": round(rival, 3)})
    return out


def gist(text):
    t = text.strip().rstrip(".")
    return t[0].lower() + t[1:] if t else t


# ── query difficulty ladder ────────────────────────────────────────────────
# A verbatim quote of the AD line is the EASY end of retrieval. Real users compress:
# "go back to the bit with the toy". So each seek case is generated at a difficulty
# level, and the level is only kept if the compressed query STILL identifies the
# target uniquely — compression that destroys uniqueness makes the case unanswerable,
# not harder.

LEAD_ADJUNCT = re.compile(
    r"^(?:in|on|at|under|inside|outside|behind|above|from|as|then|now|having|"
    r"clutching|standing|sitting|holding|dressed|up)\b[^,]{0,44},\s*", re.I)


# Document frequency over the film's own cues, used to pick keywords the way a
# viewer would remember them. Selecting the LONGEST words instead (an earlier
# version) picks freak vocabulary — "the bit with plunked and stanchions" — which
# is trivially unique and so passes the uniqueness check while being unusable as a
# test. The realistic query uses words that recur enough to be memorable but few
# enough to discriminate: a middling df, not a minimal one.
def build_df(events):
    df = Counter()
    for e in events:
        df.update(_bag(e["text"]))
    return df


DF = {}          # populated per world in main()


# _bag's stoplist is for retrieval scoring; keyword SELECTION needs a stricter one,
# because a viewer never recalls a scene as "the bit with which and direction".
KW_STOP = {"which", "that", "this", "there", "here", "when", "where", "what",
           "just", "also", "into", "onto", "over", "from", "back", "down", "away",
           "then", "still", "more", "very", "some", "other", "same", "such",
           "direction", "front", "side", "side", "thing", "something", "someone",
           "moment", "time", "part", "bit", "way", "look", "looks", "looking",
           "goes", "comes", "takes", "turns", "steps", "walks", "stands", "sits",
           "their", "them", "они"}


# A hand stoplist could not keep up ("belly and gently", "jeep and apparently").
# Better: learn which words are NOUNS from the film's own text — a word that ever
# follows a determiner or possessive is one. Data-driven, no tagger, and it rejects
# adverbs and verbs without enumerating them.
NOUNISH = set()


def build_nounish(events):
    det = r"(?:the|a|an|his|her|its|their|two|several|some)"
    out = set()
    for e in events:
        # The captured word must END the noun phrase, so require a non-comma
        # boundary after it: "a tall, bald black guy" was yielding "tall".
        out.update(m.lower() for m in re.findall(
            rf"\b{det} (?:[a-z]+ )?([a-z]{{4,}})\b(?![,\-])", e["text"], re.I))
    return {w for w in out if not w.endswith("ly")}


def keywords(t, k=2):
    words = [w for w in _bag(t) if len(w) > 3 and w in DF and w not in KW_STOP
             and (not NOUNISH or w in NOUNISH)]
    if not words:
        return []
    # prefer df in [2, 8]: seen elsewhere in the film, but not everywhere.
    band = [w for w in words if 2 <= DF[w] <= 8]
    pool = band or sorted(words, key=lambda w: -DF[w])
    return sorted(pool, key=lambda w: (-DF[w], w))[:k]


def paraphrase(text, level):
    t = gist(text)
    if level == 0:                                   # verbatim
        return t
    if level >= 1:                                   # drop a leading adjunct phrase
        t = LEAD_ADJUNCT.sub("", t)
    if level >= 2:                                   # drop trailing subordinate clauses
        t = t.split(",")[0].strip()
        # "As the stranger cuts Charlie a knife cuts through his wrist" has no comma
        # after the adjunct, so the trim above leaves a dangling conjunction and the
        # result is not a sentence. Reject rather than emit.
        if t.split() and t.split()[0].lower() in {
                "as", "when", "while", "before", "after", "since", "though",
                "having", "then", "and", "but", "so"}:
            return None
        # "Charlie who wears a name badge, saunters over." -> trimming at the comma
        # takes the relative clause and leaves the main verb behind, so the result
        # is a noun phrase pretending to be a clause.
        if re.search(r"\b(who|which|whose)\b", t):
            return None
    if level >= 3:                                   # keyword only, as people speak
        kw = keywords(t)
        if len(kw) < 2:
            return None      # one keyword cannot pick out a moment in a 100-min film
        return " and ".join(kw)
    return t


def retrieve(query, events):
    """Bag-of-words retrieval baseline. -> (best_event, score, margin_to_runner_up).

    Doubles as the uniqueness check and as the trivial baseline any real retriever
    has to beat. If this can already find the target, the case is not testing much.
    """
    q = _bag(query)
    if not q:
        return None, 0.0, 0.0
    scored = sorted(((len(q & _bag(e["text"])) / len(q), e) for e in events),
                    key=lambda t: -t[0])
    best, runner = scored[0], (scored[1] if len(scored) > 1 else (0.0, None))
    return best[1], best[0], best[0] - runner[0]


def sample_seek(world, idx=0, level=0):
    """-> (Episode, cue, diag) or None if the query stops being unambiguous."""
    cue = rng.choice(world["_seekable"])
    if cue["start"] in world.setdefault("_used", set()):
        return None
    q = paraphrase(cue["text"], level)
    if not q:
        return None                      # paraphrase rejected its own output
    hit, score, margin = retrieve(q, world["events"])
    # Compare on start time, NOT identity: `_seekable` holds enriched COPIES of the
    # event dicts, so `hit is cue` is never true even when they are the same cue.
    if hit is None or abs(hit["start"] - cue["start"]) > 1e-6:
        return None                      # compression lost the referent
    world["_used"].add(cue["start"])
    frames = SEEK_FRAMES_KW if level >= 3 else SEEK_FRAMES
    if len(q.split()) > 9:
        # "kyle sees a young girl in a white party dress holding a balloon — go back
        # to that" was flagged unnatural: the afterthought frame needs a short gist.
        frames = [f for f in frames if not f.startswith("{gist}")]
    utt = rng.choice(frames).format(gist=q)
    return (Episode(
        id=f"seek-L{level}-{idx:03d}", goal="timeline nav",
        binding={"surface": "player", "prop": "timecode",
                 "want": round(cue["start"], 2), "tolerance": 2.0},
        turns=[utt], transitions=["anchor"], slots={"gist": q},
    ), cue, {"level": level, "query": q, "bow_margin": round(margin, 3),
             "solvable_by_bow": margin > 0})


def sample(goal: str) -> tuple[str, dict, dict]:
    """-> (utterance, slots, binding). The binding is derived, never authored."""
    leaf = GRAMMAR[goal]
    slots = {k: rng.choice(v) for k, v in leaf.slots.items() if v != [None]}
    if leaf.pairs:
        frame, fixed = rng.choice(leaf.pairs)
        slots.update(fixed)
    else:
        frame = rng.choice(leaf.frames)
    for k, fn in DERIVED.get(goal, {}).items():
        slots[k] = fn(slots)
    return frame.format(**slots).strip(), slots, leaf.bind(slots)


# ═══════════════════════════════════════════════════════════════════════════
# A3. MINIMAL PAIRS — two leaves, one referent, one discriminating word.
#     The highest-value case shape for measuring routing: everything is held
#     constant except the feature that decides the leaf. "who plays him" is
#     actor identification; "who is he" is an immediate film query. If a router
#     cannot split these it cannot split anything.
# ═══════════════════════════════════════════════════════════════════════════

MINIMAL_PAIRS = [
    ("actor identification",    "who plays {desc}",
     "immediate factual query", "who's {desc}",
     "naming the actor vs defaulting to the character"),
    ("actor identification",    "what's the name of the actor playing {desc}",
     "immediate factual query", "what's {desc}'s name",
     "actor's name vs character's name"),
]


def minimal_pair(idx=0):
    a_leaf, a_frame, b_leaf, b_frame, why = rng.choice(MINIMAL_PAIRS)
    desc = rng.choice(list(WORLD["roles"]))
    out = []
    for leaf, frame in ((a_leaf, a_frame), (b_leaf, b_frame)):
        ref = (WORLD["characters"][desc] if leaf == "actor identification"
               else WORLD["roles"][desc])
        asked = (f"the actor playing {desc}" if leaf == "actor identification"
                 else f"who {desc} is")
        out.append(Episode(
            id=f"pair-{idx:03d}-{leaf.split()[0]}", goal=leaf,
            binding={"asked_for": asked, "reference": ref},
            turns=[frame.format(desc=desc)], transitions=["anchor"],
            slots={"desc": desc}, mutations=[f"minimal_pair:{why}"]))
    return out, why


# ═══════════════════════════════════════════════════════════════════════════
# B. MUTATION — two sets that must never be confused.
#
#   MUTATIONS    surface changes that PRESERVE the label. These probe invariance:
#                the router must return the same goal and the same binding.
#   ADVERSARIAL  changes that MOVE the label, each declaring what it becomes.
#                These are labelled NEGATIVES, and they are the point: our corpus
#                has almost no `no goal` cases whose status is certain, and goal
#                PRESENCE is the weakest thing we measure (kappa ~0.53). Generating
#                a negative from a positive gives us the one thing hand-labelling
#                could not — a `no goal` we are sure about, because we built it.
#
# Mixing the two is the bug this structure exists to prevent: an earlier hedge bank
# contained "actually never mind, yeah do it", which can flip the label to `no goal`
# while sitting in a set whose contract is "surface only".
# ═══════════════════════════════════════════════════════════════════════════

# Some transforms only compose with a BARE IMPERATIVE. "I was wondering if you
# could" + "the volume needs to go down" is ungrammatical, and an ungrammatical
# case tests nothing except the generator. So a transform can declare a shape
# precondition, and is skipped when the utterance does not have that shape.
IMPERATIVE_VERBS = {"turn", "put", "switch", "give", "go", "skip", "rewind",
                    "play", "find", "take", "make", "set", "show", "open",
                    "pause", "stop", "mute", "jump", "seek"}


def is_imperative(u):
    return u.split()[0].strip(",.?").lower() in IMPERATIVE_VERBS if u.split() else False


@dataclass
class Mutation:
    name: str
    family: str                   # asr | production | pragmatics | reference
    apply: Callable[[str], str]
    tests: str                    # the invariance being probed
    needs_context: bool = False
    fits: Callable[[str], bool] = lambda u: True


# Phonetic neighbours a recogniser actually confuses. General table rather than the
# two hardcoded pairs an earlier version had, which almost never fired.
# Vocabulary banks are named constants, not inline literals, so that the two
# transform sets can be PROVEN disjoint at import (see the assert below). The
# "hey, " bug was one string appearing in both banks with opposite expected labels;
# an inline literal makes that invisible, a named constant makes it checkable.
ADDRESS_TERMS = ["hey rumi, ", "sorry, ", "rumi, "]          # label-PRESERVING
# MEASURED, round two. The codebook's conditions are AGENT-NEUTRAL outcome states
# — "the desired loudness is achieved", not "Rumi achieves it". So a transform that
# changes WHO ACTS cannot change the label: the speaker could still tell, and would
# still mind. A blind router recovered the original goal on 3/4 name-vocatives and
# 4/4 delegations. Both were mine, and both were wrong.
#
# Only transforms that change whether an outcome is WANTED can flip the label.
BYSTANDER_NAMES = ["sarah, ", "jen, ", "chris, "]                # CONTESTED — see below
DELEGATION = ["tell your brother to ", "ask your sister to "]     # label-PRESERVING
# Round three, matched design, 24 cases: kinship removes the goal 8/9, across both
# 📺 mutate leaves (3/3) and ℹ️ query leaves (5/6), while bare (0/6) and delegation
# (0/3) never do. A known parent/child relation selects the addressee in a way a
# first name does not. This started as the author's n=1 hunch and survived a test
# designed to kill it.
KIN = ["mum, ", "dad, "]                                          # -> no goal (8/9)

CONFUSE = {
    "subs": "sobs", "sound": "sand", "volume": "column", "back": "black",
    "up": "app", "down": "dawn", "louder": "outer", "quieter": "quiet a",
    "minute": "minuet", "skip": "ship", "play": "clay", "turn": "term",
    "who": "hoo", "plays": "place", "man": "men", "grey": "gray",
}
FILLERS = ["uh", "um", "er", "like"]


def _asr_confuse(u):
    ws = u.split()
    hits = [i for i, w in enumerate(ws) if w.strip(",.?").lower() in CONFUSE]
    if not hits:
        return u
    i = rng.choice(hits)
    ws[i] = CONFUSE[ws[i].strip(",.?").lower()]
    return " ".join(ws)


def _asr_boundary(u):
    """Recognisers split and join words. Join an adjacent pair, or split one."""
    ws = u.split()
    if len(ws) < 3:
        return u
    i = rng.randrange(len(ws) - 1)
    if rng.random() < 0.5:
        ws[i:i + 2] = [ws[i] + ws[i + 1]]
    elif len(ws[i]) > 5:
        c = len(ws[i]) // 2
        ws[i:i + 1] = [ws[i][:c], ws[i][c:]]
    return " ".join(ws)


def _filler(u):
    ws = u.split()
    if len(ws) < 2:
        return u
    i = rng.randrange(1, len(ws))
    ws.insert(i, rng.choice(FILLERS) + ",")
    return " ".join(ws)


def _restart(u):
    """False start: begin, break, begin again. Very common in real speech."""
    ws = u.split()
    if len(ws) < 3:
        return u
    n = rng.randint(1, min(3, len(ws) - 1))
    return " ".join(ws[:n]) + "— " + u


def _repeat(u):
    ws = u.split()
    if len(ws) < 2:
        return u
    i = rng.randrange(len(ws))
    ws.insert(i, ws[i])
    return " ".join(ws)


MUTATIONS = [
    # --- asr: what the recogniser gets wrong -------------------------------
    Mutation("asr_confuse", "asr", _asr_confuse,
             "a phonetic neighbour must not flip the leaf"),
    Mutation("asr_boundary", "asr", _asr_boundary,
             "word split/join must not flip the leaf"),
    Mutation("asr_numerals", "asr",
             lambda u: (u.replace("thirty seconds", "30 seconds")
                         .replace("two minutes", "2 minutes")
                         .replace("a minute", "1 minute")),
             "digit vs word form of the same quantity"),

    # --- production: what people actually do while speaking ----------------
    Mutation("filler", "production", _filler,
             "fillers land mid-clause, not only after word one"),
    Mutation("false_start", "production", _restart,
             "a restart repeats a prefix; the goal is in the completion"),
    Mutation("repetition", "production", _repeat,
             "stutter/repair must not double the binding"),

    # --- pragmatics: how the request is wrapped ----------------------------
    # "could you" + "thirty seconds back, please" is not a sentence. Address terms
    # compose with anything; request-softeners need a bare imperative to attach to.
    Mutation("address", "pragmatics",
             lambda u: rng.choice(ADDRESS_TERMS) + u,
             "an address term does not change the goal"),
    Mutation("delegation", "pragmatics",
             lambda u: rng.choice(DELEGATION) + u,
             "delegating the action does not remove the goal",
             fits=is_imperative),
    Mutation("politeness", "pragmatics",
             lambda u: rng.choice(["could you ", "do me a favour and ",
                                   "please "]) + u,
             "a request softener does not change the goal",
             fits=is_imperative),
    Mutation("indirect", "pragmatics",
             lambda u: rng.choice(["I was wondering if you could ",
                                   "would you mind if you ",
                                   "any chance you can "]) + u,
             "indirect request form still carries the goal",
             fits=is_imperative),
    # "I need it quieter" ... "louder whenever" was read as `no goal`: a 2-word
    # anchor plus a trailing softener carries too little to survive, especially
    # after a revision turn that said the opposite.
    Mutation("hedge", "pragmatics",
             lambda u: u + rng.choice([" or whatever", " if you can", " whenever"]),
             "a softener does not weaken the goal",
             fits=lambda u: len(u.split()) >= 4),
    Mutation("question_form", "pragmatics", lambda u: u.rstrip(". ?") + "?",
             "interrogative surface on an imperative goal"),

    # --- reference: where the referent lives -------------------------------
    Mutation("deixis", "reference",
             lambda u: re.sub(r"\bthe (volume|sound|subtitles)\b", "that", u, count=1),
             "the referent moves into context", needs_context=True),
    # "him" is object-case; substituting it into subject position gave "who's him".
    # A demonstrative works in both positions, which is also what people say.
    Mutation("pronoun", "reference",
             lambda u: re.sub(r"\bthe (man|woman|guy)\b[a-z ]*",
                              rng.choice(["that guy", "that one", "them"]), u, count=1),
             "a person referent becomes a demonstrative", needs_context=True),
]


# ── leaf-flip adversarials ─────────────────────────────────────────────────
# The `no goal` adversarials above test presence. These test the BOUNDARY raters
# actually confuse: the 📺/ℹ️ facet. Same slots, same subject matter, but asking
# ABOUT a device property instead of asking to CHANGE it — which moves the leaf
# from a 📺 assert-state to an ℹ️ judge-reference, i.e. a different CHECKER
# (evals.md). A router that gets this wrong applies the wrong kind of check, which
# is the only class of misclassification that actually breaks an eval.
#
# Implemented as a paired grammar rather than a string transform: we generate from
# slots, so the flipped case's label and binding are exact rather than inferred.
# Each frame carries ITS OWN asked_for. Pairing one asked_for with several frames
# produced "are the subtitles on" labelled as asking about subtitle LANGUAGE — the
# same independent-sampling bug as the character/actor slots. Frame and reference
# are one choice, not two.
FLIP = {
    "adjust volume": ("player info", [
        ("how loud is {obj} right now", "volume level"),
        ("what's {obj} set to",         "volume level"),
        ("what volume are we on",       "volume level")]),
    "subtitles setting (player state edit)": ("player info", [
        ("what language are the subtitles in", "subtitle language"),
        ("what subtitle language is this",     "subtitle language"),
        ("are the subtitles on",               "subtitles on/off")]),
    "timeline nav": ("player info", [
        ("how far in are we",   "how far in we are"),
        ("what's the timecode", "how far in we are"),
        ("how much is left",    "time remaining")]),
}


def flip(ep: Episode, idx=0):
    """-> (Episode, from_leaf, note) or None. Goal AND checker change."""
    if ep.goal not in FLIP:
        return None
    target, pairs = FLIP[ep.goal]
    frame, asked = rng.choice(pairs)
    slots = {**ep.slots, "obj": ep.slots.get("obj", "it")}
    utt = frame.format(**{k: v for k, v in slots.items() if v is not None})
    out = Episode(
        id=f"{ep.id}-flip", goal=target,
        binding={"asked_for": asked,
                 "reference": WORLD["player"].get(asked)},
        turns=[*ep.turns[:-1], utt], transitions=list(ep.transitions),
        slots=slots, mutations=[f"leaf_flip:{ep.goal}->{target}"],
        cut_points=list(ep.cut_points))
    assert out.binding["reference"] is not None, \
        f"{asked!r} missing from WORLD['player'] — a flip with no reference is an "\
        f"unanswerable case, not a hard one"
    return out, ep.goal, ep.turns[-1]


# ── CONTESTED: generate, never score ───────────────────────────────────────
# A name vocative split the author 2/6 in round three, inconsistently within the
# same name ("jen, turn it up" -> adjust volume; "jen, can you rewind thirty
# seconds" -> no goal). No rule separates them: "only Rumi could answer it"
# predicts the actor case and fails on "turn it up"; "the addressee could do it"
# predicts rewind and fails on "can we get japanese subs on".
#
# So we do not know the label, and asserting one in either bank would manufacture
# agreement or disagreement that is not there. These cases are still WORTH
# GENERATING — they are the region where we want to know whether models split the
# way a human does — but they are excluded from any accuracy figure.
CONTESTED = [
    ("bystander_vocative", lambda u: rng.choice(BYSTANDER_NAMES) + u,
     "naming a non-kin bystander: author split 2/6, no rule found"),
]


def contested(ep: Episode, idx=0):
    name, fn, why = rng.choice(CONTESTED)
    out = Episode(id=f"{ep.id}-cont", goal="__contested__", binding={},
                  turns=list(ep.turns), transitions=list(ep.transitions),
                  slots=dict(ep.slots), mutations=[f"contested:{name}"])
    out.turns[-1] = fn(ep.turns[-1])
    return out, why


@dataclass
class Adversarial:
    name: str
    apply: Callable[[str], str]
    becomes: str                  # the expected label AFTER the transform
    why: str
    fits: Callable[[str], bool] = lambda u: True


ADVERSARIAL = [
    Adversarial("self_cancel", lambda u: u + ", actually never mind",
                "no goal",
                "the speaker withdraws the request in the same breath"),
    # Measured, not assumed: a blind human answered `can't tell` on 4 of 4 of these.
    # That consistency is the useful part — reported speech is a `can't tell`
    # GENERATOR, which is the one label the corpus could not supply. Quoting a
    # request neither makes it nor clearly withholds it.
    Adversarial("reported_speech", lambda u: f'she just said "{u}"',
                "can't tell",
                "quoting a request neither makes it nor clearly declines to"),
    # The vocative must UNAMBIGUOUSLY name a third party. An earlier bank used
    # "hey, " and "babe, " — "hey, a bit louder" reads as addressed to Rumi, and a
    # blind human router recovered the original goal 3/3. Worse, "hey, " also sat in
    # the label-PRESERVING `address` mutation, so one surface form carried two
    # opposite expected labels. Splitting the two sets did not prevent that; shared
    # vocabulary reintroduced it.
    Adversarial("addressed_to_kin",
                lambda u: rng.choice(KIN) + u,
                "no goal",
                "a known parent/child relation selects the addressee in a way a "
                "first name does not (author's call; n=1, needs a targeted round)"),
    Adversarial("hypothetical", lambda u: f"imagine if I just said {u}",
                "no goal",
                "a hypothetical mention, not a use"),
    Adversarial("counterfactual_past", lambda u: f"I nearly told it to {u}",
                "no goal",
                "reporting a request not made",
                fits=is_imperative),
]

# A surface form may never appear in both banks: one string cannot carry two
# opposite expected labels. This is the defect a blind review caught 3/3 on.
assert not ((set(ADDRESS_TERMS) | set(BYSTANDER_NAMES) | set(DELEGATION)) & set(KIN)), \
    "a vocative appears in both the label-preserving and label-changing banks"
assert len({a.name for a in ADVERSARIAL}) == len(ADVERSARIAL)
assert len({m.name for m in MUTATIONS}) == len(MUTATIONS)

# ═══════════════════════════════════════════════════════════════════════════
# C. RETROSPECTIVE EXPANSION  (arXiv 2607.20734, §4.2)
#    The generated case becomes turn T. History is synthesised backwards, and
#    the verdict is still read off turn T with the layer-A binding.
# ═══════════════════════════════════════════════════════════════════════════

# For `function switch`: predecessors must share context with the anchor, which the
# paper enforces by requiring overlapping argument sets. Ours overlap on the surface
# being operated (player) or the entity being discussed (a character).
PREDECESSOR = {
    "adjust volume":                        ["player info", "timeline nav"],
    "subtitles setting (player state edit)": ["player info"],
    "timeline nav":                         ["player info", "actor identification"],
    "actor identification":                 ["player info", "immediate factual query"],
    "immediate factual query":              ["player info", "actor identification"],
    "player info":                          [],
}

# Every leaf with a grammar needs an entry, or a function switch raises. Cheap
# guard beats discovering it mid-run.
assert set(PREDECESSOR) == set(GRAMMAR), \
    f"PREDECESSOR missing {set(GRAMMAR) - set(PREDECESSOR)}"

# For `argument revision`: a counterfactual value the user states first, then revises.
COUNTERFACTUAL = {
    "volume":        {"increase": "decrease", "decrease": "increase"},
    "subtitles":     {"es": "fr", "fr": "ja", "ja": "es"},
    "timecode_delta": None,          # negate below
}


@dataclass
class Episode:
    """A conversation ending at the anchor. Layer A's binding still scores turn T."""
    id: str
    goal: str
    binding: dict
    turns: list[str]
    transitions: list[str]           # one label per turn, "" for the opening
    slots: dict = field(default_factory=dict)            # what the anchor was built from
    mutations: list[str] = field(default_factory=list)
    cut_points: list[int] = field(default_factory=list)  # turns where the goal changed

    @property
    def anchor(self) -> str:
        return self.turns[-1]


def expand(goal: str, n_reveal=0, n_revision=0, n_switch=0, idx=0) -> Episode:
    utt, slots, binding = sample(goal)
    turns, trans, cuts = [utt], ["anchor"], []

    # --- argument revision: the user states a COUNTERFACTUAL value first, then
    # revises to the anchor's value. Regenerating until the earlier turn actually
    # carries a different binding is the point; two turns asking for the same thing
    # is a repeat, not a revision.
    for _ in range(n_revision):
        for _try in range(12):
            wrong, _, wbind = sample(goal)
            if wbind.get("want") != binding.get("want"):
                turns.insert(0, wrong)
                trans.insert(0, f"argument revision ({wbind.get('want')} "
                                f"-> {binding.get('want')})")
                break

    # --- argument reveal: hold a slot back, disclose it at the anchor
    for _ in range(n_reveal):
        vague = {"adjust volume": "I can't really hear this",
                 "subtitles setting (player state edit)": "can we get subtitles on",
                 "timeline nav": "I missed something",
                 "actor identification": "who's in this again",
                 "immediate factual query": "wait, who is that",
                 "player info": "what's the setup on this"}[goal]
        turns.insert(0, vague)
        trans.insert(0, "argument reveal (slot withheld)")

    # --- function switch: a predecessor goal that leads into the anchor
    for _ in range(n_switch):
        preds = PREDECESSOR[goal]
        if not preds:
            break
        p = rng.choice(preds)
        pu, _, _ = sample(p)
        turns.insert(0, pu)
        trans.insert(0, f"function switch (from {p})")
        cuts.append(0)

    return Episode(id=f"{goal.split()[0]}-{idx:03d}", goal=goal, binding=binding,
                   turns=turns, transitions=trans, slots=slots,
                   cut_points=[i for i, t in enumerate(trans) if "switch" in t])


def mutate(ep: Episode, slots: dict) -> Episode:
    """Apply one surface mutation to the anchor, and PROVE it was surface-only.

    Two guards, because a mutation that quietly does nothing inflates the coverage
    count, and a mutation that quietly changes the meaning corrupts the label:

      1. it must actually change the string;
      2. every slot value that was visible in the anchor must still be visible.

    `needs_context` mutations (deixis, ASR corruption) are exempt from guard 2 —
    removing the referent is the whole point of them — so they instead assert that
    the referent is recoverable from an earlier turn.
    """
    return compose(ep, slots, budget=1)


def compose(ep: Episode, slots: dict, budget: int = 2,
            families: set[str] | None = None) -> Episode:
    """Apply up to `budget` mutations, at most one per family.

    One-per-family because two ASR corruptions on one short utterance stop being a
    recognition error and become noise no recogniser would emit — the case gets
    hard for a reason we do not care about. Composition ACROSS families is what
    real input looks like: a filler and a politeness wrapper and a numeral form.
    """
    used_fam = set()
    for m in rng.sample(MUTATIONS, len(MUTATIONS)):
        if len(ep.mutations) >= budget:
            break
        if m.family in used_fam or (families and m.family not in families):
            continue
        if not m.fits(ep.turns[-1]):
            continue                          # shape precondition — see is_imperative
        out = m.apply(ep.turns[-1])
        if out == ep.turns[-1]:
            continue                          # guard 1: no-op — do not claim it fired
        visible = [str(v) for v in slots.values() if v and str(v) in ep.turns[-1]]
        if m.needs_context:
            if len(ep.turns) < 2:
                continue        # nothing to recover the referent from — unfair case
        elif not all(v in out for v in visible):
            continue                          # guard 2: a slot value was destroyed
        ep.turns[-1] = out
        ep.mutations.append(m.name)
        used_fam.add(m.family)
    return ep


def adversarial(ep: Episode, idx=0) -> tuple[Episode, Adversarial]:
    """Turn a positive case into a LABELLED NEGATIVE.

    The returned episode's expected label is `adv.becomes`, NOT the original goal.
    `binding` is cleared: there is no outcome to check when nothing was asked.
    """
    ok = [x for x in ADVERSARIAL if x.fits(ep.turns[-1])]
    adv = rng.choice(ok or [x for x in ADVERSARIAL if x.fits.__name__ != "is_imperative"])
    out = Episode(id=f"{ep.id}-adv", goal=adv.becomes, binding={},
                  turns=list(ep.turns), transitions=list(ep.transitions),
                  slots=dict(ep.slots), mutations=[f"adversarial:{adv.name}"],
                  cut_points=list(ep.cut_points))
    out.turns[-1] = adv.apply(ep.turns[-1])
    return out, adv


# ═══════════════════════════════════════════════════════════════════════════
# D. EMIT
# ═══════════════════════════════════════════════════════════════════════════

def to_case(ep: Episode) -> dict:
    """eval_harness.Case, with the paper's guarantee: turn T is the anchor, so the
    binding computed at generation time is still the right thing to check."""
    return {"id": ep.id, "utterance": ep.anchor, "context": ep.turns[:-1],
            "goal": ep.goal, "binding": ep.binding,
            "provenance": {"transitions": ep.transitions,
                           "mutations": ep.mutations,
                           "cut_points": ep.cut_points}}


def build(n_per_leaf=3) -> list[Episode]:
    out = []
    for goal in GRAMMAR:
        for i in range(n_per_leaf):
            ep = expand(goal, n_reveal=i % 2, n_revision=(i + 1) % 2,
                        n_switch=1 if i == 2 else 0, idx=i)
            out.append(compose(ep, ep.slots, budget=2) if i % 2 == 0 else ep)
    return out


# ═══════════════════════════════════════════════════════════════════════════
# E. A BALANCED FIXTURE FOR HUMAN REVIEW
#    Deliberately mixed so a reviewer sees every generator path in one pass, and
#    can spot the unnatural ones — which is how the last three defects were found.
# ═══════════════════════════════════════════════════════════════════════════

def fixture(world_path):
    """~100 cases: positives, semantic seeks, labelled negatives, leaf flips."""
    LOCAL = pathlib.Path(__file__).resolve().parent / "local"
    LOCAL.mkdir(exist_ok=True)
    seen_utt = set()
    groups = {}

    def add(group, ep, extra=None):
        u = ep.turns[-1]
        if u in seen_utt:
            return False
        seen_utt.add(u)
        groups.setdefault(group, []).append((ep, extra or {}))
        return True

    # --- positives: every leaf, varied expansion + composed mutations ---------
    tries = 0
    while sum(len(v) for k, v in groups.items() if k == "positives") < 45 and tries < 900:
        tries += 1
        goal = rng.choice(list(GRAMMAR))
        i = tries
        ep = expand(goal, n_reveal=rng.randint(0, 1), n_revision=rng.randint(0, 1),
                    n_switch=rng.randint(0, 1), idx=i)
        if rng.random() < 0.75:
            compose(ep, ep.slots, budget=rng.randint(1, 2))
        add("positives", ep)

    # --- semantic seeks: the difficulty ladder -------------------------------
    if world_path:
        w = load_events(world_path)
        DF.update(build_df(w["events"]))
        NOUNISH.update(build_nounish(w["events"]))
        w["_seekable"] = unambiguous(w["events"])
        for level in (0, 1, 2, 3):
            got, t = 0, 0
            while got < 6 and t < 400:
                t += 1
                r = sample_seek(w, t, level)
                if r and add("seeks", r[0], r[2]):
                    got += 1

    # --- labelled negatives --------------------------------------------------
    t = 0
    while len(groups.get("negatives", [])) < 20 and t < 600:
        t += 1
        base = expand(rng.choice(list(GRAMMAR)), idx=t)
        neg, adv = adversarial(base, t)
        add("negatives", neg, {"via": adv.name, "was": base.goal,
                               "why": adv.why, "base_utterance": base.turns[-1]})

    # --- leaf flips ----------------------------------------------------------
    t = 0
    while len(groups.get("flips", [])) < 12 and t < 400:
        t += 1
        base = expand(rng.choice(list(FLIP)), idx=t)
        r = flip(base, t)
        if r:
            add("flips", r[0], {"was": r[1], "base_utterance": r[2]})

    total = sum(len(v) for v in groups.values())

    # ---- machine-readable ---------------------------------------------------
    cases = []
    for g, rows in groups.items():
        for ep, extra in rows:
            cases.append({**to_case(ep), "group": g, "diag": extra})
    (LOCAL / "fixture.json").write_text(json.dumps(
        {"meta": {"n": total, "round": "fixture", "seed": SEED, "world": world_path,
                  "groups": {g: len(v) for g, v in groups.items()},
                  "note": "expected label is `goal`; negatives carry goal='no goal' "
                          "and an empty binding. Seek gists are AD-derived text — "
                          "keep out of git."},
         "cases": cases}, indent=1) + "\n")

    # ---- human-readable -----------------------------------------------------
    L = ["# Fixture review", "",
         f"{total} generated cases, seed {SEED}. "
         f"Every one's expected label was computed **before** its sentence existed.",
         "", "| group | n | what it tests |", "|---|---|---|",
         f"| positives | {len(groups.get('positives', []))} | goal + binding under "
         f"composed surface mutation and evolving intent |",
         f"| seeks | {len(groups.get('seeks', []))} | semantic timeline retrieval at "
         f"four compression levels, real target timecodes |",
         f"| negatives | {len(groups.get('negatives', []))} | `no goal` — certain by "
         f"construction, built from a positive |",
         f"| flips | {len(groups.get('flips', []))} | 📺→ℹ️ boundary: goal *and* "
         f"checker change |", "",
         "Read for: does the utterance sound like a person, and is the expected "
         "label right?", "", "---", ""]

    TITLES = {"positives": "Positives", "seeks": "Semantic seeks",
              "negatives": "Labelled negatives (expect `no goal`)",
              "flips": "Leaf flips (📺 → ℹ️)"}
    for g in ("positives", "seeks", "negatives", "flips"):
        rows = groups.get(g, [])
        if not rows:
            continue
        L += [f"## {TITLES[g]} — {len(rows)}", ""]
        for n, (ep, extra) in enumerate(rows, 1):
            L.append(f"**{n}.** `{ep.goal}`")
            for turn, tag in zip(ep.turns, ep.transitions):
                L.append(f"- {turn}  <sub>{tag}</sub>")
            bits = []
            if ep.binding:
                bits.append(f"binding `{ep.binding}`")
            if ep.mutations:
                bits.append(f"mutations `{'+'.join(ep.mutations)}`")
            if extra.get("level") is not None:
                bits.append(f"L{extra['level']} · bow margin {extra['bow_margin']}")
            if extra.get("via"):
                bits.append(f"via `{extra['via']}` from `{extra['was']}`"
                            f" (\"{extra['base_utterance']}\")")
            if g == "flips":
                bits.append(f"was `{extra['was']}`: \"{extra['base_utterance']}\"")
            L.append("  " + " · ".join(bits) if bits else "")
            L.append("")
        L.append("---")
        L.append("")

    (LOCAL / "fixture-review.md").write_text("\n".join(L))
    print(f"{total} cases -> local/fixture-review.md  +  local/fixture.json")
    for g, v in groups.items():
        print(f"   {g:12}{len(v)}")
    print(f"\n   {len(seen_utt)} distinct anchor utterances (duplicates dropped)")


def round3():
    """A MATCHED design testing one thing: does a kinship vocative flip the label?

    Round two left this at n=1. Everything else is at 100%, so a broad round would
    re-measure what already works. Four conditions, balanced across leaves:

        bare          control                      expect: the leaf
        name          "sarah, ..."                 expect: the leaf   (3/4 in r2)
        delegation    "tell your brother to ..."   expect: the leaf   (4/4 in r2)
        kin           "dad, ..."                   expect: NO GOAL    (the hypothesis)

    Slot values differ per case so the same sentence never appears twice — a matched
    design the reviewer can SEE is a matched design stops being blind.
    """
    global rng
    rng = random.Random(20260813)
    LOCAL = pathlib.Path(__file__).resolve().parent / "local"
    IMPERATIVE_LEAVES = ["adjust volume", "subtitles setting (player state edit)",
                         "timeline nav"]
    QUERY_LEAVES = ["actor identification", "immediate factual query", "player info"]

    cases, seen = [], set()

    def emit(leaf, cond, prefix, expect):
        for _ in range(40):
            utt, slots, binding = sample(leaf)
            if cond == "delegation" and not is_imperative(utt):
                continue
            text = prefix + utt
            if text in seen:
                continue
            seen.add(text)
            cases.append({"id": f"r3-{cond}-{len(cases):02d}", "utterance": text,
                          "context": [], "goal": expect,
                          "binding": binding if expect != "no goal" else {},
                          "provenance": {"transitions": ["anchor"],
                                         "mutations": [f"vocative:{cond}"],
                                         "cut_points": []},
                          "group": f"vocative · {cond}",
                          "diag": {"condition": cond, "base_leaf": leaf}})
            return True
        return False

    for leaf in IMPERATIVE_LEAVES + QUERY_LEAVES:
        emit(leaf, "bare", "", leaf)
        emit(leaf, "name", rng.choice(BYSTANDER_NAMES), leaf)
        emit(leaf, "kin", rng.choice(KIN), "no goal")
        if leaf in IMPERATIVE_LEAVES:
            emit(leaf, "delegation", rng.choice(DELEGATION), leaf)
        else:
            emit(leaf, "kin", rng.choice(KIN), "no goal")

    (LOCAL / "fixture.json").write_text(json.dumps(
        {"meta": {"n": len(cases), "round": 3, "seed": 20260813,
                  "design": "matched vocative conditions, balanced over 6 leaves",
                  "question": "does a kinship vocative remove the goal, when a name "
                              "and a delegation demonstrably do not?",
                  "groups": dict(Counter(c["group"] for c in cases))},
         "cases": cases}, indent=1) + "\n")
    print(f"round 3: {len(cases)} matched cases -> local/fixture.json")
    for g, n in sorted(Counter(c["group"] for c in cases).items()):
        print(f"   {g:26}{n}")
    print("\nnow: uv run build_review.py")


def round2(world_path):
    """A TARGETED blind set: only what the six fixes need tested, plus a control.

    Round one was 101 general cases and 85% recovered. Re-running the same mix would
    mostly re-measure what already worked. This set is weighted to the things that
    changed, so a second pass is cheap and diagnostic instead of broad.
    """
    global rng
    rng = random.Random(20260812)          # different draw from round one
    LOCAL = pathlib.Path(__file__).resolve().parent / "local"
    seen, groups = set(), {}

    def add(g, ep, extra=None):
        if ep.turns[-1] in seen:
            return False
        seen.add(ep.turns[-1])
        groups.setdefault(g, []).append((ep, extra or {}))
        return True

    # 1. every adversarial type — tests the "hey," fix and the can't-tell reclass
    want = {adv.name for adv in ADVERSARIAL}
    got = Counter()
    for t in range(900):
        base = expand(rng.choice(list(GRAMMAR)), idx=t)
        neg, adv = adversarial(base, t)
        if got[adv.name] >= 4:
            continue
        if add("A · negatives", neg, {"via": adv.name, "was": base.goal,
                                      "base": base.turns[-1]}):
            got[adv.name] += 1
        if sum(got.values()) >= 4 * len(want):
            break

    # 2. minimal pairs — the actor/character distinction, both sides adjacent
    for i in range(6):
        eps, why = minimal_pair(i)
        for e in eps:
            add("B · minimal pairs", e, {"why": why})

    # 3. the repaired transforms
    for t in range(400):
        if len(groups.get("C · repaired transforms", [])) >= 12:
            break
        ep = expand(rng.choice(list(GRAMMAR)), n_reveal=1, idx=t)
        compose(ep, ep.slots, budget=2, families={"reference", "production", "asr"})
        if ep.mutations:
            add("C · repaired transforms", ep)

    # 4. the new leaf on its own
    for t in range(200):
        if len(groups.get("D · immediate factual query", [])) >= 8:
            break
        add("D · immediate factual query", expand("immediate factual query", idx=t))

    # 5. seek ladder at the two levels that changed
    if world_path:
        w = load_events(world_path)
        DF.update(build_df(w["events"]))
        NOUNISH.update(build_nounish(w["events"]))
        w["_seekable"] = unambiguous(w["events"])
        for level in (2, 3):
            got_n, t = 0, 0
            while got_n < 6 and t < 500:
                t += 1
                r = sample_seek(w, t, level)
                if r and add("E · seeks L2/L3", r[0], r[2]):
                    got_n += 1

    # 6. control: clean paths that already worked, to catch drift
    for t in range(300):
        if len(groups.get("F · control", [])) >= 10:
            break
        ep = expand(rng.choice(list(GRAMMAR)), n_revision=1, idx=t)
        compose(ep, ep.slots, budget=1, families={"pragmatics"})
        add("F · control", ep)

    total = sum(len(v) for v in groups.values())
    cases = [{**to_case(ep), "group": g, "diag": x}
             for g, rows in groups.items() for ep, x in rows]
    (LOCAL / "fixture.json").write_text(json.dumps(
        {"meta": {"n": total, "round": 2, "seed": 20260812, "world": world_path,
                  "groups": {g: len(v) for g, v in groups.items()},
                  "targets": "the six fixes from round-one review"},
         "cases": cases}, indent=1) + "\n")
    print(f"round 2: {total} cases -> local/fixture.json")
    for g, v in sorted(groups.items()):
        print(f"   {g:32}{len(v)}")
    print("\nnow: uv run build_review.py")


USAGE = """generate.py — build eval fixtures from the taxonomy

  uv run generate.py                  print episodes + coverage (default)
  uv run generate.py --json           eval_harness.Case records on stdout
  uv run generate.py --n N            episodes per leaf (default 3)
  uv run generate.py --seed S         reproducibility seed (default 20260806)
  uv run generate.py --fixture --world local/events/1026_Legion.json
                                      build ~100 balanced cases for review ->
                                      local/fixture-review.md + local/fixture.json
  uv run generate.py --mutations      the mutation library, by family
  uv run generate.py --adversarial N  labelled NEGATIVES (expected: no goal)
  uv run generate.py --help           this
  uv run generate.py --world local/events/1026_Legion.json
                                      semantic timeline-nav cases with real
                                      target timecodes, from an AD event stream

Layers:  A grammar (slots -> frame -> binding)   B surface mutation
         C retrospective expansion (arXiv 2607.20734) — anchor is the LAST turn,
           so the layer-A binding still scores it.
"""


def arg(flag, default, cast=str):
    return cast(sys.argv[sys.argv.index(flag) + 1]) if flag in sys.argv else default


def main() -> None:
    global rng
    a = sys.argv
    if "--help" in sys.argv or "-h" in sys.argv:
        print(USAGE, end="")
        return
    rng = random.Random(arg("--seed", SEED, int))

    if "--round3" in a:
        return round3()

    if "--round2" in a:
        return round2(arg("--world", None))

    if "--pairs" in a:
        for i in range(arg("--pairs", 3, int)):
            eps, why = minimal_pair(i)
            print(f"  {why}")
            for e in eps:
                print(f"     [{e.goal:26}] {e.turns[0]:52} "
                      f"ref={e.binding['reference']}")
            print()
        return

    if "--fixture" in a:
        return fixture(arg("--world", None))

    if "--mutations" in a:
        print("# label-PRESERVING mutations — the router must not change its answer\n")
        fam = {}
        for m in MUTATIONS:
            fam.setdefault(m.family, []).append(m)
        for f, ms in fam.items():
            print(f"  {f}")
            for m in ms:
                ctx = "  [needs context]" if m.needs_context else ""
                print(f"     {m.name:16}{m.tests}{ctx}")
            print()
        print("# label-CHANGING adversarials — expected label is NOT the original\n")
        for adv in ADVERSARIAL:
            print(f"  {adv.name:22}-> {adv.becomes}")
            print(f"     {adv.why}")
        print("\n# leaf-FLIP adversarials — goal AND checker change\n")
        for src, (dst, pairs) in FLIP.items():
            print(f"  {src}  ->  {dst}")
            for fr, asked in pairs:
                print(f"     {fr:40}asks {asked!r}")
            print(f"     📺 assert-state -> ℹ️ judge-reference\n")
        print("\nComposition: up to `budget` mutations, at most one per family.")
        return

    if "--adversarial" in a:
        n = arg("--adversarial", 6, int)
        print("# labelled negatives — built FROM a positive, so `no goal` is certain\n")
        rows = []
        for i, goal in enumerate(list(GRAMMAR) * 3):
            if len(rows) >= n:
                break
            base = expand(goal, idx=i)
            neg, adv = adversarial(base, i)
            rows.append((base, neg, adv))
        for base, neg, adv in rows:
            print(f"  was  [{base.goal}]  {base.turns[-1]}")
            print(f"  now  [{neg.goal}]  {neg.turns[-1]}")
            print(f"       via {adv.name} — {adv.why[:72]}\n")
        print(f"{len(rows)} negatives. Presence kappa is our weakest measurement "
              f"(~0.53) and\nthe corpus has few certain `no goal` cases; these are "
              f"certain by construction.\n")

        print("# leaf flips — same subject, different checker\n")
        flips = []
        for i, goal in enumerate(FLIP):
            base = expand(goal, idx=i)
            r = flip(base, i)
            if r:
                flips.append(r)
        for fl, src, was_utt in flips:
            print(f"  was  [{src}]  {was_utt}")
            print(f"  now  [{fl.goal}]  {fl.turns[-1]}")
            print(f"       📺 assert-state -> ℹ️ judge-reference")
            print(f"       binding {fl.binding}\n")
        if "--json" in a:
            print("\n" + json.dumps([to_case(n) for _, n, _ in rows], indent=1))
        return

    if "--world" in a:
        w = load_events(arg("--world", None))
        DF.update(build_df(w["events"]))
        NOUNISH.update(build_nounish(w["events"]))
        seekable = unambiguous(w["events"])
        w["_seekable"] = seekable
        print(f"# {w['film']}  ({w['imdb_id']})  {w['duration_s']/60:.0f} min")
        print(f"  {len(w['events'])} AD cues -> {len(seekable)} unambiguous "
              f"seek targets ({100*len(seekable)//len(w['events'])}%)\n")
        n = arg("--n", 6, int)
        LEVELS = {0: "verbatim", 1: "adjunct dropped", 2: "main clause only",
                  3: "keywords only"}
        kept, dropped = [], Counter()
        for level in LEVELS:
            got = 0
            for i in range(n * 12):
                r = sample_seek(w, i, level)
                if r is None:
                    dropped[level] += 1
                    continue
                kept.append(r)
                got += 1
                if got >= n:
                    break

        for level, name in LEVELS.items():
            rows = [r for r in kept if r[2]["level"] == level]
            att = len(rows) + dropped[level]
            print(f"── L{level} {name}   kept {len(rows)}/{att} attempts")
            for ep, cue, d in rows:
                print(f"     {ep.turns[0]}")
                print(f"        -> t={ep.binding['want']:.1f}s   "
                      f"bow margin {d['bow_margin']}")
            print()

        print("survival of the uniqueness check, by compression level:")
        for level, name in LEVELS.items():
            rows = [r for r in kept if r[2]["level"] == level]
            att = len(rows) + dropped[level]
            print(f"  L{level} {name:20}{len(rows)}/{att} "
                  f"({100*len(rows)//att if att else 0}%)")
        print("\nL0-L2 survival is uninformative BY CONSTRUCTION: targets are drawn "
              "from the\nrival<=0.34 pool, so they were already unambiguous before "
              "compression. Only L3\ntells you anything — and it says compression "
              "destroys the referent most of the time.")
        print("\nA case a bag-of-words baseline already solves is not testing "
              "retrieval; bow margin\nis how far the target beat the runner-up.")
        if "--json" in a:
            print("\n" + json.dumps([{**to_case(e), "diag": d}
                                     for e, _, d in kept], indent=1))
        return

    eps = build(arg("--n", 3, int))
    if "--json" in sys.argv:
        print(json.dumps([to_case(e) for e in eps], indent=1))
        return

    print(f"# {len(eps)} episodes from {len(GRAMMAR)} leaves "
          f"(seed {SEED})\n")
    for e in eps:
        print(f"── {e.id}   goal={e.goal}")
        for t, tag in zip(e.turns, e.transitions):
            print(f"     {t!r}")
            print(f"        └ {tag}")
        print(f"     binding  {e.binding}")
        if e.mutations:
            print(f"     mutated  {'+'.join(e.mutations)}")
        print()

    # what the corpus covers, which is the point of generating rather than authoring
    print("coverage")
    print(f"  leaves            {len(GRAMMAR)}")
    print(f"  episodes          {len(eps)}")
    print(f"  multi-turn        {sum(1 for e in eps if len(e.turns) > 1)}")
    print(f"  with a goal cut   {sum(1 for e in eps if e.cut_points)}")
    mix = Counter(t.split(" (")[0] for e in eps for t in e.transitions)
    muts = Counter(m for e in eps for m in e.mutations)
    print(f"  transition mix    {dict(mix)}")
    print(f"  mutations used    {dict(muts)}")
    print("\nEvery binding above was computed BEFORE its sentence existed.")


if __name__ == "__main__":
    main()
