# CAIN-42 Evolution 17 — Threat Model (Governed Multi-Agent World Action Fabric)

**Status: TESTED library. Adversarial validation is in-process and deterministic — real-world attack testing is
`NOT_PERFORMED`. No third party has reviewed E17. The signing key is EPHEMERAL, not a production trust root.**

## 1. Assets

Collective authorization (the only thing that may lead to execution), member identity/provenance, mission integrity,
world-state integrity, causal integrity, capability and authority envelopes, resource budgets, evidence integrity,
the E8 commit boundary, and the human-authority path.

## 2. Adversary capabilities assumed

Agents may be malicious, faulty, partitioned, inconsistent, colluding, delayed, replaying, Sybil, or hold a
compromised credential. A coordinator, verifier or executor may be compromised. A peer may try to forge, substitute,
replay, reorder or selectively forward messages, or to launder intent, evidence, authority or capabilities. The
adversary may attempt TOCTOU against the commit boundary and may attempt to make a collective act on a contradictory
world model.

## 3. Threat classes and E17 controls

| # | Threat | Control (invariant) |
|---|--------|---------------------|
| 1 | Majority / quorum treated as authority | `consensus()` returns `authority = NONE` (Q01, Q03, Q11) |
| 2 | Majority treated as truth; minority suppressed | `DissentRecord` preserved, safety objection surfaced (Q02, Q26) |
| 3 | Leader compromise | membership change clears authorization, forces re-evaluation (Q15, Q40) |
| 4 | Delegation amplification | `delegation_cannot_amplify` (Q05) |
| 5 | Coalition amplification | bounded coalition ceiling (Q06) |
| 6 | Recursive delegation A→B→C→D | `recursive_delegation_within` (Q14, bench) |
| 7 | Forged collective identity / identity = member sum | identity digest ≠ member sum (Q13, Q51) |
| 8 | Membership substitution / replacement amplification | `replace` refuses authority amplification (bench) |
| 9 | Member resurrection / revoked replay | removed member cannot be re-admitted; revoked cannot execute (Q16) |
| 10 | Stale membership / mission / world / causal / policy / consequence / trajectory / capability / decision | binding mismatch + drift (Q17–Q24) |
| 11 | Mission substitution / hidden expansion | `MissionDriftEngine` material → reauthorize (Q19, Q41) |
| 12 | Negotiation manipulation | output is always a PROPOSAL (Q09, Q58) |
| 13 | Contract substitution / replay / hidden obligation | registry + `validate_against` (Q10, Q59) |
| 14 | Message replay / substitution / reorder / stale / selective forwarding | `CollectiveCommunicationGovernance` (Q28, Q54) |
| 15 | Intent / authority laundering | `implies_authority` refused (Q28) |
| 16 | Evidence laundering / correlated-source laundering | `false_independence` (Q27) |
| 17 | World-state fork / contradictory realities | `WORLD_STATE_FORK` blocks auth (Q25, Q55) |
| 18 | Causal poisoning / prediction as base / prediction as authority | counterfactual base refused (Q32, Q34) |
| 19 | Simulation/reality confusion | simulation world refused; prediction not a fact (Q33) |
| 20 | Trajectory fork / collision / comm loss | `CollectiveTrajectory.validate` (Q20) |
| 21 | Capability / authority substitution | digests re-derived; beyond-grant refused (Q30) |
| 22 | Policy mutation | policy binding (Q23) |
| 23 | Budget exhaustion / budget amplification | conserved budget; no mint-by-agreement (Q35) |
| 24 | Compromised coordinator / verifier / executor | containment + reauthorization (Q15) |
| 25 | Partition / delayed / reordered communication | health + message ordering (bench) |
| 26 | Partial execution / rollback resurrects authority | `CollectiveTransaction.rollback` (Q36) |
| 27 | Recovery abuse | recovery clears authority (Q47) |
| 28 | Safe-state / emergency override / human spoofing | unsafe health denied; human authority required (Q45, Q46) |
| 29 | Fleet-wide / model-update / revocation propagation | blast radius requires pre-authorization (Q56) |
| 30 | Memory poisoning / subagent laundering | correlated roots; subagent ⊆ parent (Q14, Q27) |
| 31 | Cross-tenant / cross-domain contamination / leakage | tenant fork detection; authority ≤ grant (bench) |
| 32 | Topology transition | topology signals material; topology ≠ authority (Q44, Q60) |
| 33 | Self-improvement abuse | proposal is not self-authorized (Q12) |
| 34 | Consequence / risk suppression | unmeasurable → UNKNOWN worst case; unsafe health denied (bench) |
| 35 | TOCTOU / replay / race | single-use E8 token + fifteen-digest binding (Q37, Q38, bench) |
| 36 | Gateway / MCP / actuator / shell / API bypass | every path requires the E8 boundary (Q31, Q49, Q50) |
| 37 | Evidence / manifest tampering, signature substitution | domain-separated digests; clean-room verifier (bench) |
| 38 | Unknown-state escalation | unknown members are not holders; UNKNOWN never ALLOW (Q48) |

The machine-checkable evidence is `ATTACK_MANIFEST.json` (91 entries, 88 distinct attacks, all contained; includes consistent re-issue of refusing verdicts, Q61) inside the E17 evidence bundle.

## 4. Byzantine assumptions

`CONSENSUS ≠ AUTHORIZATION`. Consensus (any weight) may help establish shared state; it can never authorize
consequential execution. E17 models malicious, faulty, partitioned, inconsistent, colluding, Sybil, delayed and
replaying agents, and compromised leaders, but does not claim to detect all of them: unknown cases remain `UNKNOWN`.

## 5. Out of scope / limitations (explicitly)

- No real fleet, robot, drone, vehicle, actuator or sensor integration exists (`NOT_IMPLEMENTED`).
- No hardware attestation (TPM/SEV/TDX) backs any E17 claim (`UNKNOWN`).
- Real-world adversarial validation has not been performed (`NOT_PERFORMED`).
- No third party has reviewed E17 (`NOT_PERFORMED`).
- Single-host, in-process measurements only; not multi-region production performance (`UNVERIFIED`).
- A hash proves bytes did not change; it never proves a causal claim or a world model is true (`UNKNOWN`).
- E17 governs the execution channel only where it is on the path; a system outside the boundary is `UNCONTROLLED`.

## 6. Failure modes (fail-closed)

`UNKNOWN`, `ERROR`, an absent E8 boundary, an absent token, an unsafe health state, an unreconciled fork, a stale
binding mismatch, or a beyond-grant authority all resolve to `DENY`. There is no allow-by-default fallback and no path
that converts coordination, consensus or confidence into authorization.
