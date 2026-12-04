# E30 — IP Forensic Ledger (engineering classification only)

**No patentability, novelty, or freedom-to-operate conclusion.** Prior art is crowded (federated identity,
OAuth/OIDC, Zero Trust, PKI, capability systems, verifiable credentials, remote attestation, service
meshes, distributed authorization, A2A/MCP).

| ID | Mechanism | Classification | Technical effect | Reproduction | Design-around |
|---|---|---|---|---|---|
| E30-M01 | **Authority-non-transfer federation** (remote trust/assurance/verification influence local governance but never become local authority) | POTENTIAL_NOVEL_SYSTEM / REQUIRES_LEGAL_REVIEW | `NO_LOCAL_AUTHORITY` denies even with valid remote evidence | HIGH | MEDIUM — federated policy engines exist but rarely bind non-transfer as a hard invariant |
| E30-M02 | **Deterministic cross-domain policy intersection** | KNOWN_COMBINATION | a single decision over domain A ∧ domain B ∧ control ∧ assurance ∧ trust ∧ risk | MED-HIGH | HIGH — policy intersection is standard |
| E30-M03 | **Portable control across domains** with independence-aware receiving-domain review | POTENTIAL_NOVEL_MECHANISM / REQUIRES_LEGAL_REVIEW | receiving domain decides locally; correlated verifiers insufficient | HIGH | MEDIUM |
| E30-M04 | **Cross-domain revocation propagation** with CONFIRMED/UNVERIFIED/CONFLICTED/NOT_LISTED | KNOWN_COMBINATION | unverified revocation → REVERIFY, never silent VALID | MED | HIGH — CRL/OCSP-like |
| E30-M05 | **GovernancePathProof** (why permitted by this domain at this time) | POTENTIAL_NOVEL_MECHANISM | replayable cross-domain decision explanation; grants no authority | MED-HIGH | MEDIUM |
| E30-M06 | **DomainGate enforcement** at the real boundary | ARCHITECTURAL_INTEGRATION | revocation blocks execution | HIGH | HIGH |
| E30-M07 | **Cross-domain dispute** (append-only) | KNOWN | disputes never disappear | LOW-MED | HIGH |
| E30-M08 | **Epoch-bound cross-domain contract** / supersession | KNOWN_COMBINATION | no silent epoch inheritance | LOW | HIGH |

## Honest conclusion
- The candidate differentiators are **M01** and **M03** (authority non-transfer + portable control with
  local, independence-aware acceptance). Everything else is a known combination.
- **If CAIN disappeared**, most of E30 could be reconstructed from public concepts (federated authz +
  capability tokens + CRL-like revocation); the narrow difficulty is enforcing *non-transfer* as a hard,
  testable invariant across a portable control object.
- **Moat: WEAK–MODERATE.** Strongest assets are the enforced invariant and the accumulated evidence, not
  algorithmic novelty or secrecy.
- **Protection strategy (engineering view):** open the CATCP/cross-domain schemas + conformance; keep the
  enforcement integration and operational tuning proprietary; flag M01/M03/M05 for professional IP review.

## Clean-room status
Requested by E30 §34: a cross-domain clean-room implementation. A **Python** zero-CAIN verifier exists
(`verification/govdomain/cleanroom/verify_e30.py`, returns ALLOW and rejects tampering). A **Go**
cross-domain verifier is **not built** — this is the single highest-value E30 follow-up.
