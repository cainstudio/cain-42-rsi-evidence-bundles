# CAIN-42 — Master IP Analysis (engineering register)

**This is an engineering inventory, not legal advice. No claim of patentability or novelty is made.**
Six candidates map to real source in this session's implementation. Full machine-readable register:
`artifacts/maximum-evolution/IP_REGISTER.json`.

| ID | Mechanism | Source | Test | Reproduction difficulty |
|---|---|---|---|---|
| E20-IP-001 | Hash-chained governed state with atomic fact-layer non-collapse | `cain/e20/state/governed_state.py` | `tests/e20/test_e20_state.py` | MEDIUM |
| E20-IP-002 | Temporal authorization replay with hindsight isolation | `cain/e20/temporal_trust/authorization.py` | `tests/e20/test_e20_temporal.py` | MEDIUM |
| E20-IP-003 | Attenuating temporal delegation graph with principal trace + depth/fan-out limits | `cain/e20/delegation.py` | `tests/e20/test_e20_invariants.py` | MEDIUM |
| E20-IP-004 | Five-layer fact segregation with verification-gated certainty promotion | `cain/e20/evidence_quality.py` + state | `tests/e20/test_e20_invariants.py` | MEDIUM |
| E20-IP-005 | Live fleet evidence bundle with cryptographic reachability ledger | `cain/e20/fleet.py` | `tests/e20/test_e20_fleet.py` | LOW |
| E20-IP-006 | Runtime invariant suite I13–I26 for authority non-escalation | `cain/e20/formal/invariants.py` | `tests/e20/test_e20_invariants.py` | HIGH |

Each candidate maps `SOURCE → TEST → EVIDENCE` (`artifacts/e20/*`, `artifacts/maximum-evolution/*`).

## Honest caveats

- "Original code" ≠ novel. Prior art was not searched; counsel must assess.
- Reproduction difficulty is an engineering estimate (integration, distributed-state and adversarial
  depth), never a line-of-code or file-count score.
- No commercial valuation is derived from these candidates.
