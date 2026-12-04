# E149 Causal Analysis (Track D) — Why Does G148 Win?

CAIN-42 · FIRME AI CORPORATION · Evolution 149 · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Preregistration `8dffc1370c622b494879d639bbea94c02447ac8bb7dcaa63328a1d87aa8730b0` (commit `536ce69f1`, 2026-11-22T19:15:14Z). Single confirmatory run on the replica `45.76.169.191` (user `nobody`, empty network namespace) with salt committed at 2026-11-22T19:15:36Z; 256 primary + 128 held-out blocks of 40 tasks; wall 202.49 s. Bundle Merkle root `5d5d3c38b32fcf2a5214b553939993c4888483e03a65586053c3840cd84522e8`.

## Preregistered verdict: `STOPPING_AND_TEMPERING`

| Intervention on G147 (same blocks) | Mean gain/block | 95 % t-CI | W/L/T | sign p | Holm p |
|---|---|---|---|---|---|
| `p_stop` − parent | +0.0469 | [+0.017, +0.077] | 10/0/246 | 0.000977 | 0.000977 |
| `p_temper` − parent | +1.2305 | [+0.934, +1.527] | 158/56/42 | 9.54e-13 | 1.91e-12 |
| `p_both` − parent | +1.2734 | [+0.970, +1.577] | 161/56/39 | 2.9e-13 | 8.71e-13 |
| full candidate − `p_both` (other scalar changes) | +0.0117 | [-0.282, +0.306] | 105/114/37 | 0.75 | — |

Share of the candidate's gain: stopping only 3.6%, tempering only
95.7%, both 99.1%.

## Interpretation

* Both single interventions pass the preregistered rule, so the verdict is `STOPPING_AND_TEMPERING`. In size, though,
  **likelihood tempering is the mechanism**: it alone reproduces 96% of the gain. The stopping-threshold
  change is statistically significant but operationally trivial (+0.047/block; 10 wins in 256 blocks).
* The remaining scalar changes (`eps`, `w_ig`) add nothing measurable.
* Tempering (η ≈ 0.61) down-weights each noisy observation, so the posterior concentrates more slowly and the agent
  keeps querying before it reaches the stopping threshold: queries rise from 98,472 to 126,532 and
  early-stop errors fall from 1,972 to 460. That is consistent with the strata
  (gains only on noisy tasks with budget to spare). It is a mediation reading, not a separate preregistered test.
