# E92 Procedure Synthesis Report

**Status: RELEASED — PARTIAL EVIDENCE.** E92 central synthesis gates 3–5 pass; external verification, real software repositories and the 6-hour mission are BLOCKED. No AGI/VAGI/production/certification claim.

**Main run:** seed 920, 120 held-out tasks (40 per family). **Replication:** seed 921, same design.

| Arm | Main | Replication |
|---|---:|---:|
| D governed, no synthesis | 70/120 | 64/120 |
| G procedure selection | 70/120 | 64/120 |
| F best fixed | 70/120 | 64/120 |
| **G2 synthesis** | **120/120** | **120/120** |

G2 vs D/F/G in the main run: **+41.667 pp, exact McNemar p=0.0**. Replication: **+46.667 pp, p=0.0**.

## Generated procedures

| Family | Schema | Parameters | Program shape | Approved by |
|---|---|---|---|---|
| reconcile | majority3 | n=3 reads | read all, return majority | approver |
| noisy_select | probe_argmax | n=2 | probe all, argmax | approver |
| staged_repair | check_branch | a=1, b=0 | check → apply → verify | approver |

**Candidates:** 12 generated, 8 rejected, 1 validated, 3 promoted. Rejection reasons: `{'COUNTEREXAMPLE_FAILED': 1, 'DEV_FAILED': 7}`.
**Designer-supplied procedures for these families:** 0. **Repertoire for these families:** 0.
**Model-proposed:** BLOCKED (adapter present; no paid model call).
The full candidate histories and programs are in `artifacts/e92/run/procedures.json` and `candidate_history`.
