#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Leaf-wise surface sort: I supply the pool, the coder decides membership.

Same move as the axial card sort that produced the five categories (instrument I2)
— generate liberally, then have a human rule on grouping — but one level down: the
units are ways of NAMING a thing rather than goal classes.

Why this shape and not the last one. The previous tool asked "does this phrase
belong to this leaf?", one phrase at a time, with the leaf prefilled from the
coder's own label. That was circular for the ~105 real phrases (the leaf came from
their label in the first place) and pure noise-rejection for the ~91 my extractor
got wrong. Neither produced a surface we did not already have. What a grammar needs
is COVERAGE — the phrasings a corpus of 505 synthetic units never happened to
contain — and coverage can only be elicited, not mined.

Two properties worth keeping:

  · **Multi-membership is meaningful.** A surface selected under two leaves is a
    confusable pair, and confusable pairs are exactly the minimal pairs that make a
    routing benchmark measure boundaries instead of centres. The tool does not
    prevent it; it counts it.
  · **Mined phrases are scaffolding, not questions.** Surfaces already attested for
    a leaf in the coder's labels start pre-selected. Those cost nothing to keep and
    are free to remove, so the effort goes to what is missing.

Authoring, not measurement — no accuracy is computable against it
(`catalogue/instruments.md`).

    uv run build_sort.py
    open local/surface-sort.html      # sort, then Export -> local/surfaces.json
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
LOCAL = ROOT / "local"
LOCAL.mkdir(exist_ok=True)

CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
LEAVES = [l["name"] for l in CB["leaves"]]
CATEGORY = {l["name"]: l["category"] for l in CB["leaves"]}
COND = {l["name"]: l["condition"] for l in CB["leaves"]}
ORDER = sorted(LEAVES, key=lambda l: (CATEGORY[l], l))

# ── the pool ───────────────────────────────────────────────────────────────
# Generated broadly and on purpose. A pool that only contains phrases I think are
# right reproduces my taxonomy of surfaces; the value is in the ones I got wrong
# being visibly available to put somewhere else, or nowhere.
POOL = """
the volume · the sound · the audio · the loudness · the noise · the levels
the brightness · the screen · the picture · the display · the backlight · the contrast
the subtitles · the subs · the captions · the closed captions · the CC
the audio description · the described audio · the narration
the dub · the audio track · the language · the original language · the english track
the speed · the playback speed · the frame rate
the sleep timer · the timer · the auto-play · the next episode countdown
the aspect · the black bars · the zoom · the picture size · HDR · the colour
the timeline · the scrubber · the position · where we are · how far in we are
how much is left · the runtime left · the last bit · the last thing they said
the beginning · the start · this scene · the previous scene · the next scene
that scene · the credits · the end credits · the intro · the recap
the opening · the title sequence · chapter two · the ad break · the bit before the ads
the part where they meet · the part I missed · the bit you just skipped
the synopsis · the description · the details · the info page · the about page
the blurb · the summary · search · the search screen · the search bar
home · the main menu · the home screen · my list · the watchlist · continue watching
the episode list · the season · the other episodes · the next episode
settings · the settings menu · the audio settings · the subtitle settings
the other app · the other streamer · Netflix · iPlayer · the app
the Xbox · the console · the PlayStation · the cable box · the DVD player
HDMI 2 · the other input · the source · the TV itself
the bedroom TV · my phone · the tablet · the kitchen speaker · the soundbar
the lights · the lamp · the overhead · the big light · the side light
the blinds · the curtains · the shades · the heating · the aircon · the fan
the temperature · the front door · the doorbell
the man in the grey coat · that guy · the woman at the bar · her · him
that one · the actor · the actress · the character · the guy who just spoke
the one in the hat · the villain · the main guy · the one who died
the plot · the story · the story so far · what just happened · what I missed
why she did that · what that meant · the twist · the ending
what this is about · what it's about · the point of it
the director · the release date · the year · the budget · the box office
the cast · the crew · the runtime · the rating · the certificate · the soundtrack
the reviews · the sequel · the book it's based on · the real story behind it
his other films · her other films · where else I've seen her · the show she was in
what you can do · what you're able to do · your features
whether you can hear me · whether you're watching · whether you saw that
what you think · your opinion · what you noticed · what you reckon
talking · interrupting · the noise you make · saying anything
changing things · touching the settings · doing anything
"""
CANDIDATES = sorted({p.strip() for line in POOL.strip().splitlines()
                     for p in line.split("·") if p.strip()})

# ── free scaffolding: what the coder's own labels already attest ───────────
DET = r"(?:the|a|an|this|that|these|those|my|your|his|her|its|their)"
STOP = {"is", "was", "that", "means", "say", "said", "god", "mean", "get", "go",
        "just", "even", "really", "one", "other", "thing", "up", "down", "again",
        "fine", "forever", "bigger", "hurt", "figure", "talking"}


def mined():
    merged = json.loads(subprocess.run(
        ["python3", str(ROOT / "consolidate.py"), "--labels"],
        capture_output=True, text=True, cwd=ROOT).stdout)["labels"]
    base = json.loads((ROOT / "revisions/v1-open-coding/labels.json").read_text())
    lines = {u["id"]: u["lines"] for u in base["units"]}
    out = {}
    for uid, rec in merged.items():
        if rec.get("status") != "goal" or not rec.get("goals"):
            continue
        text = (lines.get(uid) or [""])[-1]
        for m in re.finditer(rf"\b{DET}\s+(?:[a-z']+\s+){{0,2}}[a-z']+\b", text, re.I):
            p = " ".join(m.group(0).split()).lower()
            w = p.split()
            if len(w) > 3 or set(w[1:]) & STOP:
                continue
            for leaf in rec["goals"]:
                out.setdefault(leaf, set()).add(p)
    return {k: sorted(v) for k, v in out.items()}


MINED = mined()
for v in MINED.values():
    CANDIDATES = sorted(set(CANDIDATES) | set(v))

HTML = """<meta charset="utf-8">
<title>Surface sort</title>
<style>
:root{--bg:#fff;--fg:#111;--mut:#666;--line:#e3e3e3;--acc:#1a5fb4;--ok:#1a7f4b;
      --card:#fafafa}
@media (prefers-color-scheme:dark){:root{--bg:#15161a;--fg:#e8e8e8;--mut:#9a9a9a;
      --line:#2c2e35;--acc:#7aa2f7;--ok:#4ec98a;--card:#1c1e24}}
*{box-sizing:border-box}
body{margin:0;font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
     background:var(--bg);color:var(--fg)}
#wrap{max-width:1000px;margin:0 auto;padding:16px 20px 130px}
h1{font-size:15px;font-weight:600;margin:0 0 2px}
.sub{color:var(--mut);font-size:12.5px;margin-bottom:12px}
#head{background:var(--card);border:1px solid var(--line);border-radius:8px;
      padding:13px 16px;margin-bottom:10px}
#leaf{font-size:20px;font-weight:600}
#cat{font-size:12px;color:var(--acc);margin-top:2px}
#cond{font-size:13px;color:var(--mut);margin-top:6px;font-style:italic}
#bar{height:3px;background:var(--line);border-radius:2px;margin:8px 0 14px}
#bar>div{height:100%;background:var(--acc);border-radius:2px;transition:width .2s}
input.txt{width:100%;padding:9px 11px;font:14px inherit;background:var(--bg);
   color:var(--fg);border:1px solid var(--line);border-radius:6px;margin-bottom:10px}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chip{padding:4px 10px;border:1px solid var(--line);border-radius:14px;
      cursor:pointer;font-size:13.5px;user-select:none;background:var(--bg)}
.chip.on{background:var(--ok);border-color:var(--ok);color:#fff}
.chip.hi{outline:2px solid var(--acc);outline-offset:1px}
.chip .n{font-size:10px;opacity:.65;margin-left:5px}
h2{font-size:12px;font-weight:600;color:var(--mut);margin:16px 0 7px;
   text-transform:uppercase;letter-spacing:.05em}
#foot{position:fixed;bottom:0;left:0;right:0;background:var(--bg);
      border-top:1px solid var(--line);padding:9px 20px;display:flex;gap:10px;
      align-items:center;font-size:12.5px}
#foot .grow{flex:1;color:var(--mut)}
#foot button{padding:6px 12px;font:12.5px inherit;cursor:pointer;background:var(--bg);
  color:var(--fg);border:1px solid var(--line);border-radius:6px}
kbd{font:11px ui-monospace,monospace;background:var(--line);padding:1px 4px;
    border-radius:3px}
#done{margin-top:14px;padding:14px;background:var(--card);border:1px solid var(--line);
  border-radius:8px;white-space:pre-wrap;font:12px ui-monospace,monospace;
  display:none;max-height:320px;overflow:auto}
</style>
<div id=wrap>
  <h1>Surface sort</h1>
  <div class=sub>For this goal, <b>which of these could a person use to name the
    thing it is about?</b> Green = yes. Selecting the same surface under two goals
    is fine and useful — it marks a confusable pair.</div>
  <div id=bar><div></div></div>
  <div id=head>
    <div id=leaf></div><div id=cat></div><div id=cond></div>
  </div>
  <input id=filter class=txt placeholder="filter, or type a new surface and press enter to add…" autocomplete=off>
  <h2 id=selhead>selected</h2>
  <div class=chips id=sel></div>
  <h2>pool</h2>
  <div class=chips id=pool></div>
  <div id=done></div>
</div>
<div id=foot>
  <button id=prev>[ prev goal</button><button id=next>next goal ]</button>
  <span class=grow id=status></span>
  <button id=exp>Export</button><button id=dl>Download</button>
</div>
<script>
const LEAVES=__LEAVES__, CAT=__CAT__, COND=__COND__, POOL=__POOL__, MINED=__MINED__;
const KEY="surface-sort/v1";
let st=JSON.parse(localStorage.getItem(KEY)||"{}");
let pool=(st._pool||POOL).slice(), cur=st._cur||0, filt="", hi=0;
const $=s=>document.querySelector(s);
const save=()=>{st._cur=cur; st._pool=pool; localStorage.setItem(KEY,JSON.stringify(st));};
function selOf(leaf){
  if(!st[leaf]) st[leaf]={picked:(MINED[leaf]||[]).slice(), seen:false};
  return st[leaf];
}
const shown=()=>{const f=filt.toLowerCase().trim();
  return f?pool.filter(p=>p.toLowerCase().includes(f)):pool;};

function draw(){
  const leaf=LEAVES[cur], s=selOf(leaf);
  $("#leaf").textContent=leaf;
  $("#cat").textContent=CAT[leaf];
  $("#cond").textContent=COND[leaf];
  const picked=new Set(s.picked);
  $("#sel").innerHTML=s.picked.length
    ? s.picked.map(p=>`<span class="chip on" data-p="${p}">${p}</span>`).join("")
    : `<span style="color:var(--mut);font-size:13px">nothing yet — click below, or type a new one above</span>`;
  const ls=shown(); if(hi>=ls.length) hi=0;
  $("#pool").innerHTML=ls.map((p,i)=>{
    const n=LEAVES.filter(l=>st[l]&&st[l].picked.includes(p)).length;
    return `<span class="chip${picked.has(p)?" on":""}${i===hi?" hi":""}" data-p="${p}">${p}${
      n>1?`<span class=n>${n}</span>`:""}</span>`;}).join("");
  document.querySelectorAll(".chip").forEach(c=>c.onclick=()=>toggle(c.dataset.p));
  const done=LEAVES.filter(l=>st[l]&&st[l].seen).length;
  $("#bar>div").style.width=(100*done/LEAVES.length)+"%";
  $("#status").textContent=`${cur+1}/${LEAVES.length} · ${done} goals done · ${
    s.picked.length} selected · pool ${pool.length}`;
  $("#selhead").textContent=`selected (${s.picked.length})`;
}
function toggle(p){
  const s=selOf(LEAVES[cur]); const i=s.picked.indexOf(p);
  if(i<0) s.picked.push(p); else s.picked.splice(i,1);
  s.seen=true; save(); draw();
}
function go(d){ selOf(LEAVES[cur]).seen=true; cur=Math.max(0,Math.min(LEAVES.length-1,cur+d));
  filt=""; $("#filter").value=""; hi=0; save(); draw(); }
$("#prev").onclick=()=>go(-1); $("#next").onclick=()=>go(1);
$("#filter").addEventListener("input",e=>{filt=e.target.value;hi=0;draw();});
addEventListener("keydown",e=>{
  const inF=document.activeElement===$("#filter");
  if(e.key==="Enter"){
    const ls=shown();
    if(ls.length) toggle(ls[hi]);
    else if(filt.trim()){ const p=filt.trim().toLowerCase();
      pool.push(p); toggle(p); }        // a surface the pool lacked
    filt=""; $("#filter").value=""; hi=0; draw(); e.preventDefault();
  } else if(e.key==="ArrowRight"&&!inF){go(1);}
  else if(e.key==="ArrowLeft"&&!inF){go(-1);}
  else if(e.key==="ArrowDown"){hi++;draw();e.preventDefault();}
  else if(e.key==="ArrowUp"){hi=Math.max(0,hi-1);draw();e.preventDefault();}
});
const payload=()=>{save(); const out={};
  LEAVES.forEach(l=>{ if(st[l]) out[l]={picked:st[l].picked, seen:!!st[l].seen,
    mined:(MINED[l]||[]), added:st[l].picked.filter(p=>!POOL.includes(p))}; });
  const multi={};
  pool.forEach(p=>{const ls=LEAVES.filter(l=>st[l]&&st[l].picked.includes(p));
    if(ls.length>1) multi[p]=ls;});
  return JSON.stringify({tool:"surface sort", key:KEY, leaves:out,
    confusable:multi, pool_size:pool.length,
    new_surfaces:pool.filter(p=>!POOL.includes(p))},null,1);};
$("#exp").onclick=()=>{const p=payload(); navigator.clipboard?.writeText(p);
  $("#done").style.display="block";
  $("#done").textContent="copied to clipboard — also shown here:\\n\\n"+p;};
$("#dl").onclick=()=>{const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob([payload()],{type:"application/json"}));
  a.download="surfaces.json"; a.click();};
$("#filter").focus(); draw();
</script>
"""

out = (HTML.replace("__LEAVES__", json.dumps(ORDER))
           .replace("__CAT__", json.dumps(CATEGORY))
           .replace("__COND__", json.dumps(COND))
           .replace("__POOL__", json.dumps(CANDIDATES))
           .replace("__MINED__", json.dumps(MINED)))
(LOCAL / "surface-sort.html").write_text(out)

print(f"wrote local/surface-sort.html")
print(f"  pool          {len(CANDIDATES)} candidate surfaces")
print(f"  pre-selected  {sum(len(v) for v in MINED.values())} from your own labels, "
      f"across {len(MINED)} leaves")
print(f"  goals         {len(ORDER)}, one screen each")
print(f"  key           surface-sort/v1")
print("\n  A surface picked under two goals is counted as a confusable pair and "
      "exported\n  separately — that set is what minimal-pair generation runs on.")
