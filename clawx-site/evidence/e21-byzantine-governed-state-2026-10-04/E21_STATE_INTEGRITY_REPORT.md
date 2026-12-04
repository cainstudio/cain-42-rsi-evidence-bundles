# CAIN-42 E21 — State Integrity Report

| Property | Mechanism | Evidence |
|---|---|---|
| Parent-state binding | `transition.parent_state_root` must equal the committed root | I29, replay `failure_at` |
| Root continuity | every successor links to its predecessor by hash | I28 |
| Deterministic evaluation | same transition + context → identical result | I31, gate `transitions` |
| Historical immutability | recomputation rejects altered history | I42 |
| Divergence detection | earliest divergent index returned | `E21_DIVERGENCE_RESULTS.json` |
| No silent rewrite | transitions append; nonce reuse and duplicate ids refused | I30, machine |

Measured: 1,000-step chain, deterministic; 24/24 invariants I27–I50.
Limitation: in-process; multi-host state reconciliation NOT_MEASURED.
