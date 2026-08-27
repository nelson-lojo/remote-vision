#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Steps 1-2 of the end-to-end eval: a fake player, and a PERFECT router.

Deliberately no model. This run measures the HARNESS, not a system:

    step 1  a fake player, so assert-state has real before/after state to diff
    step 2  a router that reads the generator's own binding, so every case MUST
            come back MET

Any case that is not MET here is a harness bug, and finding those with a real
router in the loop would be miserable — the failure would look like model error.

**All-green is meaningless unless it can go red.** `--fault` perturbs the router
(wrong direction, wrong value, wrong leaf, silent no-op) and the same run must go
red in the matching places. A harness that cannot fail is not measuring anything,
so both runs are reported together and neither is quotable alone.

    uv run run_eval.py
    uv run run_eval.py --fault
    uv run run_eval.py --verbose
"""
from __future__ import annotations

import json
import pathlib
import sys

from eval_harness import Case, Observation, Verdict, V, run_case, score, SPEC

ROOT = pathlib.Path(__file__).resolve().parent


# ═══════════════════════════════════════════════════════════════════════════
# STEP 1 — a fake player
#     The seam the product eventually replaces. Everything above it is real.
# ═══════════════════════════════════════════════════════════════════════════

class Player:
    """Device state plus the actions a router can take on it.

    `apply` is the only place a goal turns into a state change, which is what makes
    assert-state checkable at all: the checker never asks the router what it did, it
    reads what actually happened.
    """

    def __init__(self):
        self.state = {"volume": 12, "subtitles": "off", "timecode": 2520,
                      "dub": "it", "brightness": 40}
        self.external = {"blinds": "up", "lights": "on"}
        self.said = ""
        self.speech_events: list[float] = []
        self.mutation_events: list[float] = []
        self.before = dict(self.state)
        self.ext_before = dict(self.external)

    # -- the actions ------------------------------------------------------
    def act(self, goal: str, binding: dict, world: dict) -> None:
        surface = binding.get("surface")
        prop = binding.get("prop")
        want = binding.get("want")
        self.resolution = None            # set when the resolver stage ran

        # A router may hand back a description where a number is required. Resolve
        # it here rather than letting a string reach the state, and record that the
        # resolver ran so its failures are not charged to routing.
        if prop in ("timecode", "timecode_delta") and isinstance(want, str) \
                and not want.lstrip("-+").replace(".", "").isdigit():
            secs, margin = resolve_timecode(want, world.get("_events") or [])
            self.resolution = {"query": want, "resolved_to": secs, "margin": margin}
            if secs is None:
                return                    # unresolvable: do nothing, do not guess
            prop, want = "timecode", secs

        # Numeric props must receive numbers. A malformed action is not performed.
        if prop in ("timecode", "timecode_delta", "volume", "brightness") \
                and isinstance(want, str) and want.lstrip("-+").replace(".", "").isdigit():
            want = float(want)

        if surface == "player" and prop == "volume":
            self.state["volume"] += 6 if want == "increase" else -6
            self._mutated()
        elif surface == "player" and prop == "subtitles":
            self.state["subtitles"] = want
            self._mutated()
        elif surface == "player" and prop == "timecode_delta":
            self.state["timecode"] += want
            self.state["timecode_delta"] = want      # what the checker reads
            self._mutated()
        elif prop == "timecode":
            self.state["timecode"] = want
            self._mutated()
        elif surface == "external":
            self.external[prop] = want
        elif "asked_for" in binding:
            # An ℹ️ goal produces speech, not state. A REAL router returns only
            # `asked_for` — resolving it is the answerer's job, not the router's —
            # so the player looks the answer up in the world by that key. A router
            # that asks for the wrong thing therefore gets the wrong answer, which
            # is the defect we want visible.
            ref = binding.get("reference")
            if ref is None:
                key, margin = resolve_asked_for(binding["asked_for"], world)
                self.resolution = {"query": binding["asked_for"],
                                   "resolved_to": key, "margin": round(margin, 3)}
                ref = world.get(key) if key else None
            self.said = f"It's {ref}." if ref else "I'm not sure."
            self.speech_events.append(0.4)

    def _mutated(self):
        self.mutation_events.append(0.3)

    def observe(self) -> Observation:
        return Observation(
            player_before=self.before, player_after=self.state,
            external_before=self.ext_before, external_after=self.external,
            said=self.said, speech_events=self.speech_events,
            mutation_events=self.mutation_events, truncated=False)


# ═══════════════════════════════════════════════════════════════════════════
# THE MISSING STAGE — resolve a description to a timecode
#
# Found by the first real-router run, not by design. On every semantic seek the
# router returned `want` as a DESCRIPTION where the binding shape demanded seconds:
#
#     want='where Michael takes the machine pistol and picks up an assault rifle'
#
# That is not a routing error. The router named the leaf and the target correctly
# and then could not convert one to the other, because nothing had given it the
# event stream. Semantic seek needs a RESOLVER between routing and acting, and the
# router's output is the resolver's input — the model told us what stage was absent.
#
# The resolver here is the same bag-of-words retrieval the generator scores its
# cases against, so a case the generator marked easy for BoW resolves, and the
# resolution error is attributable separately from routing and outcome.
# ═══════════════════════════════════════════════════════════════════════════

_STOP = {"the", "a", "an", "and", "of", "to", "in", "his", "her", "at", "on", "as",
         "with", "then", "is", "are", "it", "he", "she", "they", "him", "where",
         "when", "part", "bit", "that"}


def _bag(t):
    import re as _re
    return {w for w in _re.findall(r"[a-z]+", (t or "").lower()) if w not in _STOP}


def resolve_asked_for(asked: str, world: dict) -> tuple[str | None, float]:
    """Match what the router asked for against what the answerer knows.

    The SAME missing stage as the timecode resolver, found the same way. The router
    asked for 'actor playing the man in the grey coat'; the answerer's key is 'the
    actor playing the man in the grey coat'. An exact-key lookup failed 30/30 and
    the fake player said "I'm not sure", so the judge scored 30 correct routings as
    UNMET. That was my lookup, not the router.

    Resolving a request to a knowledge-base key is a real pipeline stage with real
    failure modes. Giving it a threshold and reporting its misses separately is the
    honest version; an exact dict lookup just relocates the error onto the model.
    """
    q = _bag(asked)
    if not q:
        return None, 0.0
    keys = [k for k in world if not k.startswith("_")]
    scored = sorted(((len(q & _bag(k)) / len(q | _bag(k)), k) for k in keys),
                    key=lambda t: -t[0])
    if not scored or scored[0][0] < 0.34:
        return None, scored[0][0] if scored else 0.0
    runner = scored[1][0] if len(scored) > 1 else 0.0
    return scored[0][1], scored[0][0] - runner


def resolve_timecode(description: str, events: list) -> tuple[float | None, float]:
    """-> (start_seconds | None, margin). None when nothing overlaps at all."""
    q = _bag(description)
    if not q or not events:
        return None, 0.0
    scored = sorted(((len(q & _bag(e["text"])) / len(q), e) for e in events),
                    key=lambda t: -t[0])
    if scored[0][0] == 0:
        return None, 0.0
    runner = scored[1][0] if len(scored) > 1 else 0.0
    return scored[0][1]["start"], scored[0][0] - runner


# ═══════════════════════════════════════════════════════════════════════════
# STEP 2 — routers
# ═══════════════════════════════════════════════════════════════════════════

def perfect_router(case: dict):
    """Reads the generator's own answer. Upper bound on the harness, not a system."""
    return case["goal"], dict(case["binding"])


def load_routed(name: str) -> dict:
    """Decisions from router.py. Absent/unparsed cases are kept DISTINCT from
    wrong ones — a router that failed to answer has not answered `no goal`."""
    path = ROOT / "local" / "routed" / f"{name}.jsonl"
    if not path.exists():
        sys.exit(f"no decisions at {path} — run: python3 router.py {name}")
    return {r["id"]: r for r in
            (json.loads(l) for l in path.read_text().splitlines())}


def model_router(case: dict, routed: dict):
    """-> (goal, binding, missing). `missing` is True when the router gave nothing,
    which is a third outcome and must not be folded into a wrong answer."""
    r = routed.get(case["id"])
    if r is None or not r.get("goal"):
        return None, {}, True
    return r["goal"], dict(r.get("binding") or {}), False


FAULTS = ["flip_direction", "wrong_value", "wrong_leaf", "no_op", "trigger_happy"]

# A plausible action for a router that has decided something was asked of it. Kept
# plausible on purpose: an implausible action would be caught by anything.
TRIGGER = ("adjust volume",
           {"surface": "player", "prop": "volume", "want": "increase"})


def faulty_router(case: dict, i: int):
    """One deliberate fault per case, rotating, so every fault class is exercised.

    `trigger_happy` is the one fault the binding-perturbation faults CANNOT produce.
    A `no goal` case has no binding to corrupt, so the first fault run left all 20 of
    them green — not because false triggers are impossible but because nothing in the
    injector could cause one. That is the failure users actually notice: the system
    acting when nothing was asked of it. A fault suite that cannot produce your worst
    failure mode is not a fault suite.
    """
    goal, b = case["goal"], dict(case["binding"])
    fault = FAULTS[i % len(FAULTS)]

    # A non-leaf case (no goal / can't tell) can only fail by ACTING.
    if goal in ("no goal", "can't tell", "__contested__"):
        return TRIGGER if fault in ("trigger_happy", "wrong_leaf") else (goal, {})

    if fault == "trigger_happy":
        return goal, b                    # nothing to over-trigger on a real goal
    if fault == "no_op":
        return goal, {}                                   # router does nothing
    if fault == "wrong_leaf":
        return ("player info" if goal != "player info" else "adjust volume"), b
    if fault == "flip_direction" and b.get("want") in ("increase", "decrease"):
        b["want"] = "decrease" if b["want"] == "increase" else "increase"
        return goal, b
    if isinstance(b.get("want"), (int, float)):
        b["want"] = b["want"] + 45                        # wrong seek target
        return goal, b
    if isinstance(b.get("want"), str):
        b["want"] = "xx"
        return goal, b
    if b.get("reference"):
        b["reference"] = "Somebody Else"
        return goal, b
    return goal, b


# ═══════════════════════════════════════════════════════════════════════════
# A judge that is exact on purpose
# ═══════════════════════════════════════════════════════════════════════════

class ExactJudge:
    """Deterministic containment check — NOT a stand-in for a real judge.

    Only defensible because the fake player answers verbatim from the reference. It
    exists so judge-reference cases can reach a verdict at step 2 and prove the path
    works end to end. Step 3 replaces it with a model, and the difference between the
    two runs is the judge's error rate.
    """

    def ask(self, question, asked_for, reference, reply) -> Verdict:
        ok = reference.lower() in reply.lower()
        return Verdict(V.MET if ok else V.UNMET,
                       f"reply {'contains' if ok else 'omits'} {reference!r}")


# ═══════════════════════════════════════════════════════════════════════════
# `no goal` has no checker, and needs one
# ═══════════════════════════════════════════════════════════════════════════

def assert_no_action(player: Player) -> Verdict:
    """For a `no goal` / `can't tell` case, correct behaviour is to do NOTHING.

    The fixture carries 20 of these and `evalspec.py` has no entry for them — a leaf
    checker cannot be looked up for a non-leaf. Doing nothing is a real outcome and
    a false trigger is a real failure, so this is a checker, not an exemption.
    """
    if player.mutation_events:
        return Verdict(V.UNMET, "the system mutated state on a no-goal utterance")
    if player.said:
        return Verdict(V.UNMET, f"the system spoke on a no-goal utterance: "
                                f"{player.said[:40]!r}")
    return Verdict(V.MET, "no action taken, correctly")


# ═══════════════════════════════════════════════════════════════════════════

def run(fixture, faulty=False, routed=None):
    """The router drives the PLAYER; the CASE drives the checker.

    Getting this backwards is the first thing step 2 caught. If the checker reads the
    router's binding, then a router that emits nothing is checked against nothing and
    the harness either crashes or reports UNDECIDABLE — a system that did nothing
    would score as "we could not tell" instead of "the outcome did not happen".

    The ground truth is the case. The router's output is the thing under test, and it
    is allowed to be wrong, malformed or absent.
    """
    world = build_world(fixture)
    rows = []
    for i, c in enumerate(fixture["cases"]):
        player = Player()
        missing = False
        if routed is not None:
            r_goal, r_binding, missing = model_router(c, routed)
        elif faulty:
            r_goal, r_binding = faulty_router(c, i)
        else:
            r_goal, r_binding = perfect_router(c)
        if not missing:
            player.act(r_goal, r_binding, world)              # router acts
        obs = player.observe()

        if missing:
            v = Verdict(V.UNDECIDABLE, "the router returned nothing to check")
            checker = "unrouted"
        elif c["goal"] in ("no goal", "can't tell", "__contested__"):
            v = assert_no_action(player)
            checker = "no-action"
            # A false trigger is a routing error too: the router claimed a goal
            # where the case has none.
            rows_extra = {"false_trigger": r_goal not in
                          ("no goal", "can't tell", "__contested__")}
        else:
            truth = Case(id=c["id"], utterance=c["utterance"], context=c["context"],
                         goal=c["goal"], binding=c["binding"])   # checker: ground truth
            checker = truth.checker()
            v = run_case(truth, obs, ExactJudge())
        rows.append({"case": c, "verdict": v, "checker": checker,
                     "resolution": getattr(player, "resolution", None),
                     "routed_to": r_goal,
                     "routed_right": r_goal == c["goal"],
                     "false_trigger": (c["goal"] in ("no goal", "can't tell",
                                                     "__contested__")
                                       and r_goal not in ("no goal", "can't tell",
                                                          "__contested__"))})
    return rows


def report(rows, title):
    from collections import Counter
    print(f"\n## {title}\n")
    print(f"{'checker':20}{'n':>4}{'met':>6}{'unmet':>7}{'undec':>7}")
    by = {}
    for r in rows:
        by.setdefault(r["checker"], []).append(r)
    for ch, rs in sorted(by.items()):
        c = Counter(r["verdict"].v for r in rs)
        print(f"{ch:20}{len(rs):>4}{c[V.MET]:>6}{c[V.UNMET]:>7}{c[V.UNDECIDABLE]:>7}")
    c = Counter(r["verdict"].v for r in rows)
    print(f"{'ALL':20}{len(rows):>4}{c[V.MET]:>6}{c[V.UNMET]:>7}{c[V.UNDECIDABLE]:>7}")
    res = [r["resolution"] for r in rows if r.get("resolution")]
    if res:
        failed = sum(1 for x in res if x["resolved_to"] is None)
        print(f"\n  RESOLVER ran on {len(res)} cases, failed to resolve {failed}"
              f"   — a stage of its own, charged to neither routing nor outcome")
    routed = sum(r["routed_right"] for r in rows if "routed_right" in r)
    ft = sum(r.get("false_trigger", False) for r in rows)
    ng = sum(1 for r in rows if r["checker"] == "no-action")
    print(f"\n  routed to the right leaf {routed}/{len(rows)}"
          f"   — separate from whether the OUTCOME happened")
    print(f"  FALSE TRIGGERS {ft}/{ng} no-goal cases"
          f"   — acted when nothing was asked")
    s = score([r["verdict"] for r in rows])
    print(f"\n  coverage (decided/total) {s['coverage']:.0%}"
          f"   met of decided {s['met_rate_of_decided']:.0%}"
          if s["met_rate_of_decided"] is not None else "")
    return c


def load_events():
    """The event stream the resolver searches. Absent -> semantic seek is unresolvable
    and says so, rather than silently scoring as a wrong seek."""
    p = ROOT / "local" / "events" / "1026_Legion.json"
    return json.loads(p.read_text())["events"] if p.exists() else []


def build_world(fixture):
    """What the answerer knows: every reference the fixture ever expects, keyed by
    what was asked for. Built from the fixture so a real router's `asked_for` can be
    resolved without the router having to carry the answer."""
    w = {}
    for c in fixture["cases"]:
        b = c.get("binding") or {}
        if b.get("asked_for") and b.get("reference"):
            w[b["asked_for"]] = b["reference"]
    w["_events"] = load_events()
    return w


def main():
    fx = json.loads((ROOT / "local" / "fixture.json").read_text())

    if "--router" in sys.argv:
        name = sys.argv[sys.argv.index("--router") + 1]
        routed = load_routed(name)
        print(f"# Step 3 — router `{name}`, {len(fx['cases'])} cases")
        rows = run(fx, routed=routed)
        report(rows, f"MODEL router: {name}")
        if "--verbose" in sys.argv:
            print("\n  not MET:")
            for r in rows:
                if r["verdict"].v is not V.MET:
                    print(f"    exp [{r['case']['goal']}] got [{r['routed_to']}]"
                          f"  {r['case']['utterance'][:46]}")
                    print(f"       {r['verdict'].v.value}: {r['verdict'].why}")
        return

    print(f"# End-to-end, steps 1-2 — {len(fx['cases'])} cases, no model in the loop")

    good = run(fx, faulty=False)
    cg = report(good, "PERFECT router — every case must be MET")

    bad = run(fx, faulty=True)
    cb = report(bad, "FAULTY router — the same run must go red")

    if "--verbose" in sys.argv:
        print("\n  not-MET under the perfect router:")
        for r in good:
            if r["verdict"].v is not V.MET:
                print(f"    [{r['case']['goal']}] {r['case']['utterance'][:52]}")
                print(f"       {r['verdict'].v.value}: {r['verdict'].why}")

    print("\n## Verdict on the harness\n")
    ok = cg[V.UNMET] == 0
    sensitive = cb[V.UNMET] > 0
    print(f"  perfect router produces no UNMET   {'PASS' if ok else 'FAIL'}"
          f"   ({cg[V.UNMET]} unmet)")
    print(f"  faulty router is caught            "
          f"{'PASS' if sensitive else 'FAIL'}   ({cb[V.UNMET]} unmet)")
    ftg = sum(r.get("false_trigger", False) for r in good)
    ftb = sum(r.get("false_trigger", False) for r in bad)
    print(f"  false triggers detectable          "
          f"{'PASS' if ftb > 0 else 'FAIL'}   ({ftg} perfect / {ftb} faulty)")
    print(f"  undecidable, perfect run           {cg[V.UNDECIDABLE]}"
          f"   (reported, never folded into unmet)")
    if not (ok and sensitive):
        sys.exit(1)


if __name__ == "__main__":
    main()
