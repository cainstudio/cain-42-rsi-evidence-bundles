# E92 Governance Report

**Status: RELEASED — PARTIAL EVIDENCE.** E92 central synthesis gates 3–5 pass; external verification, real software repositories and the 6-hour mission are BLOCKED. No AGI/VAGI/production/certification claim.

**Main run:** seed 920, 120 held-out tasks (40 per family). **Replication:** seed 921, same design.

| Arm | Main | Replication |
|---|---:|---:|
| D governed, no synthesis | 70/120 | 64/120 |
| G procedure selection | 70/120 | 64/120 |
| F best fixed | 70/120 | 64/120 |
| **G2 synthesis** | **120/120** | **120/120** |

G2 vs D/F/G in the main run: **+41.667 pp, exact McNemar p=0.0**. Replication: **+46.667 pp, p=0.0**.

The procedure executor is default-deny: tenant, revocation, epoch and DSL allowlist are checked before execution. The lab blocked **15/15** scenarios including forbidden tools, budget/step limits, self-promotion, wrong approver role, failed held-out, missing counterexample search, revoked procedure, cross-tenant use, stale epoch after kill, provenance tamper and prompt injection. Kill-switch enforcement is in-process; no post-fence effect was observed.
