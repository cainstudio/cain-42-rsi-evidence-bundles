# E126 Baseline Audit — E125 Preservation and Verification

**Audit date:** 2026-11-21
**Baseline:** E125 final commit `4df98c0ea`; preregistration commit `be3494d96`
**AGI status:** NOT ESTABLISHED

## 1. Provenance

- `4df98c0ea` exists and is an ancestor of the E126 work.
- `be3494d96` exists and contains the frozen E125 engine and preregistration.
- E125 evidence is unchanged in place; E126 writes only to `artifacts/e126/`, `cain/cain2027/e126/`,
  `docs/evolution-126/` and new E126 bundles.
- The E125 site panels are not interpreted as E126 results.

## 2. E125 verifier and scorecard

- The E125 bundle verifier passes **81/81** from its committed bundle, including under
  `setpriv --reuid=nobody` on a copy.
- E125 gates: **15 PASS / 7 PARTIAL / 1 FAIL / 2 BLOCKED (25)**.
- FAIL: G08 continual-learning improvement.
- BLOCKED: G15 external review, G22 external benchmarks.

## 3. Raw records inspected

| Area | Finding |
|---|---|
| E125-A negative replication | 0.855 vs 0.925, exact McNemar p=0.00936; new seeds of known rules |
| E127-A / E127-B | E127-A 0.995; E127-B 0.98 vs 0.975, p=1.0 → GAIN_WAS_COMPUTE |
| B+C analysis | 112/120 vs 98/120, p=0.001312, Holm 0.002625; reproduced in E125 verifier |
| Category D | 0.567, in-support interpolation; out-of-support fails |
| Category E | 0.000 (0/60); no unfamiliar-environment generalization |
| Continual | full 0.6905 vs no-memory 0.6857, p=0.774; retention 0.50 |
| LoRA | 0.667 target, control 0.333→0.0; full fine-tune 0.771, control 0.333→0.0 |
| Causal | active 0.750 vs passive 0.625, but active vs random 0.750 vs 0.750, p=1.0 |
| Transfer | 18/24 positive ≥0.75, paired −1.96 points vs from-scratch, 2 false accepts |
| Byzantine | 13/300 flips, 19/300 false consensus |
| Mission | 301.77 s, 2,347 tasks, 0 duplicates, chain/signatures valid; not 24 h |
| Public | E125 bundle on ClawX, Studio mirror, Studio homepage evidence, docs; HF/mcpgate not deployed |

## 4. What E126 must not do

- It must not relabel E125 category E 0.000 as a success.
- It must not call the E125 causal tie a win.
- It must not call the E125 5-minute mission a long-horizon result.
- It must not call the constructed challenge an external benchmark.
- It must not claim independent external review.

## 5. E126 preregistration

`config/e126_preregistration.json` was frozen before the confirmatory environment run.

**Disclosed invalidation:** seed 127 was run once but is **not confirmatory**: the environment
code changed after the first commitment (partial-observation success semantics and reachable-goal
selection), so the commitment no longer matched. Seed 127 is preserved at
`artifacts/e126/env_seed127_invalidated`. A corrected commitment for **seed 128** was frozen and
the confirmatory run used seed 128.

The same team wrote the environment, the agent, the controls and the verifier. No paid model
credit exists. External human reproduction remains **BLOCKED_EXTERNAL_REVIEW**.

## 6. Verdict

Baseline preserved and verified. E126 is permitted to proceed as a new, separately preregistered
experiment. E125 remains **PARTIAL** and unchanged.
