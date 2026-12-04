# CAIN-42 RSI evidence hub

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

One index for the record-level RSI evidence published on GitHub. Every repository ships its
bundles, its own standalone verifier, a manifest and a Merkle root. Nothing here is claimed
beyond what its verifier checks.

## Repositories

| repo | evidence | finding |
|---|---|---|
| `cain-42-rsi-representation-capacity` | REP-2 + CAP-1 | depth-2 pairs beat depth-3 chunks at matched size; capacity is the lever |
| `cain-42-rsi-loop-capacity` | LOOP-1 | the loop compounds over frozen; selection does not beat random |
| `cain-42-superorganism-replication` | E356R | scoped collective correctness replicates 43/48 vs 0/48 (p=1.14e-13) |
| `cain-42-name-evidence` | NAME-1 + packet | scoped superorganism supported; AGI not established (ARC-AGI-2 0/120) |
| `cain-42-rsi-filled-memory` | CAPX-1 | 872 stored behaviours, sealed primary 0.628 vs 0.138 at 264 |
| `cain-42-model-rsi-repairs` | 240 repairs | 240/240 independently verified, $0.2484 spent |
| `cain-42-rsi-unsealed-evidence` | 21 bundles | unsealed but verifier-passing record-level evidence; 3 excluded |
| `cain-42-rsi-task-distribution` | DIST-1 + DIST-2 + COST-1 | required = max(16, 8+k); 90% costs 32 via reuse vs 80 via capacity (2.5x) |

## Model-test campaign: BLOCKED (billing)

The follow-up campaign (model-authored regression tests) could not start: the Anthropic key
returned **HTTP 400 — credit balance is too low**. The prior 240-repair campaign spent the
remaining **$0.2484**. This is recorded in `BLOCKED_MODEL_TESTS.json`; it is a billing blocker,
not a code or verification failure. Top up the key to resume.

## Verify

Each repo is self-verifying (`python3 verify_all.py` or its named verifier). This hub's own
manifest and Merkle root are in `MANIFEST.json` / `MERKLE_ROOT.txt`.
