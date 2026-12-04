# CAIN-42 E22 — Public Truth

Categories are never collapsed. Evidence in `artifacts/e22/`.

| Claim | Status | Evidence | Limitation |
|---|---|---|---|
| RIG→OpenShell composition executes real governed code | TESTED | `E22_COMPOSITION_RESULTS.json` | in-process product modules |
| Single-use permits cannot replay | TESTED | `E22_GATE_RESULTS.json` | in-process ledger |
| Stale state cannot authorize execution (ENFORCING) | TESTED | `E22_GATE_RESULTS.json` | in-process |
| Invariants I51–I72 | TESTED | `E22_SECURITY_RESULTS.json` | runtime checks |
| Byzantine transport faults detected | TESTED | `E22_BYZANTINE_RESULTS.json` | multi-process same host |
| Byzantine recovery attacks caught | TESTED | `E22_RECOVERY_RESULTS.json` | in-process |
| Chaos scenarios contained | TESTED | `E22_CHAOS_RESULTS.json` | in-process |
| Control-plane latency measured | TESTED | `E22_PERFORMANCE_RESULTS.json` | consensus/data plane not measured |
| Independent clean-room verification of execution proof | TESTED | `E22_EXECUTION_PROOF.json` | same algorithms re-implemented |
| **E22 on the live authorization path** | **NOT_DEPLOYED** | — | feature-flagged; not enabled |
| Multi-host Byzantine transport | NOT_MEASURED | — | no multi-host infra |
| Canonical 5-product composition | NOT_EXECUTED | — | only RIG→OpenShell ran |
| Distributed soak | NOT_MEASURED | — | — |

## Non-claims
No certification, no third-party verification, no formal proof, no physical/hardware validation.
