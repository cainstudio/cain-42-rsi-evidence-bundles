# CAIN-42 Evolution 19 — Verification

| Question | Answer | Status |
|---|---|---|
| Is the fabric implemented? | `cain45/l5/autonomy_state.py`, evidence in `cain45/l5/autonomy_evidence.py` | IMPLEMENTED |
| Do the invariants hold? | 108 G-invariants, executed against the real code | TESTED |
| Are attacks contained? | 189 bench entries (177 distinct), each asserting a specific refusal | TESTED |
| Would the bench notice a broken defense? | mutation self-test: 4 defenses removed one at a time; each drops bench and invariant counts | TESTED |
| Does the end-to-end loop work? | 19 stages incl. world change, invalidation, prediction error, degraded autonomy, recovery, re-authorization; 20 stage attacks caught | TESTED (execution SIMULATED) |
| Can a third party check the bundle without our code? | `verify_e19.py` (stdlib + cryptography): re-hashes files, recomputes digests, re-derives authority, levels and invalidations, verifies signatures; tamper tests re-seal the bundle with a fresh key and the semantic checks still fail | REPRODUCIBLE |
| Is it hosted / in production? | no | NOT IMPLEMENTED |
| Does it control vehicles, drones or robots, or guarantee physical safety? | no | NOT IMPLEMENTED |
| Are beliefs/outcomes true? | the fabric governs claims; it does not know the world | UNKNOWN |
| Hardware attestation | none | UNKNOWN |
| Multi-host behaviour | only single-host, in-process runs | UNVERIFIED |
| Third-party review | none | NOT THIRD-PARTY VERIFIED |

The signing key on the bundle is EPHEMERAL: it proves the files were produced together, not who produced them. The
public claim is signed separately by the operator's evidence-root key in the claims registry.
