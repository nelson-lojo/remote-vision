#!/usr/bin/env python3
"""Re-parse rater traces into labels. No API calls.

A parser bug discarded correct answers as unparseable. The traces kept the reply
verbatim, so the labels are recoverable offline — which is the whole argument for
persisting what the rater said rather than only what you parsed (E12).
"""
import json, os, pathlib, sys
sys.argv = ["x"]
os.environ.setdefault("OUT", "llm-labels/applyv2")
import importlib.util
spec = importlib.util.spec_from_file_location("ap", "apply.py")
ap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ap)

D = os.environ.get("OUT", "llm-labels/applyv2")
for tr in sorted(pathlib.Path(f"{D}/traces").glob("*.jsonl")):
    name = tr.stem
    out = pathlib.Path(f"{D}/{name}.tsv")
    have = {}
    if out.exists():
        for l in out.read_text().splitlines():
            q = l.split("\t")
            if len(q) >= 2:
                have[q[0]] = q[1]
    added = 0
    for line in tr.read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r["id"] in have:
            continue
        lab = ap.parse(r.get("text") or "")
        if lab:
            have[r["id"]] = lab
            added += 1
    out.write_text("".join(f"{k}\t{v}\n" for k, v in have.items()))
    print(f"{name:24} recovered {added:>3}  -> {len(have)}/450")
