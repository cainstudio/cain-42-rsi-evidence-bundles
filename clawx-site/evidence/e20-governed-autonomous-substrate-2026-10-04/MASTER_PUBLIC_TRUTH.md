# CAIN-42 — Master Public Truth

**Rule:** every public claim maps CLAIM → IMPLEMENTATION → TEST → EVIDENCE → STATUS → LIMITATION.
Truth is a security feature. HTTP 200 is reachability, never correctness.

## Live state (measured 2026-10-04)

| Surface | Probe | Reading | Meaning |
|---|---|---|---|
| cainstudio.online | `GET /` | 200 | reachable |
| mcpgate.online | `GET /` | 200 | reachable |
| clawx.click | `GET /` | 200 | reachable |
| live-cluster health | `GET /api/v1/live-cluster/health` | 200 | endpoint responds |
| Frontier-20 products | 20 × `/fabric/<p>/status` | 200 / `operational` | reachable + self-reported operational |
| E20 substrate | `pytest tests/e20` | 42 passed | unit/integration tests |

Evidence: `artifacts/maximum-evolution/PUBLIC_TRUTH_RESULTS.json`, `artifacts/e20/E20_FLEET_EVIDENCE.json`.

## Claim register (E20 additions)

| Claim | Status | Evidence | Limitation |
|---|---|---|---|
| All 20 Frontier products reachable on the live cluster | OBSERVED | `E20_FLEET_EVIDENCE.json` | reachability only |
| 20/20 report `operational` | OBSERVED | `E20_FLEET_EVIDENCE.json` | status is self-reported by each product |
| E20 temporal authorization cannot outlive its validity interval | TESTED | `E20_TEMPORAL_RESULTS.json` | runtime checks, not a proof |
| E20 invariants I13–I26 hold | TESTED | `E20_FORMAL_INVARIANTS.json` | runtime checks, not a proof |
| E20 composition paths work end-to-end | UNKNOWN | none | `NOT_EXECUTED` |
| Hardware-rooted enforcement (DPU / CXL / HSM) | UNKNOWN | none | no physical silicon on this host |
| Performance SLOs | UNKNOWN | none | `NOT_MEASURED` |

## Explicit non-claims

- No SOC 2 / ISO 27001 / FedRAMP / NIST certification exists; any control similarity is a *mapping*, not an audit.
- No independent third-party verification of this session's results.
- No physical-world validation; kinematics and silicon are simulated or emulated.
- No claim that a passing test guarantees universal safety; it evidences the tested behaviour only.
