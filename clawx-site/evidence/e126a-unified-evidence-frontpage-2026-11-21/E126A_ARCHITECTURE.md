# E126.a Architecture — One Evidence Registry, Three First Screens

## Data flow

```
artifacts/e125/**, artifacts/e126/**
        │
        ▼
scripts/e126a/build_registry.py
        │  reads results, hashes files, separates scientific status from integrity
        ▼
cain/evidence/public_registry/e126a_registry.json   (canonical source of truth)
        │
        ▼
scripts/e126a/build_frontpages.py
        │  one deterministic generator, three templates
        ├── CAIN Studio  → research first screen
        ├── MCPGate      → governance first screen
        └── ClawX        → evidence-registry first screen
        │
        ▼
scripts/e126a/build_e126a_evidence.py
        │  bundle + MANIFEST + SHA256SUMS + VERIFY.txt
        ▼
E126A_OFFLINE_VERIFIER.py   (stdlib only, no CAIN imports)
```

## Status model

Every registry record has **two** independent fields:

- `scientific_status`: PASS / PARTIAL / FAIL / BLOCKED / RUNNING / NOT_TESTED / SUPERSEDED / INTERIM
- `integrity_status`: PASS / PARTIAL / FAIL / BLOCKED

A verified manifest does not turn a FAIL into a PASS. AGI status is `NOT ACHIEVED` at the registry
and on every first screen.

## Failure behavior

The pages are **static verified snapshots** dated 2026-11-21. They do not fetch a live metric feed,
so there is no live endpoint that can fabricate or silently change a number. A stale snapshot can
still be stale; it is labelled with its date and the canonical registry.

## Security

- Read-only static HTML; no client-side trust in unsigned claims.
- No private keys, tokens, `eval`, or remote scripts in the new sections.
- Metrics are generated from files, not typed by hand.
- No router, authorization, MCPGate enforcement, or evidence-store changes.
- The registry is read-only to visitors.

## Responsive and accessibility

`clamp()` typography, `auto-fit` grids, `overflow-x:auto` tables, semantic `h1`/`section`/`table`
captions, `aria-label` on each section, text status labels as well as color. Browser/Lighthouse
rendering is **BLOCKED** because no desktop browser is connected; static checks pass.
