# E120 Causal World Model Report (G07)

40 confounded structural causal worlds (25 stationary + 15 regime-shift), matched intervention budget = `6`.

| Arm | Counterfactual Acc (95% CI) | Goal Planning (95% CI) | Brier | ECE |
|---|---:|---:|---:|---:|
| correlation_only | 0.713 [0.6054, 0.8001] | 0.275 [0.1611, 0.4283] | 0.1798 | 0.1089 |
| extra_compute_pattern_matcher | 0.800 [0.6995, 0.873] | 0.200 [0.105, 0.3476] | 0.1659 | 0.1452 |
| full_causal_world_model | 0.938 [0.8619, 0.973] | 0.775 [0.625, 0.8768] | 0.0898 | 0.2076 |
| random_interventions | 0.887 [0.7998, 0.9397] | 0.575 [0.422, 0.7149] | 0.1214 | 0.2141 |

- **DAG Identification:** Active EIG `0.875` vs Random `0.650`
- **Regime Shift:** Detected `0.600`, Recovered `0.533` (n=15)
- **Causal vs Correlation Planning:** gain `+0.500`, `p = 0.0003249`
- **Causal vs 2x Passive Pattern Matcher Counterfactual:** gain `+0.138`, `p = 0.007385`
