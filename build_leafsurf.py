#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Per-leaf surface review: a short list, each phrase shown inside a line.

Three interfaces got this wrong before, each in a different way, and this one is the
correction of all three:

  · one-phrase-at-a-time with a prefilled leaf — circular for the real phrases,
    pure noise-rejection for my extractor's mistakes
  · a 271-chip pool per leaf — the right shape, but a wall
  · a bare-phrase picker — undecidable, because "the audio" out of context is not
    a question anyone can answer

So: **one leaf per screen, only the candidates plausible for that leaf, and every
phrase shown inside an utterance.** Attested lines come from the corpus; where a
phrase was never said, the line is illustrative and labelled as such — a made-up
line is fine for judging a phrase and misleading if mistaken for data.

Pre-selected = my call, free to drop. Unselected = my open question, one key to
resolve. A phrase that plausibly belongs to more than one leaf appears on BOTH
screens, so selecting it twice is how a confusable pair gets recorded.

    uv run build_leafsurf.py
    open local/leaf-surfaces.html      # then Export -> local/surfaces.json
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent
LOCAL = ROOT / "local"
LOCAL.mkdir(exist_ok=True)

CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
COND = {l["name"]: l["condition"] for l in CB["leaves"]}
CATEGORY = {l["name"]: l["category"] for l in CB["leaves"]}
ORDER = sorted(COND, key=lambda l: (CATEGORY[l], l))

subprocess.run(["python3", str(ROOT / "surfaces_draft.py"), "--json"],
               capture_output=True, text=True, cwd=ROOT)
DRAFT = json.loads((LOCAL / "surfaces-draft.json").read_text())

# One illustrative frame per leaf: enough to show what asking with this phrase would
# sound like. Not grammar — the grammar lives in generate.py — just context.
FRAME = {
 "adjust volume": "can you turn {s} up a bit",
 "adjust brightness (adjust device setting)": "{s} is too dark, sort it out",
 "adjust device setting": "can you change {s}",
 "subtitles setting (player state edit)": "put {s} on",
 "timeline nav": "go back to {s}",
 "player info": "what's {s} right now",
 "meta nav": "take me to {s}",
 "cross-device nav": "switch over to {s}",
 "external mutation": "can you do something about {s}",
 "scheduled external mutation": "get {s} sorted when this finishes",
 "scheduled player mutation": "set {s} for when this ends",
 "scheduled player/meta nav": "when this ends, go to {s}",
 "content discovery": "what's on {s}",
 "actor identification": "who plays {s}",
 "immediate factual query": "who's {s}",
 "story factual query": "what happened with {s}",
 "film level factual query": "what's {s} on this",
 "out-of-film factual query": "tell me about {s}",
 "recap or explanation": "remind me {s}",
 "rumi capabilities query": "can you tell me {s}",
 "embodiment/perception query": "I was wondering {s}",
 "invitation to perception": "did you catch {s}",
 "viewpoint query": "what's {s} on this",
 "shut up": "stop {s} for a minute",
 "don't mutate tv": "no {s} while this is on",
}

# ── attested lines, so a real utterance beats an invented one ──────────────
DET = r"(?:the|a|an|this|that|these|those|my|your|his|her|its|their)"


def attested():
    merged = json.loads(subprocess.run(
        ["python3", str(ROOT / "consolidate.py"), "--labels"],
        capture_output=True, text=True, cwd=ROOT).stdout)["labels"]
    base = json.loads((ROOT / "revisions/v1-open-coding/labels.json").read_text())
    lines = {u["id"]: u["lines"] for u in base["units"]}
    out = defaultdict(dict)
    for uid, rec in merged.items():
        if rec.get("status") != "goal" or not rec.get("goals"):
            continue
        text = (lines.get(uid) or [""])[-1]
        for m in re.finditer(rf"\b{DET}\s+(?:[a-z']+\s+){{0,2}}[a-z']+\b", text, re.I):
            p = " ".join(m.group(0).split()).lower()
            if len(p.split()) > 3:
                continue
            for leaf in rec["goals"]:
                out[leaf].setdefault(p, text)
    return out


ATT = attested()

# ── narrow, per leaf ───────────────────────────────────────────────────────
OPEN_BY_LEAF = defaultdict(list)
for o in DRAFT["open"]:
    for c in o["candidates"]:
        OPEN_BY_LEAF[c].append(o)

SCREENS = []
for leaf in ORDER:
    rows, seen = [], set()

    def add(surface, state, why=""):
        if surface in seen:
            return
        seen.add(surface)
        line = ATT.get(leaf, {}).get(surface)
        rows.append({"s": surface, "state": state, "why": why,
                     "line": line or FRAME.get(leaf, "{s}").format(s=surface),
                     "real": bool(line)})

    for s in DRAFT["assigned"].get(leaf, []):
        add(s, "on")
    for o in OPEN_BY_LEAF.get(leaf, []):
        other = [c for c in o["candidates"] if c != leaf]
        add(o["surface"], "ask",
            f"vs {', '.join(other)}" if other else o["why"])
    for s in sorted(ATT.get(leaf, {})):
        add(s, "ask", "from your labels, unfiltered")
    SCREENS.append({"leaf": leaf, "cat": CATEGORY[leaf], "cond": COND[leaf],
                    "rows": rows})

HTML = """<meta charset="utf-8">
<title>Leaf surfaces</title>
<style>
:root{--bg:#fff;--fg:#111;--mut:#666;--line:#e3e3e3;--acc:#1a5fb4;--ok:#1a7f4b;
      --warn:#b4451a;--card:#fafafa}
@media (prefers-color-scheme:dark){:root{--bg:#15161a;--fg:#e8e8e8;--mut:#9a9a9a;
      --line:#2c2e35;--acc:#7aa2f7;--ok:#4ec98a;--warn:#e0863a;--card:#1c1e24}}
*{box-sizing:border-box}
body{margin:0;font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
     background:var(--bg);color:var(--fg)}
#wrap{max-width:860px;margin:0 auto;padding:16px 20px 120px}
h1{font-size:13px;font-weight:600;margin:0;color:var(--mut)}
#bar{height:3px;background:var(--line);border-radius:2px;margin:10px 0 14px}
#bar>div{height:100%;background:var(--acc);border-radius:2px;transition:width .2s}
#head{background:var(--card);border:1px solid var(--line);border-radius:8px;
      padding:12px 15px;margin-bottom:12px}
#leaf{font-size:20px;font-weight:650}
#cat{font-size:11.5px;color:var(--acc)}
#cond{font-size:13px;color:var(--mut);font-style:italic;margin-top:5px}
.r{display:flex;gap:11px;align-items:baseline;padding:7px 11px;border-radius:7px;
   border:1px solid transparent;cursor:pointer}
.r:hover{background:var(--card)}
.r.cur{border-color:var(--acc);background:var(--card)}
.box{font:13px ui-monospace,monospace;color:var(--mut);width:15px}
.r.on .box{color:var(--ok)}
.txt{flex:1}
.ph{font-weight:640}
.r.on .ph{color:var(--ok)}
.ln{font-size:12.5px;color:var(--mut)}
.ln.illus{opacity:.72}
.tag{font-size:10px;letter-spacing:.04em;text-transform:uppercase;color:var(--warn)}
h2{font-size:11.5px;font-weight:600;color:var(--mut);margin:15px 0 4px;
   text-transform:uppercase;letter-spacing:.05em}
#add{width:100%;padding:8px 11px;font:13.5px inherit;background:var(--bg);
  color:var(--fg);border:1px dashed var(--line);border-radius:6px;margin-top:12px}
#foot{position:fixed;bottom:0;left:0;right:0;background:var(--bg);
  border-top:1px solid var(--line);padding:9px 20px;display:flex;gap:10px;
  align-items:center;font-size:12.5px}
#foot .grow{flex:1;color:var(--mut)}
#foot button{padding:6px 12px;font:12.5px inherit;cursor:pointer;background:var(--bg);
  color:var(--fg);border:1px solid var(--line);border-radius:6px}
kbd{font:11px ui-monospace,monospace;background:var(--line);padding:1px 4px;
    border-radius:3px}
#done{margin-top:14px;padding:13px;background:var(--card);border:1px solid var(--line);
  border-radius:8px;white-space:pre-wrap;font:12px ui-monospace,monospace;
  display:none;max-height:300px;overflow:auto}
</style>
<div id=wrap>
  <h1>Which of these could name the thing this goal is about?
    <span style="font-weight:400">·
    <kbd>j</kbd><kbd>k</kbd> move · <kbd>space</kbd> toggle ·
    <kbd>]</kbd><kbd>[</kbd> goal · <kbd>a</kbd> add · <kbd>e</kbd> export</span></h1>
  <div id=bar><div></div></div>
  <div id=head><div id=leaf></div><div id=cat></div><div id=cond></div></div>
  <div id=rows></div>
  <input id=add placeholder="a · add a phrasing this list is missing" autocomplete=off>
  <div id=done></div>
</div>
<div id=foot>
  <button id=prev>[ prev</button><button id=next>next ]</button>
  <span class=grow id=status></span>
  <button id=exp>Export</button><button id=dl>Download</button>
</div>
<script>
const S=__SCREENS__, KEY="leaf-surfaces/v1";
let st=JSON.parse(localStorage.getItem(KEY)||"{}");
let li=st._li||0, ri=0;
const $=s=>document.querySelector(s);
const save=()=>{st._li=li; localStorage.setItem(KEY,JSON.stringify(st));};
function scr(){ const k=S[li].leaf;
  if(!st[k]) st[k]={on:S[li].rows.filter(r=>r.state==="on").map(r=>r.s),
                    extra:[], seen:false};
  return st[k]; }
function allRows(){ const s=scr();
  return S[li].rows.concat(s.extra.map(x=>({s:x, state:"on", why:"you added it",
    line:x, real:false, added:true}))); }

function draw(){
  const sc=S[li], s=scr(), rows=allRows(), on=new Set(s.on);
  $("#leaf").textContent=sc.leaf; $("#cat").textContent=sc.cat;
  $("#cond").textContent=sc.cond;
  if(ri>=rows.length) ri=Math.max(0,rows.length-1);
  $("#rows").innerHTML=rows.map((r,i)=>
    `<div class="r${on.has(r.s)?" on":""}${i===ri?" cur":""}" data-i="${i}">
       <span class=box>${on.has(r.s)?"■":"□"}</span>
       <span class=txt><span class=ph>${r.s}</span>
         ${r.why?`<span class=tag> ${r.why}</span>`:""}
         <div class="ln${r.real?"":" illus"}">${r.real?"":"e.g. "}&ldquo;${
           r.line.replace(/</g,"&lt;")}&rdquo;</div></span></div>`).join("");
  document.querySelectorAll(".r").forEach(el=>el.onclick=()=>{ri=+el.dataset.i;tog();});
  const done=S.filter(x=>st[x.leaf]&&st[x.leaf].seen).length;
  $("#bar>div").style.width=(100*done/S.length)+"%";
  $("#status").textContent=`${li+1}/${S.length} goals · ${done} done · ${
    s.on.length}/${rows.length} selected`;
  const cur=$(".r.cur"); if(cur) cur.scrollIntoView({block:"nearest"});
}
function tog(){ const s=scr(), r=allRows()[ri]; if(!r) return;
  const i=s.on.indexOf(r.s); if(i<0) s.on.push(r.s); else s.on.splice(i,1);
  s.seen=true; save(); draw(); }
function go(d){ scr().seen=true; li=Math.max(0,Math.min(S.length-1,li+d)); ri=0;
  save(); draw(); }
$("#prev").onclick=()=>go(-1); $("#next").onclick=()=>go(1);
$("#add").addEventListener("keydown",e=>{
  if(e.key!=="Enter") { e.stopPropagation(); return; }
  const v=e.target.value.trim().toLowerCase(); if(!v) return;
  const s=scr(); s.extra.push(v); s.on.push(v); s.seen=true;
  e.target.value=""; e.target.blur(); save(); draw(); });
addEventListener("keydown",e=>{
  if(document.activeElement===$("#add")) return;
  if(e.key==="j"||e.key==="ArrowDown"){ ri=Math.min(allRows().length-1,ri+1); draw(); }
  else if(e.key==="k"||e.key==="ArrowUp"){ ri=Math.max(0,ri-1); draw(); }
  else if(e.key===" "||e.key==="Enter"){ tog(); }
  else if(e.key==="]"){ go(1); } else if(e.key==="["){ go(-1); }
  else if(e.key==="a"){ $("#add").focus(); }
  else if(e.key==="e"){ $("#exp").click(); }
  else return;
  e.preventDefault();
});
const payload=()=>{save(); const out={};
  S.forEach(sc=>{ const s=st[sc.leaf]; if(s) out[sc.leaf]={
    surfaces:s.on, added:s.extra, seen:!!s.seen,
    dropped:sc.rows.filter(r=>r.state==="on"&&!s.on.includes(r.s)).map(r=>r.s)};});
  const multi={}; const all={};
  Object.entries(out).forEach(([l,v])=>v.surfaces.forEach(p=>
    (all[p]=all[p]||[]).push(l)));
  Object.entries(all).forEach(([p,ls])=>{ if(ls.length>1) multi[p]=ls; });
  return JSON.stringify({tool:"leaf surfaces",key:KEY,leaves:out,
    confusable:multi},null,1);};
$("#exp").onclick=()=>{const p=payload(); navigator.clipboard?.writeText(p);
  $("#done").style.display="block";
  $("#done").textContent="copied to clipboard — also below:\\n\\n"+p;};
$("#dl").onclick=()=>{const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob([payload()],{type:"application/json"}));
  a.download="surfaces.json"; a.click();};
draw();
</script>
"""

(LOCAL / "leaf-surfaces.html").write_text(
    HTML.replace("__SCREENS__", json.dumps(SCREENS)))
sizes = [len(s["rows"]) for s in SCREENS]
print(f"wrote local/leaf-surfaces.html  ({len(SCREENS)} goals)")
print(f"  rows per goal: min {min(sizes)}  median "
      f"{sorted(sizes)[len(sizes)//2]}  max {max(sizes)}  (was 271 for every goal)")
print(f"  attested lines: {sum(1 for s in SCREENS for r in s['rows'] if r['real'])}"
      f" of {sum(sizes)} rows show a real corpus utterance; the rest are illustrative")
print("  j/k move · space toggle · ] [ goal · a add · e export")
