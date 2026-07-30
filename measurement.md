# Evaluating behavior without knowing the implementation

The commitment: **every metric is defined in terms of what the user asked and what
subsequently happened in the world** — never in terms of which internal command
was selected. Command-slot accuracy is the reward-hacking metric; it can be high
while the product is unusable.

Consequences worth stating up front:

- **Per-stage attribution, not one pass rate.** Address → intent → resolution →
  target → transport → landing. A resolver miss and a dead TV produce the same
  "didn't work." (The existing referential-resolution eval already does this
  correctly, separating exact pinning from deliverability — generalize that shape.)
- **Severity weighting, always.** A stray volume nudge and a power-off mid-film are
  not one unit of error each.
- **Non-action and decline score as passes.** An eval that counts refusal as
  failure is scoring backwards.
- **Different denominators.** False activation is per *hour of watching*, not per
  utterance. It will be invisible in any utterance-denominated rate.
- **Latency percentiles beside correctness.** Correct-but-four-seconds-late is a
  failure that a correctness-only eval records as a pass.
- **Labels are the hard part, and the two regions need different sources.**
  Device-refereed behavior self-labels. Content-refereed behavior cannot, ever —
  it needs hand-authored per-title cases (where we are today: one title, 29 cases,
  offline script), or behavioral proxies, or cross-install agreement. That
  asymmetry is the strongest argument that the region split is real rather than
  decorative.

Candidate proxy labels, ranked by value:

1. **Voice action followed by manual correction.** The manual correction reveals
   the true target — direction and magnitude. High precision, and it's the only
   self-labeling mechanism available for content-refereed behavior.
2. **Repair adjacency** — a second same-category utterance within N seconds is a
   near-certain failure label. Region-agnostic, needs no content knowledge.
3. **Cross-install consensus** — same title, similar utterance, many households;
   the modal landing point is a pseudo-label. Only meaningful in the
   content-refereed region, and the only path to per-title coverage that doesn't
   require hand-authoring every title.
4. **Acceptance by silence** — landed, then kept watching without correcting.
   Weak individually, and the only label we get for successes.

What's the minimum event set that makes these computable, and what do we log today?
(Today: crash/failure reporting only.)
