# E327 — Final report: the price of implementability

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Preregistered verdict: NOT_SUPPORTED.** E324's minimax audit distribution may be fractional.
A verifier needs a schedule: choose certificate i with probability n_i / M. E327 quantizes the
optimum at M = 2, 4, 8, 16, 32 and prices the gap.

| M | mean gap to the fractional optimum | families within 0.02 first at this M |
|---|---|---|
| 2 | 8.75% | **18** |
| 4 | 1.46% | 3 |
| 8 | 0.94% | 0 |
| 16 | 0.42% | 0 |
| 32 | 0.16% | 2 |

One captured family (1) was not within 0.02 at any grid point. **The fractional optimum is
cheap to implement**: half-splits already suffice in **18 of 24** families, and
M=4 is within 0.05 in 87.5%.

## Hypotheses

| Hypothesis | Verdict |
|---|---|
| H1 M=16 within 0.01 in >=90% | **NOT_SUPPORTED** (87.5%) |
| H2 M=4 within 0.05 in >=75% | **SUPPORTED** (87.5%) |
| H3 M=2 gap >0.05 in >=50% | **NOT_SUPPORTED** (25.0%) |
| H4 quantized value non-increasing in M | **SUPPORTED (corrected)** |
| H5 smallest M within 0.02 <= 8 in >=75% | **SUPPORTED** (87.5%) |
| H6 replication | **SUPPORTED** |
| H7 external review | BLOCKED |

## Analysis correction (published)

The first pass tested H4 as `t(M) <= t(M+1)` (non-decreasing) while the preregistered statement
is that the quantized value is **non-increasing** as M doubles. Recomputed from the same raw
grid values with `t(M) >= t(M+1)`, every captured family satisfies it (24/24).
No raw row changed. The verdict is unchanged: H1 (87.5% < 90%) and H3 (25.0% < 50%) still fail.

## What the run shows

1. **Implementation is cheap.** 18/24 families reach within 0.02 of the fractional optimum
   already at M=2; 21/24 by M=4. The mean gap at M=16 is 0.42%.
2. **The preregistered gate was slightly too strict.** M=16 is within 0.01 in 87.5%, just
   under the 90% threshold. The miss is small and is reported, not relabelled.
3. **The coarse schedule was better than predicted.** H3 expected M=2 to cost more than 0.05 in
   at least half the families; it did so in 25.0%. Half-splits are often enough.
4. **Two families are genuinely hard to quantize** on this grid (first within 0.02 at M=32, or
   never), so a fixed small grid is not universal.
5. **Monotonicity holds** once the direction is corrected: refining a schedule cannot raise the
   worst denial.

## Evidence

Signed bundle `e327-quantized-audit-2026-11-25` · standalone verifier `verify_e327_offline.py` ·
tamper suite · SHA-256 claim chain over all 48 rows · OMEGA seal.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**
