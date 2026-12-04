# E125 — Generalization Preregistration (frozen before the confirmatory run)

**Frozen:** 2026-11-21T12:47:46Z
**Machine-readable:** `config/e125_generalization.json`
**Status:** FROZEN_BEFORE_CONFIRMATORY_RUN
**AGI status:** NOT ACHIEVED

This file is separate from, and does not replace, the earlier E125 SR3 preregistration in
`docs/evolution-125/E125_PREREGISTRATION.md` (sealed real-repository repair). That experiment
keeps its own record.

## Why this exists

The E124 capability result (0.9786) did not replicate on E125-A fresh variants (0.855 vs a
compute-matched 0.925), and E127-A/E127-B showed that the apparent recovery was explained by
more hypothesis evaluations, not by the intervention. The forensic audit is in
`docs/evolution-125/E124_FORENSIC_RECONCILIATION.md`.

E125 therefore changes the question. It does not ask whether the engine can fit more examples
of the same rule. It asks whether a capability-learning architecture can solve **rules that no
depth-2 hypothesis in its vocabulary can express**, and it reports the cases where it cannot.

## Exploratory pilot vs confirmatory test

- **Pilot:** challenge seed 125, run first, labelled `EXPLORATORY`. It informed the design
  (notably: admit only irreducible C families; allocate budget between flat and inverse search).
  Preserved at `artifacts/e125/challenge_pilot/`.
- **Confirmatory:** challenge seed 126. The full answer key is committed by
  `sha256 = 9f5d67555e04e99fbea80f1ec15b54c4228978a969d2fe8954ac90a6113a12e6` before the
  first candidate run. No design change is permitted after this freeze.

## Design

60 sealed families × 5 instances = **300 sealed instances**, plus 40 development families used
only to learn a search prior and a macro library.

| Category | Meaning | Families |
|---|---|---:|
| A | new examples of a known rule (same mechanism, fresh data) | 12 |
| B | new combinations of known primitives | 12 |
| C | new rules from known primitives: irreducible depth-3 (outer invertible) or unseen lag/aggregate | 12 |
| D | new primitives absent from the learner library; half the sealed values are out of support | 12 |
| E | unfamiliar environment structure: grid planning / graph search | 12 |

Eight structural paradigms appear across A–C, five environment types and four destination
domains across the challenge. C families are admitted only if **no depth ≤ 2 rule in the same
vocabulary fits the 12 training rows**; this is the admission test for "new rule".

## Arms (all 800 candidate evaluations per family)

1. `no_learning` — constant majority.
2. `retrieval_only` — nearest development example.
3. `memory_only` — nearest in-family training example.
4. `frozen` — E124-style fixed-order depth ≤ 2, no CV, no abstention.
5. `no_cv` — full candidate space, learned ordering, fit-only selection.
6. `flat_cv` — flat random order over the full space, cross-validated selection.
7. `full` — schema routing + learned prior + macro library + **inverse-composition
   decomposition** + cross-validated selection + abstention + empirical fallback.

Compute is matched in candidate evaluations, **not** in wall-clock or energy. That is a
published limitation.

## Hypotheses and decision rules

- **H1 (primary).** On B+C (120 instances), `full` beats `flat_cv` by ≥ 5.0 points with exact
  two-sided McNemar p < 0.05. If not, the result is **NEGATIVE** and no compositional
  generalization claim is made.
- **H2.** On A, `full` is non-inferior to `frozen` (≥ −5.0 points).
- **H3.** On C, `full` beats `flat_cv` by ≥ 10.0 points.
- **H4.** On D+E, `full` does **not** exceed 50%. This is a boundary hypothesis: passing it
  means the system does not claim new-primitive or new-environment generalization.

Holm–Bonferroni across the six B+C comparisons; Wilson 95% intervals; every instance scored;
abstention counts as wrong; no exclusions.

## Other preregistered experiments

Continual learning (6 domains × ≥12 episodes), causal world models (≥12 SCM worlds), transfer
(24 pathways + 24 harmful tests), real LoRA adaptation (SmolLM2-135M, CPU), five scientific
discovery cycles, collective intelligence at matched total budget, 30 governed self-improvement
candidates, a separate-process governance boundary, and the longest safely supported mission.
Their thresholds are in the JSON.

## Honesty invariants

- No AGI/VAGI claim. This is a constructed challenge, not an external benchmark.
- A capability that succeeds on more examples of the same rule is not a new mechanism.
- The SHA-256 commitment is integrity, not independent witnessing.
- The same team wrote the engine and the generator; independent human reproduction remains
  **BLOCKED_EXTERNAL_REVIEW** unless a named outside reviewer runs it.
- No paid model spend; no invoice. Local CPU only.
- No production deployment, no customer work, no revenue claim.
