#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Build a BLIND router-review app over the generated fixture.

The point: if a human router cannot recover the label the generator built the case
from, then either the case is unnatural or the label is wrong. Both are defects, and
neither is visible from reading a labelled dump — which is why the labels have to go.

Blindness is structural, not cosmetic. The HTML payload contains NO labels, no
bindings, no group names, no mutation names, and cases are shuffled across groups.
The answer key is written to a separate file the app never loads, so there is nothing
to peek at in devtools.

    uv run build_review.py
    open local/router-review.html          # answer, then Export
    uv run score_review.py local/answers.json

Outputs (all gitignored — the seek cases carry AD-derived text):
    local/router-review.html
    local/fixture-key.json
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent
LOCAL = ROOT / "local"
SEED = 20260812

CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
LEAVES = sorted(l["name"] for l in CB["leaves"])
CATEGORY = {l["name"]: l["category"] for l in CB["leaves"]}
COND = {l["name"]: l["condition"] for l in CB["leaves"]}

fx = json.loads((LOCAL / "fixture.json").read_text())
cases = fx["cases"]
# One localStorage key per round, or a new round resumes on top of the last one's
# answers and the progress counter lies.
ROUND = fx["meta"].get("round", 1)
STORE = f"router-review/r{ROUND}"

rng = random.Random(SEED)
order = list(range(len(cases)))
rng.shuffle(order)

# What the reviewer sees: turns only. Nothing else.
public, key = [], []
for n, i in enumerate(order):
    c = cases[i]
    public.append({"id": n, "turns": c["context"] + [c["utterance"]]})
    key.append({"id": n, "src_id": c["id"], "group": c["group"],
                "expected": c["goal"], "binding": c["binding"],
                "mutations": c["provenance"]["mutations"],
                "transitions": c["provenance"]["transitions"],
                "diag": c.get("diag", {})})

(LOCAL / "fixture-key.json").write_text(json.dumps(
    {"meta": {"shuffle_seed": SEED, "n": len(key),
              "note": "The app never loads this. Score with score_review.py."},
     "key": key}, indent=1) + "\n")

# ── freeze a committable copy of the key ───────────────────────────────────
# A review is scorable only against the key of the fixture it was TAKEN on, and the
# generator keeps improving — which is the point of running reviews. Rounds 1 and 2
# were scored against keys that lived only in gitignored `local/`, and a later rebuild
# overwrote both, so their reported numbers can no longer be reproduced here. Freezing
# the key beside the answers is what stops that recurring.
#
# Three properties, each earned by a specific way this went wrong:
#   · numbered rounds only — the general `--fixture` has no round, and naming by round
#     alone let it freeze itself as "r1", producing a plausible key for a round it was
#     not the key of
#   · content-addressed — the digest is over (case, expected label), so a key built
#     from a different generator cannot occupy the same filename
#   · write-once — a frozen key that can be overwritten is not frozen
#
# `diag.query` carries audio-description-derived text and is dropped; everything else
# is labels, groups, bindings and timecodes.
if str(ROUND).isdigit():
    import hashlib
    import subprocess

    FROZEN = ROOT / "reviews" / "keys"
    FROZEN.mkdir(parents=True, exist_ok=True)

    frozen = [{**k, "diag": {a: b for a, b in (k.get("diag") or {}).items()
                             if a != "query"}}
              for k in key]
    digest = hashlib.sha256(
        json.dumps([(k["src_id"], k["expected"]) for k in key],
                   sort_keys=True).encode()).hexdigest()[:8]
    stamp = f"r{ROUND}-n{len(key)}-{digest}"
    dest = FROZEN / f"{stamp}.json"

    if dest.exists():
        print(f"  key reviews/keys/{stamp}.json already frozen — left untouched")
    else:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                                capture_output=True, text=True,
                                cwd=ROOT).stdout.strip() or "unknown"
        dest.write_text(json.dumps(
            {"meta": {"round": ROUND, "n": len(key), "shuffle_seed": SEED,
                      "generator_commit": commit,
                      "note": "Frozen at build time. AD-derived `diag.query` removed. "
                              "Score an answer file against THIS, never against a "
                              "regenerated key."},
             "key": frozen}, indent=1) + "\n")
        print(f"  froze reviews/keys/{stamp}.json  (generator {commit})")

HTML = """<meta charset="utf-8">
<title>Blind router review</title>
<style>
:root{--bg:#fff;--fg:#111;--mut:#666;--line:#e3e3e3;--acc:#1a5fb4;--warn:#b4451a;
      --card:#fafafa}
@media (prefers-color-scheme:dark){:root{--bg:#15161a;--fg:#e8e8e8;--mut:#9a9a9a;
      --line:#2c2e35;--acc:#7aa2f7;--warn:#e0863a;--card:#1c1e24}}
*{box-sizing:border-box}
body{margin:0;font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
     background:var(--bg);color:var(--fg)}
#wrap{max-width:820px;margin:0 auto;padding:18px 20px 120px}
h1{font-size:15px;font-weight:600;margin:0 0 2px}
.sub{color:var(--mut);font-size:12.5px;margin-bottom:14px}
#bar{height:3px;background:var(--line);border-radius:2px;margin:10px 0 18px}
#bar>div{height:100%;background:var(--acc);border-radius:2px;transition:width .2s}
#turns{background:var(--card);border:1px solid var(--line);border-radius:8px;
       padding:14px 16px;margin-bottom:6px}
.turn{padding:3px 0;color:var(--mut)}
.turn.last{color:var(--fg);font-weight:600;font-size:16.5px}
.hint{font-size:11.5px;color:var(--mut);margin:0 0 14px}
#filter{width:100%;padding:9px 11px;font:14px inherit;background:var(--bg);
        color:var(--fg);border:1px solid var(--line);border-radius:6px}
ul{list-style:none;margin:8px 0 0;padding:0;max-height:290px;overflow:auto;
   border:1px solid var(--line);border-radius:6px}
li{padding:6px 11px;cursor:pointer;display:flex;gap:8px;align-items:baseline}
li.on{background:var(--acc);color:#fff}
li.on .cat,li.on .cond{color:#dbe6ff}
.cat{font-size:11px;color:var(--mut);min-width:150px}
.cond{font-size:11px;color:var(--mut);flex:1;overflow:hidden;text-overflow:ellipsis;
      white-space:nowrap}
.esc{display:flex;gap:8px;margin:10px 0}
.esc button,#flag{flex:1;padding:8px;font:13px inherit;cursor:pointer;
  background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:6px}
#flag.on{background:var(--warn);color:#fff;border-color:var(--warn)}
#foot{position:fixed;bottom:0;left:0;right:0;background:var(--bg);
      border-top:1px solid var(--line);padding:9px 20px;display:flex;gap:12px;
      align-items:center;font-size:12.5px}
#foot .grow{flex:1;color:var(--mut)}
#foot button{padding:6px 13px;font:12.5px inherit;cursor:pointer;background:var(--bg);
  color:var(--fg);border:1px solid var(--line);border-radius:6px}
kbd{font:11px ui-monospace,monospace;background:var(--line);padding:1px 4px;
    border-radius:3px}
#done{padding:16px;background:var(--card);border:1px solid var(--line);
      border-radius:8px;white-space:pre-wrap;font:12px ui-monospace,monospace;
      display:none;max-height:340px;overflow:auto}
</style>
<div id=wrap>
  <h1>Blind router review</h1>
  <div class=sub>Read the lines. What is the speaker's goal at the end of the
    <b>last</b> line? Labels are not in this page.</div>
  <div id=bar><div></div></div>
  <div id=turns></div>
  <div class=hint>Type to filter · <kbd>↑↓</kbd> move · <kbd>enter</kbd> commit ·
    <kbd>1</kbd> no goal <kbd>2</kbd> can't tell <kbd>3</kbd> none fit ·
    <kbd>!</kbd> flag unnatural · <kbd>[</kbd> <kbd>]</kbd> prev/next</div>
  <input id=filter placeholder="filter leaves…" autocomplete=off>
  <ul id=list></ul>
  <div class=esc>
    <button data-v="no goal">1 · no goal</button>
    <button data-v="can't tell">2 · can't tell</button>
    <button data-v="none fit">3 · none fit</button>
    <button id=flag>! · sounds unnatural</button>
  </div>
  <div id=done></div>
</div>
<div id=foot>
  <button id=prev>[ prev</button><button id=next>next ]</button>
  <span class=grow id=status></span>
  <button id=exp>Export answers</button>
  <button id=dl>Download</button>
</div>
<script>
const CASES = __CASES__, LEAVES = __LEAVES__, CAT = __CAT__, COND = __COND__;
const KEY = "__STORE__";
let st = JSON.parse(localStorage.getItem(KEY) || "{}");
let cur = st._cur || 0, sel = 0, filt = "";
const $ = s => document.querySelector(s);
const save = () => { st._cur = cur; localStorage.setItem(KEY, JSON.stringify(st)); };
const rec = i => st[i] || (st[i] = {});

function shown() {
  const f = filt.toLowerCase().trim();
  if (!f) return LEAVES;
  return LEAVES.filter(l => f.split(/\\s+/).every(t => l.toLowerCase().includes(t)));
}

function draw() {
  const c = CASES[cur], r = rec(cur);
  $("#turns").innerHTML = c.turns.map((t, i) =>
    `<div class="turn${i === c.turns.length - 1 ? " last" : ""}">${
      i === c.turns.length - 1 ? "" : "· "}${t.replace(/</g, "&lt;")}</div>`).join("");
  const ls = shown();
  if (sel >= ls.length) sel = 0;
  $("#list").innerHTML = ls.map((l, i) =>
    `<li class="${i === sel ? "on" : ""}" data-l="${l}">
       <span>${l}</span><span class=cat>${CAT[l]}</span>
       <span class=cond>${(COND[l] || "").replace(/</g, "&lt;")}</span></li>`).join("");
  $("#list").querySelectorAll("li").forEach(li =>
    li.onclick = () => commit(li.dataset.l));
  $("#flag").className = r.unnatural ? "on" : "";
  const n = CASES.filter((_, i) => st[i] && st[i].answer).length;
  $("#bar>div").style.width = (100 * n / CASES.length) + "%";
  $("#status").textContent =
    `${cur + 1} / ${CASES.length} · ${n} answered` +
    (r.answer ? ` · you said: ${r.answer}` : "") +
    (r.unnatural ? " · flagged" : "");
  const li = $("#list").querySelector("li.on");
  if (li) li.scrollIntoView({ block: "nearest" });
}

function commit(v) {
  rec(cur).answer = v;
  save();
  const nxt = CASES.findIndex((_, i) => i > cur && !(st[i] && st[i].answer));
  cur = nxt === -1 ? Math.min(cur + 1, CASES.length - 1) : nxt;
  filt = ""; $("#filter").value = ""; sel = 0;
  draw();
}

$("#filter").addEventListener("input", e => { filt = e.target.value; sel = 0; draw(); });
document.querySelectorAll(".esc button[data-v]").forEach(b =>
  b.onclick = () => commit(b.dataset.v));
$("#flag").onclick = () => { const r = rec(cur); r.unnatural = !r.unnatural; save(); draw(); };
$("#prev").onclick = () => { cur = Math.max(0, cur - 1); draw(); };
$("#next").onclick = () => { cur = Math.min(CASES.length - 1, cur + 1); draw(); };

addEventListener("keydown", e => {
  const inFilter = document.activeElement === $("#filter");
  if (e.key === "Enter") { const ls = shown(); if (ls[sel]) commit(ls[sel]); e.preventDefault(); }
  else if (e.key === "ArrowDown") { sel++; draw(); e.preventDefault(); }
  else if (e.key === "ArrowUp") { sel = Math.max(0, sel - 1); draw(); e.preventDefault(); }
  else if (e.key === "!") { $("#flag").click(); e.preventDefault(); }
  else if (!inFilter || !filt) {
    if (e.key === "1") commit("no goal");
    else if (e.key === "2") commit("can't tell");
    else if (e.key === "3") commit("none fit");
    else if (e.key === "[") { $("#prev").click(); }
    else if (e.key === "]") { $("#next").click(); }
    else return;
    e.preventDefault();
  }
});

const payload = () => JSON.stringify({
  tool: "blind router review", key: KEY, n: CASES.length,
  answers: CASES.map((c, i) => ({ id: c.id, answer: (st[i] || {}).answer || null,
                                  unnatural: !!(st[i] || {}).unnatural }))
}, null, 1);

$("#exp").onclick = () => {
  const p = payload();
  navigator.clipboard?.writeText(p);
  $("#done").style.display = "block";
  $("#done").textContent = "copied to clipboard — also shown here:\\n\\n" + p;
};
$("#dl").onclick = () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([payload()], { type: "application/json" }));
  a.download = "answers.json"; a.click();
};
$("#filter").focus();
draw();
</script>
"""

out = (HTML.replace("__STORE__", STORE)
           .replace("__CASES__", json.dumps(public))
           .replace("__LEAVES__", json.dumps(LEAVES))
           .replace("__CAT__", json.dumps(CATEGORY))
           .replace("__COND__", json.dumps(COND)))
(LOCAL / "router-review.html").write_text(out)

assert "expected" not in out and "no goal\", \"binding" not in out
leaked = [k["expected"] for k in key if f'"{k["expected"]}"' in json.dumps(public)]
print(f"wrote local/router-review.html  ({len(out):,} bytes, {len(public)} cases)")
print(f"wrote local/fixture-key.json    (the app never loads it)")
print(f"  shuffled with seed {SEED}; payload carries turns only —"
      f" no labels, bindings, groups or mutation names")
print(f"  leaves offered: {len(LEAVES)} + no goal / can't tell / none fit")
print(f"  localStorage key: {STORE}  (round {ROUND} — no collision with earlier rounds)")
