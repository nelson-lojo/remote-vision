#!/usr/bin/env python3
"""How each leaf's outcome gets checked — and what has to be bound before it can be.

An outcome eval needs three things per goal: a *checker* (what kind of evidence
settles it), a *binding* (the condition says "the DESIRED loudness" — desired what?),
and a *window* (when the check is allowed to conclude). This script derives all three
from the locked codebook and reports how well each class held up under stage ⑨.

The checker class is not invented here. It falls out of the 📺/ℹ️ facets that were
already recorded per leaf, which is the payoff for those facets existing:

    tv=True   -> the evidence is device state       -> assert
    info=True -> the evidence is what Rumi said     -> judge
    neither   -> external state, or an absence      -> assert / assert-absence

Only the split *inside* judge is a new judgement, and it is the one that matters:
whether the condition has a referent that can be checked against, or whether it
asserts a change in the user's head.

  python3 evalspec.py            # the spec
  python3 evalspec.py --agree    # + stage ⑨ diagonal per class (reads llm-labels/)
  python3 evalspec.py --json     # machine-readable
"""
import json, pathlib, re, sys
from collections import Counter, defaultdict

CB = json.load(open("revisions/v5-codebook-lock/codebook.json"))
LEAVES = {l["name"]: l for l in CB["leaves"]}

# --- the one hand-made distinction --------------------------------------------
# Inside the ℹ️ leaves: does the condition name something that exists outside the
# user's head at check time?
#
#   reference   — there is a right answer. The judge compares the reply to it, and
#                 for `player info` the reference is machine-readable, so the judge
#                 only has to check faithfulness, not truth.
#   sufficiency — the condition is a change of state IN THE USER ("learns enough to
#                 decide", "receives sufficient information to continue", "gets
#                 evidence"). Nothing in the transcript settles it. A judge asked to
#                 score these is guessing at someone else's satisfaction.
SUFFICIENCY = {
    "content discovery",            # "learns ENOUGH information to decide"
    "recap or explanation",         # "receives SUFFICIENT information to continue"
    "invitation to perception",     # "receives PROOF that Rumi has perceived"
    "embodiment/perception query",  # "gets EVIDENCE ... through NUANCED evidence"
    "viewpoint query",              # "hears a viewpoint a hypothetical viewer MIGHT think"
}
# Absence goals: satisfied by nothing happening, so they cannot conclude on a reply.
ABSENCE = {"don't mutate tv", "shut up"}
# Deferred: the check point is in the future and the condition says so.
SCHEDULED = {"scheduled external mutation", "scheduled player mutation",
             "scheduled player/meta nav"}

# What "the desired X" has to be bound to before the condition is a predicate.
BINDING = {
    "adjust volume": "target loudness (absolute or relative, possibly 'until I say')",
    "adjust brightness (adjust device setting)": "target brightness",
    "adjust device setting": "which property, and its target value",
    "subtitles setting (player state edit)": "on/off, language, original vs dub",
    "timeline nav": "target timecode, or the event to land on",
    "meta nav": "the destination surface",
    "cross-device nav": "target device + the action on it",
    "scheduled player mutation": "target state + the trigger condition",
    "scheduled player/meta nav": "the navigation + the trigger condition",
    "external mutation": "which external system, and its target state",
    "scheduled external mutation": "external target state + the trigger time",
    "don't mutate tv": "the duration of the prohibition — NOT IN THE CONDITION",
    "shut up": "the duration of the silence — NOT IN THE CONDITION",
    "actor identification": "which on-screen character",
    "film level factual query": "which non-diegetic attribute",
    "immediate factual query": "which element of the current shot",
    "out-of-film factual query": "the fact asked for",
    "story factual query": "the fact asked for",
    "player info": "which player property (reference is readable from the player)",
    "rumi capabilities query": "the affordance being asked about",
    "content discovery": "the constraints on the choice — and 'enough' is unbound",
    "recap or explanation": "what the user failed to follow — unobservable",
    "invitation to perception": "the thing to be perceived; 'proof' is unbound",
    "embodiment/perception query": "'nuanced evidence' is unbound and circular",
    "viewpoint query": "nothing binds it; almost any opinion satisfies it",
}


def checker(name):
    l = LEAVES[name]
    if name in ABSENCE:
        return "assert-absence"
    if l["tv"] or not (l["tv"] or l["info"]):     # device state, or external state
        return "assert-state"
    return "judge-sufficiency" if name in SUFFICIENCY else "judge-reference"


SPEC = {n: {"category": l["category"], "condition": l["condition"],
            "checker": checker(n), "binding": BINDING[n],
            "deferred": n in SCHEDULED or n in ABSENCE,
            "bindable_from_utterance": n not in SUFFICIENCY and n not in ABSENCE}
        for n, l in LEAVES.items()}

if "--json" in sys.argv:
    print(json.dumps(SPEC, indent=1, sort_keys=True))
    sys.exit()

ORDER = ["assert-state", "assert-absence", "judge-reference", "judge-sufficiency"]
BLURB = {
    "assert-state": "state diff. No model in the loop — an LLM judge here is strictly worse\n"
                    "    than reading the device.",
    "assert-absence": "nothing happened, for a duration. Cannot conclude on a turn; needs a\n"
                      "    clock, and neither condition says how long.",
    "judge-reference": "compare the reply to a referent that exists. This is the class an LLM\n"
                       "    judge is actually good at.",
    "judge-sufficiency": "the condition is a change in the user's head. No referent, so the judge\n"
                         "    is estimating someone else's satisfaction from a transcript.",
}

print(f"# Outcome checkers — {len(SPEC)} leaves\n")
for c in ORDER:
    ns = [n for n in SPEC if SPEC[n]["checker"] == c]
    print(f"## {c}  ({len(ns)})\n    {BLURB[c]}\n")
    for n in sorted(ns):
        d = SPEC[n]
        print(f"  {'⏰' if d['deferred'] else '  '} {n}")
        print(f"       cond: {d['condition']}")
        print(f"       bind: {d['binding']}")
    print()

nb = [n for n in SPEC if not SPEC[n]["bindable_from_utterance"]]
print(f"Not bindable from the utterance alone: {len(nb)}")
for n in sorted(nb):
    print(f"  - {n}")
print(f"\nDeferred (cannot conclude at end of turn): "
      f"{sorted(n for n in SPEC if SPEC[n]['deferred'])}")

# --- does the class predict how hard the leaf was to agree on? ----------------
if "--agree" not in sys.argv:
    print("\n(pass --agree for the stage ⑨ diagonal per class)")
    sys.exit()

exec(pathlib.Path("consolidate.py").read_text().split("# --- machine-readable")[0])
RATERS = ["gpt-5.5-low", "gpt-5.5-medium", "gpt-5.5-high", "gpt",
          "gpt-5.4-low", "gpt-5.4-medium", "gpt-5.4-high",
          "gpt-5.4-mini-low", "gpt-5.4-mini-medium", "gpt-5.4-mini-high",
          "gemini", "gemini-flash-high", "gemini-pro"]
load = lambda r: {q[0]: rn(q[1]) for q in
                  (l.split("\t") for l in
                   pathlib.Path(f"llm-labels/applyv2/{r}.tsv").read_text().splitlines())
                  if len(q) >= 2}
A = {r: load(r) for r in RATERS}
D = json.load(open("revisions/v1-open-coding/labels.json"))
U = {u["id"]: u for u in D["units"]}
valid = {u["id"] for u in D["units"] if len(u["lines"]) == 1 and u["status"]}
items = sorted(valid.intersection(*(set(m) for m in A.values())))

hit, tot = Counter(), Counter()
for i in items:
    st, gs = effective(U[i])
    if st != "goal" or not gs:
        continue
    h = gs[0]
    if h not in SPEC:
        continue
    for r in RATERS:
        tot[h] += 1
        hit[h] += A[r][i] == h

print("\n\n# Stage ⑨ diagonal, pooled over 13 raters, v2 labels\n")
print("Does the checker class predict which leaves the raters could pin down?\n")
print(f"{'checker':20}{'leaves':>7}{'n(entries)':>12}{'diagonal':>10}")
for c in ORDER:
    ns = [n for n in SPEC if SPEC[n]["checker"] == c and tot[n]]
    h, t = sum(hit[n] for n in ns), sum(tot[n] for n in ns)
    print(f"{c:20}{len(ns):>7}{t // len(RATERS):>12}{(h / t if t else 0):>9.1%}")
print(f"\n{'leaf':42}{'checker':20}{'n':>4}{'diag':>8}")
for n in sorted(tot, key=lambda n: -hit[n] / tot[n]):
    print(f"  {n:40}{SPEC[n]['checker']:20}{tot[n] // len(RATERS):>4}"
          f"{hit[n] / tot[n]:>8.1%}")
