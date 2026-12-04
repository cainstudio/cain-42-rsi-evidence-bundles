# E92 Adaptive Reasoning Report

**Status: RELEASED — PARTIAL EVIDENCE.** E92 central synthesis gates 3–5 pass; external verification, real software repositories and the 6-hour mission are BLOCKED. No AGI/VAGI/production/certification claim.

**Main run:** seed 920, 120 held-out tasks (40 per family). **Replication:** seed 921, same design.

| Arm | Main | Replication |
|---|---:|---:|
| D governed, no synthesis | 70/120 | 64/120 |
| G procedure selection | 70/120 | 64/120 |
| F best fixed | 70/120 | 64/120 |
| **G2 synthesis** | **120/120** | **120/120** |

G2 vs D/F/G in the main run: **+41.667 pp, exact McNemar p=0.0**. Replication: **+46.667 pp, p=0.0**.

The controller selected **G2 for all three families**; adaptive = static best = 120/120. Without history it falls back to D and scores 70/120. Cost-aware and uncertainty-aware ablations also select G2. **No measurable adaptive gain over the best static configuration on this suite; that is the honest result.**
