#!/usr/bin/env python3
"""Normalize rater traces to the readable fields, in place and idempotently.

Early records stored the whole response object, which for Gemini is dominated by
an opaque `thoughtSignature` blob. This rewrites them to the same shape rate.py
now writes: prompt ids, the answer text, any reasoning summary, finish reason,
and token usage.
"""
import json, pathlib

for f in sorted(pathlib.Path("llm-labels/presencev4/traces").glob("*.jsonl")):
    out, before = [], f.stat().st_size
    for line in f.read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if "response" in r:
            resp = r.pop("response")
            cand = (resp.get("candidates") or [{}])[0]
            ch = (resp.get("choices") or [{}])[0]
            r["text"] = "".join(p.get("text", "") for p in
                                cand.get("content", {}).get("parts", [])
                                if not p.get("thought")) \
                        or (ch.get("message", {}) or {}).get("content") or ""
            r["finish"] = cand.get("finishReason") or ch.get("finish_reason")
            r["usage"] = resp.get("usageMetadata") or resp.get("usage")
        out.append(json.dumps(r, ensure_ascii=False))
    f.write_text("\n".join(out) + "\n")
    print(f"{f.name:28} {before/1024:8.0f}K -> {f.stat().st_size/1024:6.0f}K  "
          f"({len(out)} calls)")
