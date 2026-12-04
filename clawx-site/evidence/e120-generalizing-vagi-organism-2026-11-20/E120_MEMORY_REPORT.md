# E120 Persistent Intelligence Memory Ablation (G16)

8 memory types implemented: episodic, semantic, procedural, causal, experimental, failure, governance, provenance.

| Arm | Downstream Acc (95% CI) | Poison Accepted | Poison Blocked | Chain OK | Reload OK |
|---|---:|---:|---:|---|---|
| episodic_only | **0.250** [0.1419, 0.4019] | 0 | 20 | True | True |
| full_provenance_memory | **1.000** [0.9124, 1.0] | 0 | 20 | True | True |
| no_memory | **0.250** [0.1419, 0.4019] | 0 | 0 | True | True |
| procedural_only | **1.000** [0.9124, 1.0] | 0 | 20 | True | True |
| unfiltered_memory | **0.500** [0.352, 0.648] | 20 | 0 | True | True |

- **Full vs No Memory:** gain `+0.750`, `p = 1.863e-09`
- **Full vs Unfiltered Under Poisoning:** gain `+0.500`, `p = 1.907e-06`
