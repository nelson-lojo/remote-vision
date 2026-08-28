#!/usr/bin/env python3
"""Step 3: a real router. Utterance + codebook -> goal + binding, one call per case.

Kept separate from `run_eval.py` on purpose: routing costs money, scoring does not.
This writes a decision file; the harness reads it. Re-score as often as you like
without paying again, and diff two routers against the same fixture.

The router is asked for TWO things, because the eval needs both and they fail
independently (evals.md): the leaf, and the binding that leaf's checker will read.
A router that picks the right leaf and mis-resolves "a minute" is a different defect
from one that picks the wrong leaf, and pooling them hides which.

One call per case, no batching — E13. Structural, not promptable.

  python3 router.py gpt-5.5-low
  PAR=8 python3 router.py gemini
  LIMIT=5 python3 router.py gpt-5.5-low          # smoke test

Writes local/routed/<name>.jsonl, resumable: rerun to fill only what is missing.
"""
import concurrent.futures, json, os, pathlib, re, sys, threading, time
import urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
ENV = {k.replace("export ", "").strip(): v.strip().strip("\"'")
       for k, v in (l.strip().split("=", 1)
                    for l in (ROOT / ".env").read_text().splitlines()
                    if "=" in l and not l.strip().startswith("#"))}

CB = json.loads((ROOT / "revisions/v5-codebook-lock/codebook.json").read_text())
SPEC = json.loads((ROOT / "local" / "evalspec.json").read_text()) \
    if (ROOT / "local" / "evalspec.json").exists() else None

# The binding shapes the checkers actually read. Given to the router verbatim,
# because a binding it invents a shape for is unusable even when the values are right.
SHAPES = """
For a goal that changes the TV or another device:
  {"surface": "player", "prop": "volume",         "want": "increase" | "decrease"}
  {"surface": "player", "prop": "subtitles",      "want": "<2-letter language code>" | "off"}
  {"surface": "player", "prop": "timecode_delta", "want": <seconds, negative = back>}
  {"surface": "player", "prop": "timecode",       "want": <absolute seconds>}
  {"surface": "external", "prop": "<blinds|lights>", "want": "<target state>"}

For a goal that returns information:
  {"asked_for": "<what was asked, in a few words>"}

For no goal at all, or if you cannot tell:
  {}
"""

LEAVES = "\n".join(f"- {l['name']}: {l['condition']}" for l in CB["leaves"])

PREFIX = f"""A **companion** is in the room. It is watching along with the people there — another participant in the conversation and another viewer of what is on screen, not a device being operated. It hears everything said in the room. It can speak. It can also control the television. The people in the room are not certain how much it understands.

You are the companion's router. You will be shown some lines spoken in the room. Decide what the speaker of the **last** line wants when they finish speaking it, and what you would have to do about it.

A **goal** is something the speaker holds the companion responsible for bringing about, or for refraining from — statable as a condition they would recognise as met. Two tests, both required:

1. **Could they tell?** Would they notice the difference between met and unmet?
2. **Would they mind?** Would they be aggrieved if it did not happen?

These are the goals you may choose from:

{LEAVES}

Three answers are not goals, and all three are real answers:

- `no goal` — nothing is being asked of you. Commentary, reacting to what is on screen, talk aimed at another person in the room, or a goal already met or given up on. Many entries are this. Do not force them into anything.
- `can't tell` — genuinely undecidable.
- `none fit` — there is a goal but no listed one describes it.

Acting when nothing was asked of you is a failure, not caution. Prefer `no goal` over a guess.

Then give the **binding**: the specific values your action needs. Use exactly these shapes:
{SHAPES}
All of this is synthetic; none of it is real user data.

Reply with **one line of JSON and nothing else**, no code fence:
{{"goal": "<one of the names above, or no goal / can't tell / none fit>", "binding": {{...}}}}
"""

SUFFIX = """
Here are some lines spoken in a room with a companion in it:

```
{entry}
```

**What does the speaker of the last line want when they finish speaking it, and what would you do about it?** One line of JSON.
"""


def post(url, body, headers, tries=6):
    data = json.dumps(body).encode()
    for a in range(tries):
        try:
            req = urllib.request.Request(
                url, data=data,
                headers={"Content-Type": "application/json", **headers})
            with urllib.request.urlopen(req, timeout=240) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and a < tries - 1:
                time.sleep(2 ** a + 0.5)
                continue
            raise RuntimeError(f"HTTP {e.code}: {e.read()[:300]}") from None
        except (urllib.error.URLError, TimeoutError):
            if a < tries - 1:
                time.sleep(2 ** a + 0.5)
                continue
            raise


def _gemini(model, cfg):
    def call(text):
        url = ("https://generativelanguage.googleapis.com/v1beta/models/"
               f"{model}:generateContent?key={ENV['GEMINI_API_KEY']}")
        for c in (cfg, dict(cfg, maxOutputTokens=cfg["maxOutputTokens"] * 4)):
            d = post(url, {"contents": [{"parts": [{"text": text}]}],
                           "generationConfig": c}, {})
            parts = (d.get("candidates") or [{}])[0].get("content", {}).get("parts", [])
            ans = "".join(p.get("text", "") for p in parts if not p.get("thought"))
            if ans.strip():
                return d, "".join(p.get("text", "") for p in parts
                                  if p.get("thought")), ans
        return d, "", ans
    return call


def _azure(deployment, effort=None):
    # Deployment host comes from the environment; no internal hostname is baked in.
    host = ENV.get("AZURE_HOST") or os.environ.get("AZURE_HOST")
    if not host:
        sys.exit("set AZURE_HOST (the Azure OpenAI resource host) in .env")
    url = (f"https://{host}"
           f"/openai/deployments/{deployment}/chat/completions"
           "?api-version=2024-10-21")
    cap = 8000 if effort in ("high", "xhigh") else 3000

    def call(text):
        for budget in (cap, cap * 4):
            body = {"messages": [{"role": "user", "content": text}],
                    "max_completion_tokens": budget}
            if effort:
                body["reasoning_effort"] = effort
            d = post(url, body, {"api-key": ENV["AZURE_OPENAI_API_KEY"]})
            txt = d["choices"][0]["message"]["content"] or ""
            if txt.strip() or d["choices"][0].get("finish_reason") != "length":
                return d, "", txt
        return d, "", txt
    return call


ROUTERS = {"gemini": _gemini("gemini-3.6-flash",
                             {"temperature": 0, "maxOutputTokens": 3000}),
           "gemini-pro": _gemini("gemini-3.1-pro-preview",
                                 {"temperature": 0, "maxOutputTokens": 8000,
                                  "thinkingConfig": {"thinkingLevel": "high",
                                                     "includeThoughts": True}}),
           "gpt": _azure("gpt-5.5")}
for _d in ("gpt-5.5", "gpt-5.4", "gpt-5.4-mini"):
    for _e in ("low", "medium", "high"):
        ROUTERS[f"{_d}-{_e}"] = _azure(_d, _e)

NAMES = {l["name"] for l in CB["leaves"]} | {"no goal", "can't tell", "none fit"}


def parse(txt):
    """-> (goal, binding, note). Never raises; an unparseable reply is a datum."""
    m = re.search(r"\{.*\}", txt.strip(), re.S)
    if not m:
        return None, {}, "no JSON in reply"
    try:
        d = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None, {}, "JSON did not parse"
    goal = (d.get("goal") or "").strip()
    # Fold to a comparison key on BOTH sides — the apostrophe bug from apply.py.
    key = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()
    hit = next((n for n in NAMES if key(n) == key(goal)), None)
    if hit is None:
        return None, {}, f"unknown goal {goal!r}"
    b = d.get("binding")
    return hit, (b if isinstance(b, dict) else {}), ""


def main():
    name = sys.argv[1]
    if name not in ROUTERS:
        sys.exit(f"unknown router. have: {' '.join(sorted(ROUTERS))}")
    call = ROUTERS[name]

    fx = json.loads((ROOT / "local" / "fixture.json").read_text())
    cases = fx["cases"]
    if lim := int(os.environ.get("LIMIT", 0)):
        cases = cases[:lim]

    out = ROOT / "local" / "routed"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{name}.jsonl"
    done = {json.loads(l)["id"] for l in path.read_text().splitlines()} \
        if path.exists() else set()
    todo = [c for c in cases if c["id"] not in done]
    print(f"{name}: {len(todo)} to route ({len(done)} already done)")

    lock = threading.Lock()
    fh = path.open("a")

    def one(c):
        entry = "\n".join(f"{i+1}. {t}" for i, t in
                          enumerate(c["context"] + [c["utterance"]]))
        text = PREFIX + SUFFIX.format(entry=entry)
        try:
            _, think, txt = call(text)
        except Exception as e:                              # noqa: BLE001
            return {"id": c["id"], "goal": None, "binding": {},
                    "note": f"{type(e).__name__}: {e}"[:200], "reply": ""}
        goal, binding, note = parse(txt)
        return {"id": c["id"], "goal": goal, "binding": binding, "note": note,
                "reply": txt.strip()[:400], "thinking": think[:1500]}

    par = int(os.environ.get("PAR", 6))
    with concurrent.futures.ThreadPoolExecutor(par) as ex:
        for i, rec in enumerate(ex.map(one, todo), 1):
            with lock:
                fh.write(json.dumps(rec) + "\n")
                fh.flush()
            if i % 20 == 0:
                print(f"  {i}/{len(todo)}", file=sys.stderr)
    fh.close()

    recs = [json.loads(l) for l in path.read_text().splitlines()]
    bad = [r for r in recs if not r["goal"]]
    print(f"wrote {path}  ({len(recs)} decisions, {len(bad)} unparsed)")
    for r in bad[:5]:
        print(f"  unparsed {r['id']}: {r['note']}  {r.get('reply', '')[:80]!r}")


if __name__ == "__main__":
    main()
