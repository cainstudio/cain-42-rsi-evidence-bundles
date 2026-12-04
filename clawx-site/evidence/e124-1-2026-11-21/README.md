# E124.1 — evidence bundle

Published evidence for the CAIN-42 E124 increment. **AGI status: NOT ACHIEVED.**

## Verify offline (no CAIN imports)
```
python3 verify_e124_1_offline.py .
```

## What is inside
- `evidence.json` — the recomputed summary (resolved, evaluated, campaign, gates, mission, replay)
- `raw/` — raw official harness reports, batch inputs, campaign predictions and the frozen pre-registration
- `manifest.json` — SHA-256 for every file
- `verify_e124_1_offline.py` — stdlib-only re-computation; fails closed

## Reproduction
- Pre-registration was frozen before generation: `raw/campaign21_preregistration.json`
- Official verdicts come from the SWE-bench Verified harness run locally; they are self-run, not a
  submission accepted by the public leaderboard.
- Research gates are constructed internal experiments; they are labelled as such and are not
  external benchmarks.

## Limits
- No third-party audit, no external human review.
- A benchmark position is not intelligence.
- E123 G11 (12 h wall-clock), G18 (independent human review) and G19 (separate admin domain)
  remain BLOCKED unless this bundle contains the evidence.
