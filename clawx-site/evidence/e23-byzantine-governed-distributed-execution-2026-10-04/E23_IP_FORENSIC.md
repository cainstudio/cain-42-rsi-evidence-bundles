# CAIN-42 E23 — IP Forensic (engineering inventory)

**Engineering analysis only. No patentability or valuation determination. Counsel required for legal conclusions.**

| ID | Mechanism | Source | Evidence | Reproduction complexity |
|---|---|---|---|---|
| E23-IP-01 | Authority conservation engine across a multi-product chain (`AUTHORITY_OUT ⊆ AUTHORITY_IN` with 9 answering fields) | `cain/e23/authority.py` | `E23_FRONTIER_PROOF.json` | MEDIUM |
| E23-IP-02 | Governance lineage graph with orphan/authority-expansion/tenant validation | `cain/e23/lineage.py` | `E23_COMPOSITION_RESULTS.json` | MEDIUM |
| E23-IP-03 | E8↔E22 shadow divergence engine (live, non-blocking, classified) | `cain/e23/shadow.py`, `integration.py` | `E23_SHADOW_LIVE.json` | MEDIUM |
| E23-IP-04 | Five-product governed composition with real product APIs and continuous lineage | `cain/e23/composition.py` | `E23_COMPOSITION_RESULTS.json` | HIGH |
| E23-IP-05 | HMAC-authenticated TCP Byzantine transport with quorum + fault taxonomy | `cain/e23/transport_tcp.py` | `E23_DISTRIBUTED_RESULTS.json` | MEDIUM |
| E23-IP-06 | Replay envelope separating logical / cryptographic / external determinism | `cain/e23/replay.py` | `E23_FRONTIER_PROOF.json` | LOW-MEDIUM |
| E23-IP-07 | Five-phase governed transaction lifecycle with guard requirements | `cain/e23/transaction.py` | `tests/e23/test_e23_core.py` | LOW |
| E23-IP-08 | Clean-room frontier proof verifier (zero CAIN imports) | `verification/e23/cleanroom/verifier.py` | `E23_FRONTIER_PROOF.json` | MEDIUM |
| E23-IP-09 | Invariant family I73–I96 (authority/state/permit/recovery/quorum) | `cain/e23/invariants.py` | `E23_INVARIANTS.json` | MEDIUM |
| E23-IP-10 | Chaos campaign asserting zero unauthorized executions under tested faults | `cain/e23/chaos.py` | `E23_CHAOS_RESULTS.json` | MEDIUM |

Each maps SOURCE → EVIDENCE → TEST. Prior-art search and counsel review are required.
