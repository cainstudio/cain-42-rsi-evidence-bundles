# CAIN-42 E26 — Public Truth

Categories are never collapsed. Same-host ≠ multi-host; clean-room ≠ third-party; TESTED ≠ ENFORCING.

| Capability | Classification | Evidence | Limitation |
|---|---|---|---|
| Canonical governance settlement (authority-conserving, epistemic-safe) | TESTED | `E26_SETTLEMENT_PROOF.json` | in-process |
| Distributed observation + fault taxonomy | TESTED | `E26_OBSERVATION_RESULTS.json` | in-process + multi-process |
| Epistemic reconciliation (quorum ≠ truth) | TESTED | `E26_RECONCILIATION_RESULTS.json` | in-process |
| Settlement protocol state machine | TESTED | `E26_GATE_RESULTS.json` | in-process |
| Authority double-entry accounting | TESTED | `E26_ACCOUNTING_RESULTS.json` | in-process |
| Cross-node causal lineage | TESTED | `E26_LINEAGE_RESULTS.json` | in-process |
| Distributed execution certificate | TESTED | `E26_SETTLEMENT_PROOF.json` | in-process |
| Deterministic settlement replay | TESTED | `E26_SETTLEMENT_PROOF.json` | in-process |
| Byzantine control-loop attack lab (32) | TESTED | `E26_ADVERSARIAL_RESULTS.json` | in-process |
| Multi-process settlement (4 OS processes) | TESTED | `E26_MULTIPROCESS_RESULTS.json` | **same host** |
| Invariants I131–I160 | TESTED | `E26_INVARIANTS.json` | runtime checks, not proofs |
| Zero-import clean-room settlement verification | TESTED | `E26_SETTLEMENT_PROOF.json` | self-authored |
| **Multi-host** settlement (independent failure domains) | **NOT_MEASURED** | — | no independent hosts |
| 72-hour distributed soak | NOT_MEASURED | — | not run |
| Full Frontier-20 composition matrix | NOT_EXECUTED | — | 15 products conformance-only |
| E22 ENFORCING on the live path | NOT_DEPLOYED | — | gates D/E unmet |
| Independent third-party verification | NOT_MEASURED | — | none |

## Non-claims
No certification, no formal proof, no multi-host/production-enforcement claim, no physical validation.


## Multi-host completion update (2026-10-04)

| Capability | Classification | Evidence | Limitation |
|---|---|---|---|
| Multi-host settlement (4 independent hosts) | **TESTED** | `E26_MULTIHOST_RESULTS.json` | same provider/operator; short run |
| Independent failure domains | **YES** | 4 hosts, 3 distinct kernels | not geographically verified regions |
| Byzantine node cannot manufacture settlement (multi-host) | TESTED | `E26_MULTIHOST_RESULTS.json` | short run |
| Node restart recovery | TESTED | `E26_MULTIHOST_RESULTS.json` | short run |
| Fail-closed protected execution | TESTED | `E26_ENFORCEMENT_RESULTS.json` (14/14) | in-process |
| Canary enforcement | PASS_IN_PROCESS_NOT_DEPLOYED | `E26_ENFORCEMENT_RESULTS.json` | not live |
| Enforcement promotion | REFUSED | `E26_ENFORCEMENT_RESULTS.json` | gates outstanding |
| 72-hour distributed soak | **NOT_MEASURED** | `E26_SOAK_RESULTS.json` | 72h not elapsed |
| Full Frontier-20 composition execution | NOT_EXECUTED | — | 15 products conformance-only |
| Independent third-party verification | NOT_MEASURED | — | none |

**Final E26 status: PARTIAL.**
