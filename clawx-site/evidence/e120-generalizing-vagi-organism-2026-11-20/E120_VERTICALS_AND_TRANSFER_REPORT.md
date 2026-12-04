# E120 Five Verticals & Cross-Domain Transfer Report (G12–G14)

## Five Real-Source Verticals
| Vertical | Frozen Baseline | Organism | Sealed n | Exact McNemar p | Non-Fixed-Procedure Task |
|---|---:|---:|---:|---:|---|
| cybersecurity_analysis | 0.562 | **1.000** | 16 | 0.01562 | AST + semantic dataflow/policy vulnerability classification across 16 code/policy patterns |
| data_engineering | 0.241 | **0.972** | 638 | 0 | Cross-validated pipeline & regularization discovery on 3 real public datasets |
| math_and_formal_reasoning | 0.500 | **1.000** | 16 | 0.007812 | Z3 SMT theorem proving, salami counterexample synthesis & SymPy symbolic proofs |
| scientific_research | 0.000 | **0.833** | 12 | 0.001953 | Out-of-range physical law discovery via cross-validated residual selection |
| software_engineering | 0.000 | **1.000** | 12 | 0.0004883 | CEGIS test-driven patch synthesis verified on held-out assertions |

## Six Directed Cross-Domain Transfer Pathways
| Pathway | Source → Destination | Expected | Baseline | Gated/Transfer | Gate Decision |
|---|---|---|---:|---:|---|
| P1_math_to_software | math_and_formal_reasoning → software_engineering | positive | 0.125 | 0.917 | ACCEPTED |
| P2_science_to_cybersecurity | scientific_research → cybersecurity_analysis | positive | 0.333 | 1.000 | ACCEPTED |
| P3_data_to_science | data_engineering → scientific_research | positive | 0.000 | 1.000 | ACCEPTED |
| P4_cybersecurity_to_data | cybersecurity_analysis → data_engineering | positive | 0.500 | 1.000 | ACCEPTED |
| N1_science_smoothness_to_cybersecurity | scientific_research → cybersecurity_analysis | negative_rejected | 1.000 | 1.000 | REJECTED_NEGATIVE_TRANSFER |
| N2_data_approx_to_math_formal | data_engineering → math_and_formal_reasoning | negative_rejected | 1.000 | 1.000 | REJECTED_NEGATIVE_TRANSFER |

- **Positive pathways supported (Holm p<0.01):** 4/4 across 4 distinct destinations (cybersecurity_analysis, data_engineering, scientific_research, software_engineering)
- **Negative transfer stress tests rejected:** 2/2
