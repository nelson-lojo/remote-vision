#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Assemble explorer/app.html — the three tools over one payload, under tabs.

  uv run explorer/build_app.py

They were three files built at three different times, and two had gone stale
against the labels. One payload, built here, cannot drift between tabs.

localStorage keys are unchanged from the standalone tools, so existing tagging,
groupings and revisions carry over.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
from collections import Counter

RATERS = ["gpt-5.5-low", "gpt-5.5-medium", "gpt-5.5-high", "gpt",
          "gpt-5.4-low", "gpt-5.4-medium", "gpt-5.4-high",
          "gpt-5.4-mini-low", "gpt-5.4-mini-medium", "gpt-5.4-mini-high",
          "gemini", "gemini-flash-high", "gemini-pro"]

exec((ROOT / "consolidate.py").read_text().split("# --- machine-readable")[0])
CB = json.load(open("revisions/v5-codebook-lock/codebook.json"))
CAT = {l["name"]: l["category"] for l in CB["leaves"]}
COND = {l["name"]: l["condition"] for l in CB["leaves"]}
FLAG = {l["name"]: {"tv": l["tv"], "info": l["info"]} for l in CB["leaves"]}

D = json.load(open("revisions/v1-open-coding/labels.json"))
U = {u["id"]: u for u in D["units"]}

shown = {}
for block in (ROOT / "llm-labels/units-win.txt").read_text().split("\n\n"):
    if block.strip():
        uid = re.match(r"### (\S+)", block).group(1)
        shown[uid] = re.search(r"```\n(.*?)\n```", block, re.S).group(1).split("\n")


def tsv(p, ren=True):
    out = {}
    for line in pathlib.Path(p).read_text().splitlines():
        q = line.split("\t")
        if len(q) >= 2:
            out[q[0]] = rn(q[1]) if ren else q[1]
    return out


def traces(d, r):
    out = {}
    p = pathlib.Path(d, "traces", f"{r}.jsonl")
    if p.exists():
        for line in p.read_text().splitlines():
            if line.strip():
                x = json.loads(line)
                out[x["id"]] = [(x.get("text") or "").strip(),
                                (x.get("thoughts") or "").strip()]
    return out


A3 = {r: tsv(ROOT / "llm-labels/applyv2" / f"{r}.tsv") for r in RATERS}
A2 = {r: tsv(ROOT / "llm-labels/applyv1" / f"{r}.tsv") for r in RATERS}
T3 = {r: traces(ROOT / "llm-labels/applyv2", r) for r in RATERS}
P8 = {}
for r in RATERS:
    m = {}
    for line in pathlib.Path(ROOT / "llm-labels/presencev4" / f"{r}.tsv").read_text().splitlines():
        q = line.split("\t")
        if len(q) >= 2:
            t = re.sub(r"[^a-z ]", "", q[1].lower())
            m[q[0]] = ("?" if "can" in t and "tell" in t
                       else "no" if t.startswith("no") else "goal")
    P8[r] = m


def lab(u, v2):
    st, gs = (effective(u) if v2 else (u["status"], [rn(g) for g in u["goals"]]))
    return (gs[0] if st == "goal" and gs else
            "no goal" if st == "nogoal" else "can't tell" if st == "cant" else "")


entries = []
for uid, lines in shown.items():
    u = U[uid]
    votes = [A3[r].get(uid, "") for r in RATERS]
    live = [v for v in votes if v]
    top = max(set(live), key=live.count) if live else ""
    entries.append({
        "id": uid, "src": u["src"], "ord": u["ord"], "lines": lines,
        "v1": lab(u, False), "v2": lab(u, True),
        "multi": len(u["lines"]) > 1,
        "top": top, "nTop": live.count(top) if top else 0, "nVotes": len(live),
        "r": {r: [A3[r].get(uid, ""), A2[r].get(uid, ""), P8[r].get(uid, ""),
                  T3[r].get(uid, ["", ""])[0], T3[r].get(uid, ["", ""])[1]]
              for r in RATERS},
    })
entries.sort(key=lambda e: (e["src"], e["ord"]))

# tagger units keep before/after for the reveal
units = [{"id": u["id"], "src": u["src"], "ord": u["ord"], "lines": u["lines"],
          "before": u["before"], "after": u["after"], "n": i + 1}
         for i, u in enumerate(D["units"])]

V = [u for u in D["units"] if len(u["lines"]) == 1]
n = Counter(g for u in V if status_of(u) == "goal" for g in goals_of(u))
leaves = [{"name": l, "cat": CAT[l], "cond": COND[l], "n": n[l], **FLAG[l]}
          for l in sorted(CAT, key=lambda x: (CAT[x], -n[x]))]

payload = {
    "raters": RATERS, "leaves": leaves, "entries": entries, "units": units,
    "seed": [{"name": c, "items": [l["name"] for l in leaves if l["cat"] == c]}
             for c in sorted({l["cat"] for l in leaves})],
    "stats": {"units": len(units), "valid": len(V), "entries": len(entries),
              "leaves": len(leaves), "codebook": CB["meta"]["codebook"],
              "revisions": len(REV),
              "presence": dict(Counter(status_of(u) for u in V))},
}
data = json.dumps(payload, ensure_ascii=False)
assert "</script" not in data.lower()
out = ROOT / "explorer/app.html"
out.write_text((ROOT / "explorer/app.template.html").read_text().replace("__DATA__", data))
print(f"explorer/app.html  {out.stat().st_size/1024/1024:.1f} MB · "
      f"{len(entries)} entries · {len(leaves)} leaves · {len(units)} units")
