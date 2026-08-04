#!/usr/bin/env python3
"""Goal-presence raters, one API call per entry.

Each entry is judged in its own call, with no other entry in the context. Batching
entries — which an earlier version did, 85 at a time — makes every judgment
conditional on the rest of the batch: the rater settles on a reading and applies it
across the batch, so the labels are correlated and a "rater disposition" measured
that way is partly a property of the batching. Independence has to be structural;
asking for it in the prompt does not achieve it.

  python3 rate.py gemini
  PAR=8 python3 rate.py gpt-5.4-mini-low
  LIMIT=3 python3 rate.py gpt-5.4-mini-low     # smoke test

Writes llm-labels/<rater>.tsv and llm-labels/presencev4/traces/<rater>.jsonl, both resumable.
"""
import concurrent.futures, json, os, pathlib, re, sys, threading, time
import urllib.error, urllib.request

ENV = {k.replace("export ", "").strip(): v.strip().strip("\"'")
       for k, v in (l.strip().split("=", 1)
                    for l in pathlib.Path(".env").read_text().splitlines()
                    if "=" in l and not l.strip().startswith("#"))}

# Split so the invariant text is a true prefix: providers cache on prefixes, and
# the entry used to sit in the middle, which defeats it. Everything after the entry
# is a couple of dozen tokens and does not need to be cached.
PREFIX = """A **companion** is in the room. It is watching along with the people there — another participant in the conversation and another viewer of what is on screen, not a device being operated. It hears everything said in the room. It can speak. It can also control the television. The people in the room are not certain how much it understands.

You will be shown some lines spoken in a room with a companion in it, and asked whether the speaker of the last line has an **open goal** when they finish speaking it.

A **goal** is something the speaker holds the companion responsible for bringing about, or for refraining from — statable as a condition they would recognise as met, without naming any mechanism. Two tests, both required:

1. **Could they tell?** Would they notice the difference between met and unmet?
2. **Would they mind?** Would they be aggrieved if it did not happen?

It is **open** if it is still live at that moment — not yet met, and not abandoned. A goal may have been established over the earlier lines and still be open at the end of the last one; it does not have to be contained in the last line by itself.

Do not name the goal. Answer only whether there is an open one:

- `goal` — yes, the speaker has an open goal when they finish the last line.
- `no goal` — no. Commentary, thinking aloud, reacting to what is on screen, talk aimed at another person in the room, or a goal that has already been met or given up on. Many entries are this. Do not force it into anything.
- `can't tell` — genuinely undecidable. This is a real answer and we want it used.

All of this is synthetic; none of it is real user data.

Reply with exactly one of `goal`, `no goal`, `can't tell`. Nothing else — no preamble, no explanation, no punctuation.
"""

SUFFIX = """
Here are some lines spoken in a room with a companion in it:

```
{entry}
```

**Does the speaker of the last line have an open goal when they finish speaking it?**"""

PROMPT = PREFIX + SUFFIX

TRACE_LOCK = threading.Lock()
WRITE_LOCK = threading.Lock()


def trace(rater, uid, prompt, response, thoughts, text):
    """Persist what the rater said, not just what we parsed (E12).

    Readable fields only: one provider returns a ~41KB opaque reasoning signature
    per call, which is 96% of the payload and inspectable by nobody.
    """
    cand = (response.get("candidates") or [{}])[0]
    ch = (response.get("choices") or [{}])[0]
    rec = {"id": uid, "prompt_chars": len(prompt), "text": text, "thoughts": thoughts,
           "finish": cand.get("finishReason") or ch.get("finish_reason"),
           "usage": response.get("usageMetadata") or response.get("usage")}
    with TRACE_LOCK:
        with open(f"llm-labels/presencev4/traces/{rater}.jsonl", "a") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def norm(s):
    s = re.sub(r"[*`.\"']", "", s).strip().lower()
    if "can" in s and "tell" in s:
        return "can't tell"
    if s.startswith("no"):
        return "no goal"
    if s.startswith("goal"):
        return "goal"
    return None


def post(url, payload, headers, timeout=300):
    body = json.dumps(payload).encode()
    for attempt in range(5):
        req = urllib.request.Request(
            url, data=body, headers={"Content-Type": "application/json", **headers})
        try:
            return json.load(urllib.request.urlopen(req, timeout=timeout))
        except urllib.error.HTTPError as e:
            msg = e.read()[:200].decode("utf8", "ignore")
            if e.code in (429, 500, 502, 503, 504) and attempt < 4:
                time.sleep(2 * (attempt + 1) ** 2)
                continue
            raise RuntimeError(f"HTTP {e.code}: {msg}")
        except Exception as e:
            if attempt < 4:
                time.sleep(2 * (attempt + 1))
                continue
            raise RuntimeError(str(e))


def _gemini(model, gen_config):
    def call(text):
        url = ("https://generativelanguage.googleapis.com/v1beta/models/"
               f"{model}:generateContent?key={ENV['GEMINI_API_KEY']}")
        d = post(url, {"contents": [{"parts": [{"text": text}]}],
                       "generationConfig": gen_config}, {})
        parts = (d.get("candidates") or [{}])[0].get("content", {}).get("parts", [])
        ans = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not ans.strip() and (d.get("candidates") or [{}])[0].get(
                "finishReason") == "MAX_TOKENS":
            cfg = dict(gen_config, maxOutputTokens=gen_config["maxOutputTokens"] * 4)
            d = post(url, {"contents": [{"parts": [{"text": text}]}],
                           "generationConfig": cfg}, {})
            parts = (d.get("candidates") or [{}])[0].get("content", {}).get("parts", [])
            ans = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        return (d, "".join(p.get("text", "") for p in parts if p.get("thought")), ans)
    return call


call_gemini = _gemini("gemini-3.6-flash", {"temperature": 0, "maxOutputTokens": 2000})
call_gemini_pro = _gemini("gemini-3.1-pro-preview",
                          {"temperature": 0, "maxOutputTokens": 8000,
                           "thinkingConfig": {"thinkingLevel": "high",
                                              "includeThoughts": True}})
call_gemini_flash_high = _gemini("gemini-3.6-flash",
                                 {"temperature": 0, "maxOutputTokens": 8000,
                                  "thinkingConfig": {"thinkingLevel": "high",
                                                     "includeThoughts": True}})


def _azure(deployment, effort=None):
    """Live deployments on this resource: gpt-5.5, gpt-5.4, gpt-5.4-mini.
    Effort values: none, low, medium, high, xhigh ('minimal' is rejected).
    Reasoning draws on the same budget as the answer, so the cap covers both."""
    url = (f"https://rumi-codex.services.ai.azure.com/openai/deployments/{deployment}"
           "/chat/completions?api-version=2024-10-21")
    cap = 8000 if effort in ("high", "xhigh") else 2000

    def call(text):
        # Reasoning draws on the same budget as the answer, so on a hard entry the
        # model can spend the whole cap thinking and return empty with
        # finish_reason=length. Escalate once rather than retrying at the same cap.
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


RATERS = {"gemini": call_gemini, "gemini-pro": call_gemini_pro,
          "gemini-flash-high": call_gemini_flash_high, "gpt": _azure("gpt-5.5")}
for _dep in ("gpt-5.5", "gpt-5.4", "gpt-5.4-mini"):
    for _eff in ("low", "medium", "high"):
        RATERS[f"{_dep}-{_eff}"] = _azure(_dep, _eff)

def main():
    name = sys.argv[1]
    call = RATERS[name]
    pathlib.Path("llm-labels/presencev4/traces").mkdir(parents=True, exist_ok=True)
    out = pathlib.Path(f"llm-labels/{name}.tsv")

    entries = {}
    for block in pathlib.Path("llm-labels/units-win.txt").read_text().split("\n\n"):
        if not block.strip():
            continue
        uid = re.match(r"### (\S+)", block).group(1)
        entries[uid] = re.search(r"```\n(.*?)\n```", block, re.S).group(1)

    have = {}
    if out.exists():
        for l in out.read_text().splitlines():
            p = l.split("\t")
            if len(p) >= 2:
                have[p[0]] = p[1]

    todo = [u for u in entries if u not in have]
    if os.environ.get("LIMIT"):
        todo = todo[:int(os.environ["LIMIT"])]
    print(f"{name}: {len(have)} done, {len(todo)} to go", flush=True)

    done, failed = [0], []


    def one(uid):
        prompt = PROMPT.format(entry=entries[uid])
        try:
            resp, thoughts, text = call(prompt)
        except Exception as e:
            failed.append((uid, str(e)[:120]))
            return
        trace(name, uid, prompt, resp, thoughts, text)
        lab = norm(text)
        if lab is None:
            failed.append((uid, f"unparsed: {text[:60]!r}"))
            return
        with WRITE_LOCK:
            have[uid] = lab
            done[0] += 1
            if done[0] % 50 == 0:
                out.write_text("".join(f"{k}\t{v}\n" for k, v in have.items()))
                print(f"  {done[0]}/{len(todo)}", flush=True)


    par = int(os.environ.get("PAR", "8"))
    with concurrent.futures.ThreadPoolExecutor(par) as pool:
        list(pool.map(one, todo))
    out.write_text("".join(f"{k}\t{v}\n" for k, v in have.items()))
    print(f"{name}: {len(have)}/{len(entries)} labelled -> {out}")
    if failed:
        print(f"  {len(failed)} failed (rerun to retry):")
        for uid, why in failed[:8]:
            print(f"    {uid} {why}")


if __name__ == "__main__":
    main()
