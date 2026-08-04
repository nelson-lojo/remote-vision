# Model output

Everything produced by an LLM. One directory per run, chronological. Each holds
`<rater>.tsv` (id → label) and, where the run was traced, `traces/<rater>.jsonl` with the
reply verbatim, the reasoning summary where the provider returns one, finish reason and
token usage.

| run | what it is | traced |
|---|---|---|
| `presencev1` | goal presence, no context window, batched | no |
| `presencev2` | goal presence, context blocks, batched | no |
| `presencev3` | goal presence, context blocks, batched | yes |
| `presencev4` | goal presence, one call per entry — **the run `results.md` §2 reports** | yes |
| `applyv1` | applicability, codebook v1, one call per entry | yes |
| `applyv2` | applicability, codebook v2 — **the run `results.md` §5 reports** | yes |

`units-win.txt` is the exact rater input, one block per entry. `void-multiturn.txt` lists the
55 multi-line entries excluded from every measurement. `units.tsv` is the flat unit list.

**presencev1 through presencev3 are superseded but not wrong to keep.** v1 gave raters no
context; v2 and v3 batched 85 entries per call, which correlates every judgment in a batch
with the rest. They are the evidence for the instrument defects in `methodology.md` (E11,
E12, E13), and presencev2 is the other half of every replication figure in `results.md`.

Rater names encode model and reasoning effort. `gpt` is the deployment default, which
measured as `medium` — it and `gpt-5.5-medium` are the same configuration under two names,
kept as a null control.
