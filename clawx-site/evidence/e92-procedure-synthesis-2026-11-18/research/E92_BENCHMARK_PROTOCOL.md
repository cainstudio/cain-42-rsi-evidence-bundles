# E92 Benchmark Protocol

Three constructed families: `reconcile`, `noisy_select`, `staged_repair`.

- 40 dev + 20 val + 100 counterexample + 40 promotion-heldout + 40 final-heldout tasks per family on seed 920; replication on seed 921.
- Arms: D governed no synthesis; G selection from an empty repertoire for these families; F best fixed; G2 synthesis.
- Matched task information, tools, budget and checker.
- Primary outcome: final-heldout acceptance.
- Paired exact McNemar; alpha 0.05; no optional stopping.
- No hidden answer is passed to a procedure; the checker is the only acceptance authority.
