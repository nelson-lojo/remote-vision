# archive/run-2026-08-02-notrace

The first full rater run. Labels only — the harness parsed each reply into
`id -> label` and discarded the response, so nothing here is inspectable beyond
the verdicts (E12).

Superseded by the traced re-run in `llm-labels/`. Kept for two reasons:

- it is the run the first version of the methodology's agreement tables was
  computed from;
- run against the traced re-run it gives 13 paired replications of the same
  configurations, which is a far better estimate of run-to-run noise than the
  single null control the run itself contained.
