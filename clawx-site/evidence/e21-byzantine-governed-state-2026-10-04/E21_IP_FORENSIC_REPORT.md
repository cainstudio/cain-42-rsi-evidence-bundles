# CAIN-42 E21 — IP Forensic Report (engineering inventory)

**Engineering inventory only. No novelty or patentability determination. No legal conclusions.**
Source of truth: `artifacts/e21/` and the code paths below.

| ID | Category | Candidate | Source | Evidence |
|---|---|---|---|---|
| E21-IP-01 | DISTRIBUTED-SYSTEMS | Governed state transition as a first-class verifiable object (34 bound fields → one transition hash) | `cain/e21/transitions.py` | `E21_GATE_RESULTS.json` |
| E21-IP-02 | CRYPTOGRAPHIC | Domain-separated hierarchical 14-root state commitment with per-dimension change tracking | `cain/e21/roots.py` | `E21_STATE_PROOF.json` |
| E21-IP-03 | GOVERNANCE | Deterministic 14-stage transition validation pipeline with machine-readable rejection codes | `cain/e21/validation.py` | `E21_GATE_RESULTS.json` |
| E21-IP-04 | CRYPTOGRAPHIC | Quorum certificate that commits to the transition + witness (not just to "something") | `cain/e21/certificates.py` | `E21_GATE_RESULTS.json` |
| E21-IP-05 | EVIDENCE | Transition witness enabling independent reproduction without trusting the runtime | `cain/e21/witness.py` | `E21_STATE_PROOF.json` |
| E21-IP-06 | DISTRIBUTED-SYSTEMS | Deterministic distributed replay with differential replica agreement + earliest-divergence detection | `cain/e21/replay.py`, `cain/e21/divergence.py` | `E21_REPLAY_RESULTS.json`, `E21_DIVERGENCE_RESULTS.json` |
| E21-IP-07 | SECURITY | Byzantine state lab: valid signature over an invalid transition is refused by governance | `cain/e21/byzantine.py` | `E21_BYZANTINE_RESULTS.json` |
| E21-IP-08 | GOVERNANCE | Lifecycle machine where no failure state can reach EXECUTABLE and EXECUTABLE requires quorum+authorization | `cain/e21/machine.py` | `tests/e21/test_e21_state.py` |
| E21-IP-09 | COMPOSITION | Composition state machine chaining product roots with a terminal-authorization requirement | `cain/e21/composition.py` | structural self-test |
| E21-IP-10 | EVIDENCE | Runtime invariant suite I27–I50 for state-transition authority non-escalation | `cain/e21/invariants.py` | `E21_INVARIANTS.json` |

Each candidate maps SOURCE → TEST → EVIDENCE. Prior-art search and counsel review are required
before any legal characterization.
