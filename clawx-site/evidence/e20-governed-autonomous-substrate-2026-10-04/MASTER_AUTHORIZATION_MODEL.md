# CAIN-42 — Master Authorization Model

**Canonical law (unchanged): NO AUTHORIZATION → NO PROTECTED EXECUTION.**
The E8 authority/action boundary is preserved. The E20 layer added this session *refuses and records*
but never grants.

## Separation laws enforced

`INTELLIGENCE ≠ AUTHORITY · CONSENSUS ≠ AUTHORITY · EVIDENCE ≠ AUTHORITY · VERIFICATION ≠ AUTHORITY ·
TRUST ≠ AUTHORITY · SIMULATION ≠ AUTHORITY · PREDICTION ≠ OBSERVATION · REPUTATION ≠ AUTHORITY ·
OPTIMIZATION ≠ AUTHORITY · LEARNING ≠ AUTHORITY · FEEDBACK ≠ AUTHORITY`

## E20 authorization surfaces

| Surface | File | Enforces |
|---|---|---|
| Governed state | `cain/e20/state/governed_state.py` | authority-bearing components cannot change without an authorization hash |
| Temporal authorization | `cain/e20/temporal_trust/authorization.py` | validity interval, commit-before-use, revocation, no hindsight |
| Capability | `cain/e20/capability.py` | revoked / integrity-changed capability cannot execute; scope ≤ minting authority |
| Delegation | `cain/e20/delegation.py` | subset scopes, inherited principal, depth/fan-out limits, full chain trace |
| Governance guards | `cain/e20/governance.py` | rollback, federation, policy change, cross-tenant, adaptation quorums |

## Not done

The E20 layer is not yet on the live request path. It must be wired behind a feature flag and
re-tested against the live `/fabric/authorize` gate before it can influence production decisions.
