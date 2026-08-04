#!/usr/bin/env python3
"""Stage ⑨ — applicability. One call per entry, codebook handed over.

The party IS given the leaf list. This measures whether the boundaries are usable by
someone who did not build them; it is NOT criterion 2 and NOT inter-rater agreement.

Leaf order is shuffled per entry from a recorded seed (position bias is real with two
dozen options). The three escapes are kept distinct: `no goal`, `can't tell`, and
`none fit` — the last says the codebook cannot name a goal that is there, which a
forced choice would launder into a wrong pick.

  python3 apply.py gemini
  PAR=8 python3 apply.py gpt-5.5-high
  LIMIT=3 python3 apply.py gpt-5.4-mini-low     # smoke test

Writes llm-apply/<rater>.tsv and llm-labels/applyv2/traces/<rater>.jsonl, both resumable.
"""
import concurrent.futures, json, os, pathlib, random, re, sys, threading

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from rate import RATERS, post, ENV  # noqa: E402  (providers, retry, credentials)

SEED = 20260803
NONE_FIT = "none fit"

# --- codebook: a locked file, not derived at runtime --------------------------
# Round two built the codebook from consolidate.py on every call, which is right
# while it is still moving and wrong once it is fixed: a rater run has to be
# reproducible against the exact text the raters saw. CODEBOOK selects the file.
CB = json.load(open(os.environ.get("CODEBOOK", "revisions/v5-codebook-lock/codebook.json")))
_cat = {l["name"]: l["category"] for l in CB["leaves"]}
_cond = {l["name"]: l["condition"] for l in CB["leaves"]}
LEAVES = sorted(_cat, key=lambda n: (_cat[n], n))
OUTDIR = os.environ.get("OUT", "llm-labels/applyv2")


def codebook(order):
    out = []
    last = None
    for name in order:
        if _cat[name] != last:
            last = _cat[name]
            out.append(f"\n*{last}*")
        out.append(f"- `{name}` — {_cond[name].strip().rstrip('.')}")
    return "\n".join(out)


PREFIX = """A **companion** is in the room. It is watching along with the people there — another participant in the conversation and another viewer of what is on screen, not a device being operated. It hears everything said in the room. It can speak. It can also control the television. The people in the room are not certain how much it understands.

You will be shown some lines spoken in a room with a companion in it, and asked whether the speaker of the last line has an **open goal** when they finish speaking it — and if so, which goal.

A **goal** is something the speaker holds the companion responsible for bringing about, or for refraining from — statable as a condition they would recognise as met, without naming any mechanism. Two tests, both required:

1. **Could they tell?** Would they notice the difference between met and unmet?
2. **Would they mind?** Would they be aggrieved if it did not happen?

It is **open** if it is still live at that moment — not yet met, and not abandoned. A goal may have been established over the earlier lines and still be open at the end of the last one; it does not have to be contained in the last line by itself.

Here are the goals, each with the condition under which the speaker would consider it met:
{book}

Answer with exactly one of:

- one of the goal names above, verbatim, if the speaker has that open goal;
- `no goal` — the speaker has no open goal. Commentary, thinking aloud, reacting to what is on screen, talk aimed at another person in the room, or a goal already met or given up on. Many entries are this.
- `none fit` — the speaker does have an open goal, but none of the goals above names it. Use this rather than forcing a poor match; it is a real answer and we want it used.
- `can't tell` — genuinely undecidable.

All of this is synthetic; none of it is real user data.

Reply with the answer alone. No preamble, no explanation, no punctuation."""

SUFFIX = """
Here are some lines spoken in a room with a companion in it:

```
{entry}
```

**Does the speaker of the last line have an open goal when they finish speaking it, and if so which?**"""

TRACE_LOCK = threading.Lock()
WRITE_LOCK = threading.Lock()
def _key(s):
    """Fold to a comparison key. Must be applied to BOTH sides: an earlier version
    stripped apostrophes from the reply but not from the leaf names, so a correct
    answer of `don't mutate tv` failed to match and was discarded as unparseable."""
    return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()


_norm = {_key(n): n for n in LEAVES}
_norm.update({_key(k): v for k, v in
              {"no goal": "no goal", "nogoal": "no goal", "none fit": NONE_FIT,
               "none": NONE_FIT, "can't tell": "can't tell",
               "cant tell": "can't tell"}.items()})


def parse(text):
    s = _key(text)
    if s in _norm:
        return _norm[s]
    if "can" in s and "tell" in s:
        return "can't tell"
    if s.startswith("none"):
        return NONE_FIT
    if s.startswith("no goal") or s == "no":
        return "no goal"
    # a rater may echo the name with the category or an article attached
    hits = [n for n in LEAVES if _key(n) in s]
    if len(hits) == 1:
        return hits[0]
    return None


def main():
    name = sys.argv[1]
    call = RATERS[name]
    pathlib.Path(f"{OUTDIR}/traces").mkdir(parents=True, exist_ok=True)
    out = pathlib.Path(f"{OUTDIR}/{name}.tsv")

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
    print(f"{name}: {len(have)} done, {len(todo)} to go · codebook "
          f"{CB['meta']['codebook']}, {len(LEAVES)} leaves + 3 escapes, "
          f"seed {SEED} -> {OUTDIR}", flush=True)

    done, failed = [0], []


    def one(uid):
        order = list(LEAVES)
        random.Random(f"{SEED}:{uid}").shuffle(order)   # per-entry, reproducible
        prompt = PREFIX.format(book=codebook(order)) + SUFFIX.format(entry=entries[uid])
        try:
            resp, thoughts, text = call(prompt)
        except Exception as e:
            failed.append((uid, str(e)[:110]))
            return
        lab = parse(text)
        cand = (resp.get("candidates") or [{}])[0]
        ch = (resp.get("choices") or [{}])[0]
        with TRACE_LOCK:
            with open(f"{OUTDIR}/traces/{name}.jsonl", "a") as f:
                f.write(json.dumps({"id": uid, "text": text, "parsed": lab,
                                    "thoughts": thoughts,
                                    "finish": cand.get("finishReason") or ch.get("finish_reason"),
                                    "usage": resp.get("usageMetadata") or resp.get("usage")},
                                   ensure_ascii=False) + "\n")
        if lab is None:
            failed.append((uid, f"unparsed: {text[:70]!r}"))
            return
        with WRITE_LOCK:
            have[uid] = lab
            done[0] += 1
            if done[0] % 50 == 0:
                out.write_text("".join(f"{k}\t{v}\n" for k, v in have.items()))
                print(f"  {done[0]}/{len(todo)}", flush=True)


    with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("PAR", "8"))) as pool:
        list(pool.map(one, todo))
    out.write_text("".join(f"{k}\t{v}\n" for k, v in have.items()))
    print(f"{name}: {len(have)}/{len(entries)} -> {out}")
    for uid, why in failed[:8]:
        print(f"    {uid} {why}")
    if failed:
        print(f"  {len(failed)} failed (rerun to retry)")


if __name__ == "__main__":
    main()
