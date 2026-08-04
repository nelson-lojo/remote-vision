#!/usr/bin/env python3
"""Derive the consolidated taxonomy from the raw blind labels.

Reads blind-labels.json and grouping.json, never writes either. The categories are
the human verdict; the only collapse applied here is scheduling, which is a flag
rather than a class.
"""
import json, pathlib, sys

from collections import Counter, defaultdict

RAW = json.loads(open("revisions/v1-open-coding/labels.json").read())

# --- fixes to the raw flags ---------------------------------------------------
# "out-of-film factual question" was recorded 📺❌ ℹ️❌, which reads as a
# prohibition; its own condition says the user learns a fact.
FLAG_FIX = {"out-of-film factual query": {"info": True}}

# --- conditions rewritten after reading a leaf against its own members --------
# The first wording of a condition is a guess made while coding; checking it
# against every instance the leaf accumulated is a separate step, and it is where
# a leaf that has drifted shows up.
COND_FIX = {
    # was: "The user learns about a desired film / piece of content while not
    # watching it" — which described neither most of its members (they want
    # something playing, not something explained) nor the scope constraint
    # (everything happens while content is playing).
    "content discovery":
        "The user learns enough information to decide what film / piece of "
        "content to play",
    # The query family, rewritten together 2026-08-03. The four factual leaves are a
    # scope ladder — the moment in isolation, the story, the film as an artifact, the
    # world outside it — and the axis separating them from `viewpoint query` is
    # falsifiable fact versus subjective determination, stated in the conditions
    # themselves rather than left to a precedence rule.
    "immediate factual query":
        "The user knows something asked about the immediate scene/shot/line/sound "
        "in isolation.",
    "story factual query":
        "The user learns a desired falsifiable fact about the overall story.",
    "film level factual query":
        "The user knows a desired non-diegetic fact about the currently playing film "
        "as a distinct entity (e.g. production date, box office revenue, casting).",
    "out-of-film factual query":
        "The user learns the desired fact about the greater world that's not based in "
        "or about the currently playing film.",
    "viewpoint query":
        "The user hears a viewpoint that a hypothetical Rumi viewer might think, "
        "including a subjective determination.",
    # Keyed on sufficiency, not on referent: `story factual query` is satisfied by
    # knowing one specific fact, this by being able to carry on. The inability to
    # sensemake is part of the condition, which is what keeps a plain story question
    # out of it.
    "recap or explanation":
        "The user, unable to sensemake the current story, receives sufficient "
        "information to continue watching.",
    # "or into another player" added: leaving one player for another is the same
    # goal as leaving for a search screen. This subsumes `cross-device nav`.
    "meta nav":
        "the user navigates to a desired something outside of the player "
        "(e.g. a search screen, synopsis) or into another player",
}

# --- leaves struck from the codebook ------------------------------------------
# Zero instances after v3 and never a defensible pick: keeping a leaf nobody uses
# inflates the option count for every future coder and makes the codebook harder
# to apply, at no benefit.
DROP_LEAVES = {
    "speech style",   # struck 2026-08-03: 0 instances at v3
}

# --- leaves renamed -----------------------------------------------------------
# The query family used two words for one thing — three leaves called `query` and
# two called `question`, in the same category. A rater answered `film level factual
# question`, which does not exist, and the answer was discarded. Renames are applied
# everywhere: the codebook, the revision layers, and the derived tables. The raw
# labels in blind-labels.json keep the original names.
RENAME = {
    "immediate factual question": "immediate factual query",
    "out-of-film factual question": "out-of-film factual query",
}
rn = lambda n: RENAME.get(n, n)

# --- label versions, applied in order ---------------------------------------
# blind-labels.json is v1 and is never edited. Later passes are layers in
# revisions/, keyed by entry id, each carrying the instrument that produced it and
# what it supersedes. See revisions/README.md — v3 is NOT independent of the raters,
# so agreement measured against it is post-reconciliation, not reliability.
LAYERS = sorted((json.loads(f.read_text())
                 for f in pathlib.Path("revisions").glob("v*/labels.json")
                 if "v1-" not in f.parent.name),
                key=lambda l: l["meta"]["version"])

REV, REV_SRC = {}, {}          # id -> label, and which version set it
for _layer in LAYERS:
    for _uid, _val in _layer["labels"].items():
        REV[_uid] = _val
        REV_SRC[_uid] = _layer["meta"]["version"]

STATUS_VALS = {"no goal": "nogoal", "can't tell": "cant", "none fit": "nonefit"}


def effective(u):
    """(status, [goals]) for an entry after every revision layer."""
    val = REV.get(u["id"])
    if val is None:
        return u["status"], [rn(g) for g in u["goals"]]
    if val in STATUS_VALS:
        return STATUS_VALS[val], []
    return "goal", [rn(val)]


# --- scheduling promoted to a third flag -------------------------------------
# Instances whose only distinguishing feature was a deferred satisfaction
# moment. The base class is what remains once ⏰ is factored out.
SCHEDULED = {
    "scheduled external mutation":   "external mutation",
    "scheduled player mutation":     None,   # base class unresolved
    "scheduled player/meta nav":     None,   # timeline vs meta unresolved
}

# --- held out: needs a human decision before it can be counted --------------
UNRESOLVED = {
    "viewpoint query || story factual query":
        "one class or two — the name and the condition are both an `||`",
}

# --- second-order groups: the verdict, read from the board's own export ------
# grouping.json is authoritative. Categories and membership are not restated
# here, so this file cannot drift from what was actually sorted.
VERDICT = json.loads(open("revisions/v2-card-sort/grouping.json").read())
RAW_GROUP = {rn(l["name"]): c["name"]
             for c in VERDICT["categories"] for l in c["leaves"]
             if l["name"] not in DROP_LEAVES}
CAT_ORDER = [c["name"] for c in VERDICT["categories"]]


def leaf_of(name):
    """Raw class -> leaf. The only collapse is scheduling, which is a flag."""
    return SCHEDULED.get(name) or name


GROUP = {c: [] for c in CAT_ORDER}
for raw, cat in RAW_GROUP.items():
    leaf = leaf_of(raw)
    if leaf not in GROUP[cat]:
        GROUP[cat].append(leaf)

goal_by_name = {rn(g["name"]): dict(g) for g in RAW["goals"]}
for name, fix in FLAG_FIX.items():
    goal_by_name[name].update(fix)
for name, cond in COND_FIX.items():
    goal_by_name[name]["cond"] = cond

leaf_flags, leaf_n, leaf_sched, leaf_from = {}, Counter(), Counter(), defaultdict(set)
pending = Counter()

def goals_of(u):
    """The goals on an entry after all revision layers."""
    return effective(u)[1]


def status_of(u):
    """The presence status after all revision layers."""
    return effective(u)[0]


for u in RAW["units"]:
    if status_of(u) != "goal":
        continue
    for name in goals_of(u):
        if name in UNRESOLVED:
            pending[name] += 1
            continue
        sched = name in SCHEDULED
        leaf = leaf_of(name)
        g = goal_by_name[name]
        leaf_flags.setdefault(leaf, (g["tv"], g["info"]))
        leaf_n[leaf] += 1
        leaf_from[leaf].add(name)
        if sched:
            leaf_sched[leaf] += 1

if "--labels" in sys.argv:
    # The merged label set, materialised. Not committed: revisions/ holds the layers,
    # and a stale snapshot beside them is a second authority waiting to disagree.
    json.dump({"meta": {"labels": "merged from revisions/", "base": "revisions/v1-open-coding/labels.json",
                        "layers": [{k: l["meta"][k] for k in ("version", "name", "n")}
                                   for l in LAYERS],
                        "independence": "layers 3+ were formed while reading rater output; "
                                        "agreement against them is post-reconciliation"},
               "labels": {u["id"]: {"src": u["src"], "ord": u["ord"],
                                    "status": status_of(u), "goals": goals_of(u),
                                    "setBy": REV_SRC.get(u["id"], 1)}
                          for u in RAW["units"]}},
              sys.stdout, indent=1, ensure_ascii=False)
    sys.exit(0)

# --- machine-readable form, for the drag-drop grouper ------------------------
if "--json" in sys.argv:
    items = []
    for leaf, n in leaf_n.items():
        tv, info = leaf_flags[leaf]
        items.append({"id": "L" + str(len(items)), "name": leaf, "n": n,
                      "tv": tv, "info": info, "sched": leaf_sched[leaf],
                      "from": sorted(leaf_from[leaf]), "held": False})
    for name, n in pending.most_common():
        g = goal_by_name[name]
        items.append({"id": "L" + str(len(items)), "name": name, "n": n,
                      "tv": g["tv"], "info": g["info"], "sched": 0,
                      "from": [name], "held": True, "why": UNRESOLVED[name]})
    by_name = {i["name"]: i["id"] for i in items}
    seed = [{"name": g, "items": [by_name[l] for l in ls if l in by_name]}
            for g, ls in GROUP.items()]

    # the raw 27, ungrouped and unmerged, for regrouping at that granularity
    raw_n = Counter()
    for u in RAW["units"]:
        if status_of(u) == "goal":
            for name in goals_of(u):
                raw_n[name] += 1
    raw_items = [{"id": "R" + str(k), "name": g["name"], "n": raw_n[g["name"]],
                  "tv": g["tv"], "info": g["info"], "sched": 0,
                  "from": [g["name"]], "held": False, "cond": g.get("cond", "")}
                 for k, g in enumerate(goal_by_name.values())]

    # whatever grouping was exported from the board earlier, as a restorable preset
    first_pass = None
    try:
        prev = json.load(open("grouping.json"))
        first_pass = [{"name": c["name"],
                       "items": [by_name[l["name"]] for l in c["leaves"]
                                 if l["name"] in by_name]}
                      for c in prev["categories"]]
    except Exception:
        pass

    json.dump({"items": items, "seed": seed, "raw": raw_items,
               "firstPass": first_pass}, sys.stdout, ensure_ascii=False)
    sys.exit(0)


# ---------------------------------------------------------------------------
def cell(tv, info):
    return f"{'✅' if tv else '❌'} {'✅' if info else '❌'}"

placed = {l for ls in GROUP.values() for l in ls}
orphans = set(leaf_n) - placed

print(f"# Taxonomy\n")
print(f"{len(RAW['goals'])} raw classes → {len(leaf_n)} leaves in {len(GROUP)} groups, "
      f"{sum(leaf_n.values())} instances placed, {sum(pending.values())} held out\n")
print(f"{'':2}{'group / leaf':44} {'📺':>3} {'ℹ️':>3} {'⏰':>4} {'n':>5}")
for grp, leaves in GROUP.items():
    live = [l for l in leaves if leaf_n[l]]
    if not live:
        continue
    print(f"\n{grp}  ({sum(leaf_n[l] for l in live)})")
    for l in live:
        tv, info = leaf_flags[l]
        s = str(leaf_sched[l]) if leaf_sched[l] else "·"
        src = leaf_from[l]
        note = f"   ← {' + '.join(sorted(src))}" if len(src) > 1 else ""
        print(f"  {l:44} {'✅' if tv else '❌':>3} {'✅' if info else '❌':>3} {s:>4} {leaf_n[l]:5d}{note}")

if orphans:
    print("\nUNGROUPED:", ", ".join(sorted(orphans)))



print(f"\n\n## Held out — {sum(pending.values())} instances need a decision\n")
for name, n in pending.most_common():
    print(f"  {n:4d}  {name}\n        {UNRESOLVED[name]}")

print("\n\n## Cell distribution (instances placed)\n")
cells = Counter()
for l, n in leaf_n.items():
    cells[leaf_flags[l]] += n
print(f"{'':16}{'ℹ️ ✅':>8}{'ℹ️ ❌':>8}")
for tv in (True, False):
    print(f"📺 {'✅' if tv else '❌':13}"
          f"{cells[(tv, True)]:>8}{cells[(tv, False)]:>8}")
print(f"\n⏰ scheduled: {sum(leaf_sched.values())} instances across "
      f"{len([l for l in leaf_sched if leaf_sched[l]])} leaves")
