# E92 Executive Report — Procedure Synthesis and Adaptive Reasoning

**Status: RELEASED — PARTIAL EVIDENCE.** E92 central synthesis gates 3–5 pass; external verification, real software repositories and the 6-hour mission are BLOCKED. No AGI/VAGI/production/certification claim.

**Main run:** seed 920, 120 held-out tasks (40 per family). **Replication:** seed 921, same design.

| Arm | Main | Replication |
|---|---:|---:|
| D governed, no synthesis | 70/120 | 64/120 |
| G procedure selection | 70/120 | 64/120 |
| F best fixed | 70/120 | 64/120 |
| **G2 synthesis** | **120/120** | **120/120** |

G2 vs D/F/G in the main run: **+41.667 pp, exact McNemar p=0.0**. Replication: **+46.667 pp, p=0.0**.

## The answer

CAIN generated **3/3** procedures from verified dev experience with no designer-supplied solution for the three held-out families. **12** candidates were generated, **8** rejected, **1** passed validation, and **3** were promoted by an approver identity distinct from the synthesizer.

- **G2 120/120** vs **D 70/120**, **G 70/120**, **F 70/120**.
- All three generated procedures passed a disjoint promotion held-out set before final held-out evaluation.
- E91 baseline recomputed from raw rows: **REPRODUCED** (D [114, 160], G [153, 160]).

## Limits

- The three families are constructed; they are not real repositories or customer systems.
- The synthesizer is schema-parameter search over a typed DSL; schemas are generic and selected by tool signature, not task-family answers.
- No model-proposed candidates: the adapter is BLOCKED (no paid model authorized).
- No external verifier, no 6-hour mission, no real software/security target acquisition.
