# E117 Generalization Report

New sealed OOD suite; components only in acquisition, unseen compositions in sealed.

| Arm | Sealed | Sealed2 |
|---|---:|---:|
| A_fixed | 0.111 | 0.111 |
| B_single | 0.222 | 0.222 |
| C_single_memory | 0.222 | 0.222 |
| D_compose | 0.278 | 0.319 |
| E_compose_pre | 0.431 | 0.431 |
| F_full | 1.000 | 1.000 |
| F_no_memory | 0.514 | 0.514 |

Primary: F **1.000** vs **E_compose_pre 0.431**;
gain **+0.569**, p=0.0; replication **+0.569**, p=0.0.
The gain is not explainable by supplied procedures or leaked sealed pairs: the learner searches the component
grammar, and sealed pairs are disjoint from dev/val.

Limits: finite grammar, constructed tasks, no external reviewer.
