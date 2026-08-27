#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The 36 items I could not settle, as a one-keystroke picker.

I assigned 158 surfaces myself (`surfaces_draft.py`). These are the leftovers: each
one already carries the 2–3 leaves it could plausibly be, so the decision is a number
key, not a search through 25 options. No text field has focus, so every key is a
binding and nothing steals them.

    1 2 3     pick that candidate
    b         both / all candidates apply — this is a CONFUSABLE PAIR
    n         neither; it is not a surface for any of them
    s         skip, decide later
    [ ]       back / forward
    u         undo the last answer

`b` is not a cop-out. A surface that genuinely belongs to two leaves is the minimal
pair that makes a routing benchmark measure the boundary instead of the centre, so
it is a real answer with a downstream use.

    uv run build_picker.py
    open local/picker.html      # then Export -> local/picks.json
"""
from __future__ import annotations

import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
LOCAL = ROOT / "local"
LOCAL.mkdir(exist_ok=True)

# `--json` writes the file and prints only a confirmation line, so read the file.
subprocess.run(["python3", str(ROOT / "surfaces_draft.py"), "--json"],
               capture_output=True, text=True, cwd=ROOT)
draft = json.loads((LOCAL / "surfaces-draft.json").read_text())

CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
COND = {l["name"]: l["condition"] for l in CB["leaves"]}
ITEMS = [{**o, "conds": [COND.get(c, "") for c in o["candidates"]]}
         for o in draft["open"]]

HTML = """<meta charset="utf-8">
<title>Open surfaces</title>
<style>
:root{--bg:#fff;--fg:#111;--mut:#666;--line:#e3e3e3;--acc:#1a5fb4;--ok:#1a7f4b;
      --warn:#b4451a;--card:#fafafa}
@media (prefers-color-scheme:dark){:root{--bg:#15161a;--fg:#e8e8e8;--mut:#9a9a9a;
      --line:#2c2e35;--acc:#7aa2f7;--ok:#4ec98a;--warn:#e0863a;--card:#1c1e24}}
*{box-sizing:border-box}
body{margin:0;font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
     background:var(--bg);color:var(--fg)}
#wrap{max-width:780px;margin:0 auto;padding:22px 20px 120px}
h1{font-size:14px;font-weight:600;margin:0 0 2px;color:var(--mut)}
#bar{height:3px;background:var(--line);border-radius:2px;margin:12px 0 22px}
#bar>div{height:100%;background:var(--acc);border-radius:2px;transition:width .2s}
#kind{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--warn)}
#surf{font-size:32px;font-weight:650;margin:4px 0 6px}
#why{color:var(--mut);font-size:13.5px;margin-bottom:20px}
.opt{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;margin-bottom:8px;
  border:1px solid var(--line);border-radius:8px;cursor:pointer;background:var(--card)}
.opt:hover{border-color:var(--acc)}
.key{font:13px ui-monospace,monospace;background:var(--line);border-radius:5px;
  padding:2px 8px;min-width:26px;text-align:center}
.opt .nm{font-weight:600}
.opt .cd{font-size:12px;color:var(--mut);margin-top:2px}
.extra{display:flex;gap:8px;margin-top:14px}
.extra .opt{flex:1;background:var(--bg);margin:0}
#foot{position:fixed;bottom:0;left:0;right:0;background:var(--bg);
  border-top:1px solid var(--line);padding:9px 20px;display:flex;gap:10px;
  align-items:center;font-size:12.5px}
#foot .grow{flex:1;color:var(--mut)}
#foot button{padding:6px 12px;font:12.5px inherit;cursor:pointer;background:var(--bg);
  color:var(--fg);border:1px solid var(--line);border-radius:6px}
#done{margin-top:16px;padding:14px;background:var(--card);border:1px solid var(--line);
  border-radius:8px;white-space:pre-wrap;font:12px ui-monospace,monospace;
  display:none;max-height:320px;overflow:auto}
</style>
<div id=wrap>
  <h1>Open surfaces — the ones I could not settle</h1>
  <div id=bar><div></div></div>
  <div id=kind></div>
  <div id=surf></div>
  <div id=why></div>
  <div id=opts></div>
  <div class=extra>
    <div class=opt data-a=both><span class=key>b</span><span class=nm>both / all</span></div>
    <div class=opt data-a=neither><span class=key>n</span><span class=nm>neither</span></div>
    <div class=opt data-a=skip><span class=key>s</span><span class=nm>skip</span></div>
  </div>
  <div id=done></div>
</div>
<div id=foot>
  <button id=prev>[ prev</button><button id=next>next ]</button>
  <button id=undo>u undo</button>
  <span class=grow id=status></span>
  <button id=exp>Export</button><button id=dl>Download</button>
</div>
<script>
const ITEMS=__ITEMS__, KEY="surface-picker/v1";
let st=JSON.parse(localStorage.getItem(KEY)||"{}");
let cur=st._cur||0, last=null;
const $=s=>document.querySelector(s);
const save=()=>{st._cur=cur; localStorage.setItem(KEY,JSON.stringify(st));};

function draw(){
  const it=ITEMS[cur], a=st[cur];
  $("#kind").textContent=it.kind;
  $("#surf").textContent=`\\u201c${it.surface}\\u201d`;
  $("#why").textContent=it.why;
  $("#opts").innerHTML=it.candidates.map((c,i)=>
    `<div class=opt data-a="${c}" style="${a&&a.answer===c?'border-color:var(--ok)':''}">
       <span class=key>${i+1}</span>
       <span><span class=nm>${c}</span><div class=cd>${(it.conds[i]||'').replace(/</g,'&lt;')}</div></span>
     </div>`).join("") || `<div class=cd>no candidate — use n</div>`;
  document.querySelectorAll(".opt").forEach(o=>o.onclick=()=>answer(o.dataset.a));
  const n=ITEMS.filter((_,i)=>st[i]&&st[i].answer).length;
  $("#bar>div").style.width=(100*n/ITEMS.length)+"%";
  $("#status").textContent=`${cur+1}/${ITEMS.length} · ${n} answered`+
    (a&&a.answer?` · you said: ${a.answer}`:"");
}
function answer(v){
  last={i:cur, prev:st[cur]};
  st[cur]={answer:v}; save();
  const nxt=ITEMS.findIndex((_,i)=>i>cur&&!(st[i]&&st[i].answer));
  cur = nxt===-1 ? Math.min(cur+1,ITEMS.length-1) : nxt;
  save(); draw();
}
$("#prev").onclick=()=>{cur=Math.max(0,cur-1);save();draw();};
$("#next").onclick=()=>{cur=Math.min(ITEMS.length-1,cur+1);save();draw();};
$("#undo").onclick=()=>{ if(!last) return;
  if(last.prev) st[last.i]=last.prev; else delete st[last.i];
  cur=last.i; last=null; save(); draw(); };
addEventListener("keydown",e=>{
  const it=ITEMS[cur];
  if(e.key>="1"&&e.key<="9"){ const c=it.candidates[+e.key-1]; if(c) answer(c); }
  else if(e.key==="b"){ answer("both"); }
  else if(e.key==="n"){ answer("neither"); }
  else if(e.key==="s"){ answer("skip"); }
  else if(e.key==="["){ $("#prev").click(); }
  else if(e.key==="]"){ $("#next").click(); }
  else if(e.key==="u"){ $("#undo").click(); }
  else return;
  e.preventDefault();
});
const payload=()=>{save(); return JSON.stringify({tool:"open-surface picker",key:KEY,
  picks:ITEMS.map((it,i)=>({surface:it.surface, kind:it.kind,
    candidates:it.candidates, answer:(st[i]||{}).answer||null}))},null,1);};
$("#exp").onclick=()=>{const p=payload(); navigator.clipboard?.writeText(p);
  $("#done").style.display="block";
  $("#done").textContent="copied to clipboard — also shown here:\\n\\n"+p;};
$("#dl").onclick=()=>{const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob([payload()],{type:"application/json"}));
  a.download="picks.json"; a.click();};
draw();
</script>
"""

(LOCAL / "picker.html").write_text(HTML.replace("__ITEMS__", json.dumps(ITEMS)))
from collections import Counter
k = Counter(i["kind"] for i in ITEMS)
print(f"wrote local/picker.html  ({len(ITEMS)} items: "
      f"{', '.join(f'{n} {kind}' for kind, n in k.items())})")
print("  keys 1/2/3 pick · b both · n neither · s skip · [ ] nav · u undo")
print("  nothing has focus, so every keystroke is a binding")
