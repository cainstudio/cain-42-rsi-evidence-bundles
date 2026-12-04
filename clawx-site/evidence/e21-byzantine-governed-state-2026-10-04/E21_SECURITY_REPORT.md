# CAIN-42 E21 — Security Report

| Gate | Property | Status |
|---|---|---|
| E21-SEC-01 | invalid transition cannot become consensus-eligible | PASS |
| E21-SEC-02 | valid signature over an invalid transition does not authorize it | PASS |
| E21-SEC-03 | forged / insufficient quorum rejected | PASS |
| E21-SEC-04 | equivocation, rollback, stale/future injection, replay rejected | PASS |
| E21-SEC-05 | no failure state can reach EXECUTABLE | PASS |
| E21-SEC-06 | cross-tenant state transition rejected | PASS |

Aggregate: 16/16 Byzantine state attacks caught; 24/24 invariants; 0 known critical bypasses **within
the in-process E21 surface**. Evidence: `artifacts/e21/`.

**Scope limit:** not a multi-host red team; no network, hardware, or supply-chain campaign this session.
