# E149 Replication Report — G148-AUTONOMOUS-01 vs G147-G0

CAIN-42 · FIRME AI CORPORATION · Evolution 149 · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Preregistration `8dffc1370c622b494879d639bbea94c02447ac8bb7dcaa63328a1d87aa8730b0` (commit `536ce69f1`, 2026-11-22T19:15:14Z). Single confirmatory run on the replica `45.76.169.191` (user `nobody`, empty network namespace) with salt committed at 2026-11-22T19:15:36Z; 256 primary + 128 held-out blocks of 40 tasks; wall 202.49 s. Bundle Merkle root `5d5d3c38b32fcf2a5214b553939993c4888483e03a65586053c3840cd84522e8`.

## Verdict: `REPLICATION_SUPPORTED`

| Endpoint (candidate − parent) | Mean | 95 % t-CI | W/L/T | sign p (one-sided) | Holm p |
|---|---|---|---|---|---|
| **Primary:** verified discoveries per 40-task block | +1.2852 | [+0.990, +1.580] | 168/57/31 | 3.42e-14 | 3.42e-14 |
| S1: cost-aware reward (E145–E147 objective), per task | -0.0430 | [-0.050, -0.036] | 57/199/0 | 1 | 1.95e-24 |
| S2: log hypothesis evaluations per discovery | +0.3083 | [+0.296, +0.320] | 255/1/0 | 2.22e-75 | < 1e-300 (float underflow; t = 50.86, df 255) |

* Effect size dz = 0.5363; paired permutation p ≤ 1e-05 (lower bound with 100,000 permutations); t = 8.581204.
* Smallest meaningful improvement (+0.5/block) met: **True**.
* The replication reproduces E148's primary estimate (E148 +1.333, E149 +1.285) with ten times the data.

## The cost: the gain is bought with queries

The candidate is significantly **worse** on the cost-aware reward E145–E147 optimised (S1, dz -0.7093) and uses
+0.308 more log-evaluations per discovery (about 36 % more compute per discovery).
Both preregistered efficiency gates fail (G9, G10). Calibration improves (mean Brier 0.23752 → 0.10611).

| Arm | Discoveries | Queries | per 100 queries | Hyp. evals per discovery | Early-stop errors | Brier |
|---|---|---|---|---|---|---|
| candidate | 7,548 | 140,240 | 5.3822 | 28,889.7 | 116 | 0.10611 |
| p_both | 7,545 | 131,176 | 5.7518 | 27,055.0 | 315 | 0.121472 |
| p_stop | 7,231 | 99,006 | 7.3036 | 21,332.5 | 1,933 | 0.235302 |
| p_temper | 7,534 | 126,532 | 5.9542 | 26,148.0 | 460 | 0.126994 |
| parent | 7,219 | 98,472 | 7.331 | 21,235.4 | 1,972 | 0.23752 |

## Where the gain comes from (task-level strata)

| Stratum | Tasks | Discovery-rate change (pp) | Queries parent → candidate |
|---|---|---|---|
| noise=0.05 · budget=12 | 831 | +2.17 | 7,070 → 9,658 |
| noise=0.05 · budget=16 | 852 | +1.76 | 7,279 → 11,131 |
| noise=0.05 · budget=20 | 867 | +1.61 | 7,498 → 11,605 |
| noise=0.0 · budget=12 | 791 | +0.00 | 5,880 → 8,990 |
| noise=0.0 · budget=16 | 931 | +0.00 | 6,939 → 11,003 |
| noise=0.0 · budget=20 | 852 | +0.00 | 6,324 → 10,026 |
| noise=0.2 · budget=12 | 867 | +0.81 | 8,788 → 10,349 |
| noise=0.2 · budget=16 | 865 | +6.71 | 9,583 → 13,250 |
| noise=0.2 · budget=20 | 788 | +11.04 | 9,266 → 13,985 |
| noise=0.3 · budget=12 | 880 | -0.68 | 9,098 → 10,527 |
| noise=0.3 · budget=16 | 865 | +3.70 | 10,295 → 13,608 |
| noise=0.3 · budget=20 | 851 | +12.22 | 10,452 → 16,108 |

No gain on noise-free tasks (while spending about 50 % more queries); the largest gains on noisy tasks with a large
budget; a small loss at noise 0.3 with budget 12.

## Unfamiliar domain (`thr`, same family as E148)

`NON_INFERIOR`: +0.445 discoveries/block, 95 % CI [+0.023, +0.867], 65/39/24, margin −0.8.

## Reproduction

The build host re-ran all 384 blocks from the revealed salt (`git archive 536ce69f1`). Block content with
signatures removed: identical = **True**. The preregistered G19 criterion (byte-identical
`blocks.jsonl`) is **not met** because each run signs with a fresh key; the criterion was mis-specified and is reported as FAIL.
