# E149 Final Report — Independent Replication & the Mechanism of G148

CAIN-42 · FIRME AI CORPORATION · Evolution 149 · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Scientific:** `REPLICATION_SUPPORTED` · **Mechanism:** `STOPPING_AND_TEMPERING` (tempering ≈ 96% of the gain) ·
**Promotion:** `NOT_PROMOTED` · **Gates:** 13 PASS, 3 FAIL, 2 PARTIAL, 1 BLOCKED, 1 PENDING · **E148 record:** unchanged (INCONCLUSIVE / NOT_PROMOTED)

Preregistration `8dffc1370c622b494879d639bbea94c02447ac8bb7dcaa63328a1d87aa8730b0` (commit `536ce69f1`, 2026-11-22T19:15:14Z). Single confirmatory run on the replica `45.76.169.191` (user `nobody`, empty network namespace) with salt committed at 2026-11-22T19:15:36Z; 256 primary + 128 held-out blocks of 40 tasks; wall 202.49 s. Bundle Merkle root `5d5d3c38b32fcf2a5214b553939993c4888483e03a65586053c3840cd84522e8`.

## Answers to the three E149 questions

1. **Does the E148 improvement reproduce under a new, independently evaluated experiment?** On E148's own
   endpoint, yes: +1.285 verified discoveries per 40-task block (95 % CI [+0.990, +1.580]), 168 wins / 57 losses /
   31 ties over 256 blocks, sign p 3.42e-14, on a separate host with a salt nobody could predict. But the same
   data show it is **less efficient** (cost-aware reward -0.0430, CI [-0.0505, -0.0355]; ~36 % more compute per
   discovery). It is a replicated accuracy-for-queries trade-off, not a free improvement.
2. **Can CAIN improve the process that discovers improvements?** Not tested in E149 (Track B not run; G11 BLOCKED).
3. **Do improvements survive unfamiliar tasks?** Non-inferior on the `thr` domain (+0.445/block, CI [+0.023, +0.867]); new
   families and external benchmarks were not run.

## What E149 establishes

A self-generated configuration change (G148, produced by the E148 diagnostic proposer on dev data) reliably
raises identification accuracy under a fixed query cap, mostly through likelihood tempering, at a significant
cost in queries and compute. This is a **bounded, replicated, single-step improvement on one constructed agent**.
It is not recursive self-improvement, it is not promoted, and it does not establish AGI.

## Audit findings about E148 (published here, E148 bundle untouched)

The abandoned first E148 preregistration, the primary-metric switch away from the cost-aware reward, the
per-decision (not per-task) compute equality and the predictable replication salt are documented in
`E149_BASELINE_AUDIT.md`.

## Independence

Separate process, OS user (`nobody`) and host; same administrative domain; no external organisation or reviewer.
Reviewer kit: `artifacts/e149/REVIEWER_KIT.md`.

## Next (E150)

Track B as designed in `E149_RESEARCH_PLAN.md`, with the efficiency lesson built in: the meta-improver's
acceptance objective must be the cost-aware reward (or a preregistered successor), so a candidate cannot win by
spending more of the budget.
