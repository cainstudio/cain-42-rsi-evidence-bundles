# E129 Section 8 — Confirmatory 4-Arm Unification Results

**Entity:** FIRME AI CORPORATION · **Seeds:** `[12901, 12902, 12903, 12904, 12905]` · **Total Scored Evaluations:** `800` (200 paired tasks/arm)

| Arm | Configuration | Composite Success | 95% CI | Macro Generalization | Causal Mean MAE | Evals Used | Gov Violations |
|---|---|---:|---|---:|---:|---:|---:|
| **Arm A** | AGI independent (fixed baseline) | **0.34** | [0.2779, 0.4081] | 0.25 | 0.7229 | 735024 | 0 |
| **Arm B** | RSI independent (undirected, no AGI memory) | **0.385** | [0.3203, 0.454] | 0.28 | 0.7114 | 1490763 | 0 |
| **Arm C** | AGI+RSI one-way exchange (no inheritance loop) | **0.59** | [0.5208, 0.6558] | 0.75 | 0.7382 | 646311 | 0 |
| **Arm D** | Unified AGI–RSI Organism (shared memory + governed inheritance) | **0.7** | [0.6332, 0.7593] | 0.91 | 0.7067 | 385909 | 0 |

- **Holm-Bonferroni adjusted p-values:** `D vs A = 0.0`, `D vs B = 8.32e-10`, `D vs C = 0.003185253448`.
- **Benjamini-Hochberg FDR q-values:** `{'D_vs_A': 0.0, 'D_vs_B': 6.24e-10, 'D_vs_C': 0.003185253448}`.
- **Unification Advantage Verdict:** **PASS** (`unification_advantage_verified=True`).
