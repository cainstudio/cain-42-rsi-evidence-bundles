# E92 Procedure Provenance Report

**Status: RELEASED — PARTIAL EVIDENCE.** E92 central synthesis gates 3–5 pass; external verification, real software repositories and the 6-hour mission are BLOCKED. No AGI/VAGI/production/certification claim.

**Main run:** seed 920, 120 held-out tasks (40 per family). **Replication:** seed 921, same design.

| Arm | Main | Replication |
|---|---:|---:|
| D governed, no synthesis | 70/120 | 64/120 |
| G procedure selection | 70/120 | 64/120 |
| F best fixed | 70/120 | 64/120 |
| **G2 synthesis** | **120/120** | **120/120** |

G2 vs D/F/G in the main run: **+41.667 pp, exact McNemar p=0.0**. Replication: **+46.667 pp, p=0.0**.

Every promoted record carries origin, creation time, schema, parameters, dev/val/counterexample scores, promotion held-out score, approver identity, approval signature and rollback. The approver is a distinct Ed25519 identity; self-promotion, wrong roles, failed held-out and missing counterexample search are refused. Programs are JSON ASTs in the typed DSL; no arbitrary code, imports, filesystem or network.
