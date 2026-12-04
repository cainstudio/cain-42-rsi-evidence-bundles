# E26 — Reproduction Complexity

Complexity only counts when it is **essential**. LOC, file count and product count contribute zero.

| Dimension | Measure | Kind |
|---|---|---|
| New invariants | I131–I160 (30) | ESSENTIAL |
| Settlement construction laws | 15 refusal conditions | ESSENTIAL |
| Cryptographic bindings | Ed25519 observations/certificates, canonical settlement root, lineage hash, quorum cert | ESSENTIAL |
| Distributed transitions | PROPOSED→…→SETTLED + 4 terminal failures | ESSENTIAL |
| Failure handling | missing/delayed/conflicting/duplicate/reordered/stale/forged/replayed/equivocation | ESSENTIAL |
| Reconciliation rules | 10 conflict classes, evidence/independence ranking, ties escalate | ESSENTIAL |
| Authority accounting | double-entry conservation proof | ESSENTIAL |
| Clean-room verification | zero-import reconstruction, positive+negative | ESSENTIAL |
| Negative knowledge | NK-24…NK-50 | ESSENTIAL |
| Product count / LOC | large | ACCIDENTAL |

## What makes reproduction genuinely hard
1. **Construction is refuse-only.** A settlement that violates a law cannot be *built* — the refusals,
   not the happy path, are the asset.
2. **Cross-layer agreement.** settlement root, authority delta, lineage hash, certificate and clean-room
   verifier must all agree or verification fails.
3. **Epistemic discipline.** quorum can never upgrade predicted/simulated/unknown to observed; an
   adversary cannot "win" by quantity.

## Not a moat
Multi-process-on-one-host, reachability, and raw counts. True multi-host is NOT_MEASURED.
