#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Build the leaf–surface curation app.

A **surface** is a way a person names the thing a goal is about — "the volume",
"the blinds", "the synopsis", "the guy in the coat". Surfaces are the slot domain
of an eval grammar. They are NOT a router implementation: nothing here says how to
act, only what can be named and which goal naming it belongs to.

Deliberately split from verbs and bindings. Getting the surfaces right is a
different judgement from getting the verbs right, and mixing them produced a
manifest with four fields per row that was tedious to correct and easy to skim.
One decision per card: **which leaf does this surface belong to?** Verbs and notes
are optional extras the curator can drop in when they happen to have one, and this
script transforms them afterwards.

Not blind, and not scored — this is authoring, not measurement. The blind
instrument is `build_review.py`; keeping the two apart matters for the metrology
register (`catalogue/instruments.md`).

    uv run build_surfaces.py
    open local/surface-review.html      # curate, then Export
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
LOCAL = ROOT / "local"
LOCAL.mkdir(exist_ok=True)
SEED = 20260813

CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
LEAVES = sorted(l["name"] for l in CB["leaves"])
CATEGORY = {l["name"]: l["category"] for l in CB["leaves"]}
COND = {l["name"]: l["condition"] for l in CB["leaves"]}

# ── surfaces come from the coder's OWN LABELS, not from me ─────────────────
# An earlier version seeded 95 phrases I invented, which ignored 367 units the coder
# had already assigned a leaf to. Those labels ARE the source: a phrase lifted from a
# line labelled `adjust volume` is a candidate surface for `adjust volume`, with the
# leaf supplied by the person who assigned it.
#
# So the task is confirm/correct, not assign — and the prefill is the curator's own
# prior judgement rather than my guess, which is a legitimate anchor.
#
# Extraction is deliberately loose (determiner + up to 4 words). Noise like "a bit"
# is cheaper to reject with one keystroke than to filter out and risk dropping a real
# surface such as "the start".
DET = r"(?:the|a|an|this|that|these|those|my|your|his|her|its|their)"
DEGREE = {"a bit", "a little", "a lot", "a little more", "a bit more",
          "a bit further", "a second", "a moment"}
TRAILING = {"or", "and", "is", "from", "though", "than", "but", "so", "that",
            "to", "of", "for", "with", "in", "on", "at"}


def phrases(text):
    out = set()
    for m in re.finditer(rf"\b{DET}\s+(?:[a-z']+\s+){{0,3}}[a-z']+\b", text, re.I):
        p = " ".join(m.group(0).split()).lower()
        if not (2 <= len(p.split()) <= 5):
            continue
        if p in DEGREE or p.split()[-1] in TRAILING:
            continue
        out.add(p)
    return out


merged = json.loads(subprocess.run(["python3", str(ROOT / "consolidate.py"), "--labels"],
                                   capture_output=True, text=True,
                                   cwd=ROOT).stdout)["labels"]
base = json.loads((ROOT / "revisions/v1-open-coding/labels.json").read_text())
LINES = {u["id"]: u["lines"] for u in base["units"]}

seen, items = {}, []
for uid, rec in merged.items():
    if rec.get("status") != "goal" or not rec.get("goals"):
        continue
    line = (LINES.get(uid) or [""])[-1]
    for leaf in rec["goals"]:
        for ph in phrases(line):
            key = (ph, leaf)
            if key in seen:
                seen[key]["n"] += 1
                continue
            seen[key] = {"surface": ph, "prefill": leaf, "line": line, "n": 1}
            items.append(seen[key])

# Most-attested first within each leaf: the strongest candidates get judged while
# attention is freshest, and a leaf can be abandoned once it stops paying.
items.sort(key=lambda d: (d["prefill"], -d["n"], d["surface"]))
for n, it in enumerate(items):
    it["id"] = n

HTML = """<meta charset="utf-8">
<title>Leaf–surface curation</title>
<style>
:root{--bg:#fff;--fg:#111;--mut:#666;--line:#e3e3e3;--acc:#1a5fb4;--warn:#b4451a;
      --card:#fafafa}
@media (prefers-color-scheme:dark){:root{--bg:#15161a;--fg:#e8e8e8;--mut:#9a9a9a;
      --line:#2c2e35;--acc:#7aa2f7;--warn:#e0863a;--card:#1c1e24}}
*{box-sizing:border-box}
body{margin:0;font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
     background:var(--bg);color:var(--fg)}
#wrap{max-width:860px;margin:0 auto;padding:18px 20px 140px}
h1{font-size:15px;font-weight:600;margin:0 0 2px}
.sub{color:var(--mut);font-size:12.5px;margin-bottom:14px}
#bar{height:3px;background:var(--line);border-radius:2px;margin:10px 0 16px}
#bar>div{height:100%;background:var(--acc);border-radius:2px;transition:width .2s}
#surface{background:var(--card);border:1px solid var(--line);border-radius:8px;
   padding:16px;margin-bottom:8px;font-size:21px;font-weight:600}
#surface input{width:100%;font:inherit;background:transparent;color:var(--fg);
   border:0;outline:0}
.hint{font-size:11.5px;color:var(--mut);margin:0 0 12px}
#prov{font-size:12.5px;color:var(--mut);margin:0 0 10px;padding-left:2px}
#prov b{color:var(--acc)}
#prov .line{font-style:italic}
input.txt{width:100%;padding:8px 11px;font:13.5px inherit;background:var(--bg);
   color:var(--fg);border:1px solid var(--line);border-radius:6px;margin-bottom:8px}
ul{list-style:none;margin:6px 0 0;padding:0;max-height:250px;overflow:auto;
   border:1px solid var(--line);border-radius:6px}
li{padding:6px 11px;cursor:pointer;display:flex;gap:8px;align-items:baseline}
li.on{background:var(--acc);color:#fff}
li.on .cat,li.on .cond{color:#dbe6ff}
.cat{font-size:11px;color:var(--mut);min-width:150px}
.cond{font-size:11px;color:var(--mut);flex:1;overflow:hidden;text-overflow:ellipsis;
      white-space:nowrap}
.row{display:flex;gap:8px;margin:10px 0}
.row button{flex:1;padding:8px;font:13px inherit;cursor:pointer;background:var(--bg);
  color:var(--fg);border:1px solid var(--line);border-radius:6px}
.row button.on{background:var(--warn);color:#fff;border-color:var(--warn)}
#foot{position:fixed;bottom:0;left:0;right:0;background:var(--bg);
      border-top:1px solid var(--line);padding:9px 20px;display:flex;gap:12px;
      align-items:center;font-size:12.5px}
#foot .grow{flex:1;color:var(--mut)}
#foot button{padding:6px 13px;font:12.5px inherit;cursor:pointer;background:var(--bg);
  color:var(--fg);border:1px solid var(--line);border-radius:6px}
kbd{font:11px ui-monospace,monospace;background:var(--line);padding:1px 4px;
    border-radius:3px}
#done{padding:14px;background:var(--card);border:1px solid var(--line);
  border-radius:8px;white-space:pre-wrap;font:12px ui-monospace,monospace;
  display:none;max-height:320px;overflow:auto}
</style>
<div id=wrap>
  <h1>Leaf–surface curation</h1>
  <div class=sub><b>Which goal is this a way of naming?</b> Edit the phrase if it is
    close but wrong. Verbs and notes are optional — leave them empty unless you
    happen to have one.</div>
  <div id=bar><div></div></div>
  <div id=surface><input id=surftext autocomplete=off></div>
  <div id=prov></div>
  <div class=hint>Type to filter · <kbd>↑↓</kbd> move · <kbd>enter</kbd> confirm ·
    <kbd>1</kbd> not a surface <kbd>2</kbd> ambiguous <kbd>3</kbd> needs context ·
    <kbd>tab</kbd> verbs · <kbd>[</kbd> <kbd>]</kbd> prev/next</div>
  <input id=filter class=txt placeholder="filter leaves…" autocomplete=off>
  <ul id=list></ul>
  <input id=verbs class=txt placeholder="candidate verbs, comma separated (optional)">
  <input id=note class=txt placeholder="note — I'll transform it (optional)">
  <div class=row>
    <button data-v="not a surface">1 · not a surface</button>
    <button data-v="ambiguous">2 · ambiguous, needs a minimal pair</button>
    <button data-v="needs context">3 · only resolvable from context</button>
  </div>
  <div id=done></div>
</div>
<div id=foot>
  <button id=prev>[ prev</button><button id=next>next ]</button>
  <button id=add>+ add surface</button>
  <span class=grow id=status></span>
  <button id=exp>Export</button><button id=dl>Download</button>
</div>
<script>
const ITEMS = __ITEMS__, LEAVES = __LEAVES__, CAT = __CAT__, COND = __COND__;
const KEY = "surface-curation/v1";
let st = JSON.parse(localStorage.getItem(KEY) || "{}");
let items = st._items || ITEMS;
let cur = st._cur || 0, sel = 0, filt = "";
const $ = s => document.querySelector(s);
const save = () => { st._cur = cur; st._items = items;
                     localStorage.setItem(KEY, JSON.stringify(st)); };
const rec = i => st[i] || (st[i] = {});

const shown = () => { const f = filt.toLowerCase().trim();
  return f ? LEAVES.filter(l => f.split(/\\s+/).every(t => l.toLowerCase().includes(t)))
           : LEAVES; };

function draw() {
  const it = items[cur], r = rec(cur);
  $("#prov").innerHTML = `you labelled this line <b>${it.prefill}</b>` +
    ` · seen ${it.n}&times;<br><span class=line>&ldquo;${
      (it.line||"").replace(/</g,"&lt;")}&rdquo;</span>`;
  $("#surftext").value = r.surface != null ? r.surface : it.surface;
  $("#verbs").value = r.verbs || "";
  $("#note").value = r.note || "";
  const ls = shown(); if (sel >= ls.length) sel = 0;
  $("#list").innerHTML = ls.map((l, i) =>
    `<li class="${i === sel ? "on" : ""}" data-l="${l}"><span>${l}</span>
       <span class=cat>${CAT[l]}</span>
       <span class=cond>${(COND[l]||"").replace(/</g,"&lt;")}</span></li>`).join("");
  $("#list").querySelectorAll("li").forEach(li =>
    li.onclick = () => assign(li.dataset.l));
  document.querySelectorAll(".row button").forEach(b =>
    b.className = (r.leaf === b.dataset.v ? "on" : ""));
  const n = items.filter((_, i) => st[i] && st[i].leaf).length;
  $("#bar>div").style.width = (100 * n / items.length) + "%";
  $("#status").textContent = `${cur+1} / ${items.length} · ${n} assigned`
    + (r.leaf ? ` · ${r.leaf}` : "");
  const li = $("#list").querySelector("li.on"); if (li) li.scrollIntoView({block:"nearest"});
}

function capture() {
  const r = rec(cur);
  r.surface = $("#surftext").value.trim();
  r.verbs = $("#verbs").value.trim();
  r.note = $("#note").value.trim();
}
function assign(v) {
  capture(); rec(cur).leaf = v; save();
  const nxt = items.findIndex((_, i) => i > cur && !(st[i] && st[i].leaf));
  cur = nxt === -1 ? Math.min(cur + 1, items.length - 1) : nxt;
  filt = ""; $("#filter").value = ""; sel = 0; draw();
}
$("#filter").addEventListener("input", e => { filt = e.target.value; sel = 0; draw(); });
document.querySelectorAll(".row button").forEach(b => b.onclick = () => assign(b.dataset.v));
$("#prev").onclick = () => { capture(); save(); cur = Math.max(0, cur-1); draw(); };
$("#next").onclick = () => { capture(); save(); cur = Math.min(items.length-1, cur+1); draw(); };
$("#add").onclick = () => {
  capture(); const s = prompt("new surface phrase"); if (!s) return;
  items.splice(cur + 1, 0, { id: items.length, surface: s });
  save(); cur = cur + 1; draw();
};
addEventListener("keydown", e => {
  const typing = ["surftext","verbs","note"].includes(document.activeElement.id);
  if (e.key === "Tab") { $("#verbs").focus(); e.preventDefault(); return; }
  if (typing && e.key !== "Enter") return;
  if (e.key === "Enter") {
    // With no filter typed, Enter CONFIRMS the coder's own prior label. Only once
    // they start filtering does it mean "pick the highlighted leaf".
    const ls = shown();
    assign(filt ? (ls[sel] || items[cur].prefill) : items[cur].prefill);
    e.preventDefault(); }
  else if (e.key === "ArrowDown") { sel++; draw(); e.preventDefault(); }
  else if (e.key === "ArrowUp") { sel = Math.max(0, sel-1); draw(); e.preventDefault(); }
  else if (!filt && "123".includes(e.key)) {
    assign(["not a surface","ambiguous","needs context"][+e.key - 1]); e.preventDefault();
  } else if (!filt && e.key === "[") { $("#prev").click(); }
  else if (!filt && e.key === "]") { $("#next").click(); }
});
const payload = () => { capture(); save(); return JSON.stringify({
  tool: "leaf-surface curation", key: KEY, n: items.length,
  pairs: items.map((it, i) => ({ surface: (st[i]||{}).surface || it.surface,
     leaf: (st[i]||{}).leaf || null, verbs: (st[i]||{}).verbs || "",
     note: (st[i]||{}).note || "", seeded: it.surface,
     prefill: it.prefill, source_line: it.line, attested: it.n,
     changed: !!((st[i]||{}).leaf) && (st[i]||{}).leaf !== it.prefill }))
}, null, 1); };
$("#exp").onclick = () => { const p = payload(); navigator.clipboard?.writeText(p);
  $("#done").style.display = "block";
  $("#done").textContent = "copied to clipboard — also shown here:\\n\\n" + p; };
$("#dl").onclick = () => { const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([payload()], {type:"application/json"}));
  a.download = "surfaces.json"; a.click(); };
$("#filter").focus(); draw();
</script>
"""

out = (HTML.replace("__ITEMS__", json.dumps(items))
           .replace("__LEAVES__", json.dumps(LEAVES))
           .replace("__CAT__", json.dumps(CATEGORY))
           .replace("__COND__", json.dumps(COND)))
(LOCAL / "surface-review.html").write_text(out)
from collections import Counter as _C
_by = _C(i["prefill"] for i in items)
print(f"wrote local/surface-review.html  ({len(items)} candidate pairs from "
      f"{len(_by)} leaves)")
print("  surfaces are extracted from the 367 units already labelled with a leaf;")
print("  the prefilled leaf is the coder's own, so ENTER confirms and only a")
print("  correction costs keystrokes.")
print(f"  localStorage key: surface-curation/v1\n")
for l, n in _by.most_common(8):
    print(f"    {l:42}{n:>4}")
