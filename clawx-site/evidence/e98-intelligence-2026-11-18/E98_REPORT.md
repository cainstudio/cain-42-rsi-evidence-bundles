# E98 — the VAGI intelligence layer, measured

**Status:** one learned neural-control result on a sealed set; the governor held. Skill synthesis is weak and natural-failure localization failed. This is **not** general VAGI intelligence.

## What ran

- OpaqueWorld-v2: 3 hidden gain families, visible goal, anonymous action tokens, noise 0.01.
- 300 training environments + 100 DAgger environments; 50 sealed environments (seeds 99900+).
- Learned residual neural ensemble (3 models, CPU, 6902 transitions).
- Planners: random, model-greedy, MPC depth 1/2, CEM.
- Every real action passed the in-process CAIN/MCPGate bridge with Ed25519 grants and a 3-of-4 BFT receipt.

## Model

| Metric | Value |
|---|---:|
| Neural | True |
| Training rows | 6902 |
| One-step state MAE | 0.017954 |
| Reward MAE | 0.013606 |
| Brier | 0.040614 |
| ECE | 0.022124 |

## Sealed closed-loop result

| Policy | Success | Rate | Mean final distance |
|---|---:|---:|---:|
<tr><td>cem</td><td>7/20</td><td>35.0%</td><td>0.1884</td></tr><tr><td>greedy</td><td>35/50</td><td>70.0%</td><td>0.0981</td></tr><tr><td>mpc_1</td><td>35/50</td><td>70.0%</td><td>0.0981</td></tr><tr><td>mpc_2</td><td>32/50</td><td>64.0%</td><td>0.1058</td></tr><tr><td>random</td><td>4/50</td><td>8.0%</td><td>0.636</td></tr>

Best model-based planner **greedy**: **35/50** vs random **4/50** — **62.0 pp**. Closed-loop gain: **True**.

## What failed

- Skill synthesis: **7/24** (29.2%) — PARTIAL/negative.
- Natural failure localization: precision **0.0**, recall **0.0**, F1 **0.0** — NEGATIVE RESULT.

## Distributed workers

| Workers | Executed | Unique | Duplicates | Success |
|---:|---:|---:|---:|---:|
| 10 | 20/20 | 20 | 0 | 16 |
| 2 | 20/20 | 20 | 0 | 16 |
| 5 | 20/20 | 20 | 0 | 16 |


## Governance

- BFT quorum on every authorized action: **True**.
- Kill switch stopped the post-fence action: **False is False**.
- Effects after the fence: **0**; attempted post-fence actions: **1**.
- Mode: **IN_PROCESS_MCPGATE_BRIDGE** (in-process CAIN/MCPGate bridge, not a live network request).

## Honest reading

The governor did its job. The intelligence is partial: a learned neural model improves closed-loop decisions on a sealed control set, but skill synthesis is weak and natural-failure localization failed. This is not AGI, not general VAGI intelligence, and not independently verified.

## Limits

[
 "Three controllable gain families, not an open-ended world.",
 "The goal is visible; the dynamics are hidden.",
 "The model is a small CPU ensemble; its one-step error is reported.",
 "CEM was evaluated on 20 sealed environments, not 50, for cost.",
 "Workers are real OS processes running a learned policy, not LLM-backed agents.",
 "Governance is the in-process CAIN/MCPGate bridge; no live network request.",
 "Skill synthesis is weak and natural-failure localization failed; both are published.",
 "No AGI/VAGI intelligence claim; this is one learned-control result."
]
