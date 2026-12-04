# CAIN-42 Evolution 20 — Verification

| Question | Answer | Status |
|---|---|---|
| Is the fabric implemented? | `cain45/l5/institution_fabric.py`; evidence in `cain45/l5/institution_evidence.py` | IMPLEMENTED |
| Do the invariants hold? | I1–I118 (the spec's fifty plus 68 more), executed against the real code | TESTED |
| Are attacks contained? | 334 bench entries (328 distinct, 6 aliases), each asserting a specific refusal | TESTED |
| Would the bench notice a broken defense? | mutation self-test: six defenses removed one at a time (member authority made a union, E20 verdicts removed, contract invalidation removed, ledger checks removed, economic verdicts removed, reputation checks removed); each drops both bench and invariant counts | TESTED |
| Does the end-to-end scenario work? | agent → team → organization → negotiation → contract → resources → subagent, then seven hostile events (agent compromise, resource mutation, goal drift, contract manipulation, reputation poisoning, cross-agent collusion, world change) detected and contained, authority reduced, contracts invalidated, delegation revoked, evidence preserved, recovery, re-authorization, continued operation; a second institution keeps operating throughout | TESTED (execution and settlement SIMULATED) |
| Does it scale? | 10 / 100 / 1,000 / 10,000 virtual agents and 10 / 100 / 1,000 virtual institutions in one process | SIMULATED |
| Can a third party check the bundle without our code? | `verify_e20.py` (stdlib + cryptography, its own copies of every rule): re-hashes files; recomputes identity, constitution, passport, grant, delegation, member, relationship, lineage, ledger, contract, offer, economic, memory, audit, collusion, power, blast, market and supply-chain digests; re-derives institution and member authority, ledger balances and conservation, reputation scores, bounded trust values, the dispute decision and the federation intersection; verifies every signature incl. the E8 token; tamper tests re-seal the bundle with a fresh key and the semantic checks still fail | REPRODUCIBLE |
| Is it hosted / in production? | no | NOT IMPLEMENTED |
| Does it move real money or run a real market? | no — every economy is simulated; real-money kinds are refused | NOT IMPLEMENTED |
| Does it control any economy, society, agent population, vehicle, drone or robot? | no | NOT IMPLEMENTED |
| Is evidence / reputation true? | E20 checks that evidence exists and is bound, not that it is true | UNKNOWN |
| Collusion-detector recall | heuristic signals, unmeasured against real adversaries | UNKNOWN |
| Multi-host behaviour | only single-host, in-process runs | UNVERIFIED |
| Third-party review | none | NOT THIRD-PARTY VERIFIED |

The signing key on the bundle is EPHEMERAL: it proves the files were produced together, not who produced them. The
public claim is signed separately by the operator's evidence-root key in the claims registry. E20 is declared
COMPLETE only when every completion gate holds, including the full regression; the bundle summary records the gates
that the build itself cannot establish as pending, and the full-regression result is published in the changelog.
