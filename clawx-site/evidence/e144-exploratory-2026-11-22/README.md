# CAIN-42 E144 — Exploratory Organism Suite (O1–O6)

**FIRME AI CORPORATION · CAIN-42 · E144 · packaged 2026-11-22T13:53:58Z**

**EXPLORATORY. Not the confirmatory H1–H3 analysis. AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · neural weights
modified: NO · model calls: 0 · paid API: $0.00 · independent reproductions: 0.**

Preregistered before their data existed in `E144_PREREGISTRATION_AMENDMENT_1.md` (O1–O5) and
`E144_PREREGISTRATION_AMENDMENT_2.md` (O6). These rows do not enter the Holm-corrected confirmatory family.

## Findings, including the retraction

- **O1 world model:** aligned transfer was worse than scratch on prediction (-0.00893625);
  it beat the no-model control (0.520833333). Aligned and naive transfer were
  identical on every instance because the alignment step fell back to index mapping. Negative.
- **O2 capability transfer:** the selected capability was -0.002571333 below the
  default mix; it beat random (0.093213417), retrieval-only and the ablated model.
  Negative as a transfer gain.
- **O3 research memory:** outcome memory vs none -0.004093389 (not supported); it beat
  retrieval-only. Null.
- **O4 causal discovery:** the first unmatched positive is **retracted**. Discovery recovered
  0.597222 exact vs 0.027778 for an unmatched random arm;
  with the preregistered matched-budget random arm, random recovered 0.833333 and
  discovery 0.597222 → NOT SUPPORTED (treatment worse).
  Both rows and the correction are in `E144_ORGANISM.json` under `corrections`. Negative.
- **O5 verified collective:** the collective lost to the compute-matched single by
  -0.05682725; the independent verifier rejected
  2 specialist claims. Negative.
- **O6 mathematical law discovery:** recovered quadratic laws predicted held-out evaluations
  (SUPPORTED); active query design tied 6 random queries
  (exact 1.0 vs 1.0). Positive for fitting, not for active design.

## Verify

```bash
python3 -I verify_e144_exploratory.py .
python3 -I verify_e144_organism.py .
python3 -I verify_e144_math.py .
```

The first checks this package's SHA-256 manifest, Merkle root and Ed25519 signature. The other two recompute every
study summary from the raw rows. The key is self-generated: a valid signature means the record is unchanged since
signing, not who produced it. Constructed E142 environments; same team wrote environments, studies and verifiers.
