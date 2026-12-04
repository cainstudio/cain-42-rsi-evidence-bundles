# E116 Generalization Report

New sealed suite (independent of E111/E115 keys), six families, disclosed finite grammar.

| Arm | Accuracy |
|---|---:|
| M0 none | 0.072 |
| M1 fixed | 0.306 |
| M2 per task | 0.939 |
| M3 memory | 0.983 |
| M4 memory + prior | 0.989 |

Capability **R_world_memory_policy** selected on validation, sealed
0.817 -> 0.950
(p=0.02148438), replication
0.850 -> 0.967
(p=0.0390625).

Transfer of the policy helps only where support is ambiguous; it is correctly rejected as unnecessary on the
saturated families. Limits: finite grammar, constructed tasks, no open-world benchmark.
