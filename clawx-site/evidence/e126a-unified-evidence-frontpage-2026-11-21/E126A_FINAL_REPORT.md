# E126.a Final Report

**Entity:** FIRME AI CORPORATION · **System:** CAIN-42
**Baseline:** E125 `4df98c0ea`; E126 implementation `603925c5e`
**E126.a source commit:** `1167c4d7d` (bundle built after this commit)
**AGI status:** **NOT ACHIEVED**

## 1. What changed

- Added one canonical public registry: `cain/evidence/public_registry/e126a_registry.json`
  (21 records, scientific status separate from evidence integrity).
- Replaced the identical generic E126 first screen on all three homepages with three distinct,
  registry-driven first screens:
  - **CAIN Studio** — governed AGI research, six dimensions, strongest evidence, limitations.
  - **MCPGate** — authorization architecture, eight governance capabilities, test scope.
  - **ClawX** — evidence registry, status counts, priority records, direct evidence links.
- Added E126.a tests, an offline verifier, a 32-gate matrix, claim lineage, architecture and a
  reproducible evidence bundle.
- Added no new authorization path, no router change, no secret, no remote script.

## 2. Files changed

```
cain/evidence/public_registry/e126a_registry.json
cain/evidence/public_registry/README.md
scripts/e126a/build_registry.py
scripts/e126a/build_frontpages.py
scripts/e126a/build_e126a_evidence.py
scripts/e126a/verify_e126a_offline.py
tests/test_e126a_frontpages.py
platform-gateway/frontend/index.html
platform-gateway/frontend/mcpgate_home.html
clawx-site/index.html
docs/evolution-126a/**
clawx-site/evidence/e126a-unified-evidence-frontpage-2026-11-21/**
platform-gateway/frontend/proof/bundle/e126a-unified-evidence-frontpage-2026-11-21/**
cainstudio-homepage/evidence/e126a-unified-evidence-frontpage-2026-11-21/**
```

## 3. Canonical evidence

The registry contains 21 records across generalization, continual learning, causal reasoning,
transfer, discovery, collective intelligence, neural adaptation, self-improvement, long-horizon
work, governance, external benchmarks and historical claims. Every record has a claim ID, source
paths, SHA-256, bundle, verifier, preregistration, sample size, limitations and supersession status.

## 4. E125 integration

E125 is represented with its actual values and limitations: B+C 112/120 vs 98/120 (p=0.00131),
category E 0.000, continual 0.6905 vs 0.6857 (p=0.77), causal active tied random, transfer no
accuracy advantage, adaptation forgetting, mission 301.77 s.

## 5. E126 integration

E126 is **PARTIAL** and its failures are visible:
- Novel environments 87.0% vs 61.0% E125 engine (p=3e-8), but vs retrieval 78.0% p=0.0636.
- Continual learning 69.6% vs 83.3% no-memory — FAIL.
- Active causal selection MAE 0.0127 vs random 0.0002 — FAIL; counterfactuals implemented.
- Transfer +12.5 points on applied pathways, 0 false accepts — PASS.
- Collective 69.0% vs 51.4% best single, 0/500 Byzantine flips — PASS.
- Discovery 8 cycles, 2 independent reproductions — PASS.
- Self-improvement 40 evaluated, 0 promoted, 4 refused — PASS.
- Adaptation target 0.5417 vs frozen 0.25, but control 0.375 → 0.0 — FAIL on retention.
- Mission 903.67 s, 10,197 tasks, 8,517 productive, 1,680 errors, 0 repeats — PARTIAL.
- Governance 3 processes, 0 unauthorized, 0 post-fence — PASS on one host.

## 6. Contradictions resolved

- E124.1 SWE-bench 189/486 is a stale snapshot; current official-report union is 257/500. Marked
  INTERIM, not an official leaderboard position.
- 12-hour mission: elapsed time supported; productive diversity PARTIAL.
- 48-hour soak: the 2026-11-15 PBFT safety incident means it must not be claimed as passed.
- AGI/Proto-VAGI taglines always carry AGI NOT ACHIEVED.
- Verifier success is separate from scientific success.

## 7. Tests and verifier

- `tests/test_e126a_frontpages.py`: **12 passed, 1 skipped** (bundle test), 0 failed.
- E126 bundle verifier: **66/66**.
- E126.a verifier: see `VERIFY.txt`; it checks the manifest, registry hashes, three distinct
  headlines, AGI disclosure, 32 gates, tests, lineage and priority metrics.
- Screenshots/Lighthouse: **BLOCKED** — browser disconnected.
- Production deployment: **BLOCKED** — no authorized deployment performed.

## 8. Deployment status

Local source files are updated. No live production page is claimed. Public URLs:
`https://cainstudio.online/`, `https://mcpgate.online/`, `https://clawx.click/` — **not verified
after deployment because deployment did not run**.

## 9. Gate matrix

**26 PASS / 3 PARTIAL / 3 BLOCKED / 0 FAIL (32)**. The blocked gates are mobile render, desktop
live render/screenshots, production build, and production deployment. Static responsive and
accessibility checks pass; they are not substituted for a browser render.

## 10. Remaining blockers

AGI not achieved; E126 persistent learning failed; active causal selection failed; novel-environment
H1 missed p<0.05; adaptation retention failed; no six-hour mission; no external benchmark; no
external reviewer; browser rendering and production deployment blocked.

## 11. AGI statement

**AGI STATUS: NOT ACHIEVED.** CAIN-42 is a governed AGI research platform investigating measurable
intelligence behaviours. A verified evidence bundle, a passing test suite or a signed receipt does
not establish AGI or scientific certification.
