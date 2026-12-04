# E22 — Independent (cross-language) reproduction

**Status: separate implementation, different language/runtime — NOT third-party validation.**

## What was done

A second verifier for the E22 portable bundle was written in **Go** (`independent/go/e22verify/main.go`),
using only the Go standard library (`crypto/ed25519`, `crypto/sha256`, `encoding/json`). It does not
import or call any CAIN code and has zero external module dependencies (`go.mod` has no `require`).

It re-implements the protocol independently: canonical sorted-key compact JSON, domain-separated
SHA-256, Ed25519 signature checks, object-digest recomputation, and cross-object bindings
(claim↔proof, authorization↔grant, receipt↔authorization, certificate↔claim/proof, evidence chain).

## Result

| Artifact | Python clean-room (`verify_e22.py`) | Go independent (`e22verify`) |
|---|---|---|
| Real E22 bundle | `VALID` (64 checks) | `VALID` (40 checks) |
| Tampered evidence | INVALID | INVALID (`EVIDENCE_INTEGRITY_MISMATCH`, `EVIDENCE_SIGNATURE`) |
| Authority-granting certificate | INVALID | INVALID (`CERTIFICATE_GRANTS_AUTHORITY`) |

**Differential agreement: yes, on the valid package and on tampering.**

Reproduce:
```
cd independent/go/e22verify && go build -o e22verify .
./e22verify ../../../artifacts/e22/mvp/CAIN42_EVO22_MVP_BUNDLE/bundle.json
```

Test: `tests/test_cain42_e22c_independent_go.py` (skips if the Go toolchain is absent).

## Honest classification

This is a **materially stronger independence test** than a second Python re-implementation: the
language, runtime, JSON serializer and cryptography libraries differ, so a common implementation bug is
far less likely to reproduce the same result. It is still **same-project**, therefore the correct label
is `INDEPENDENTLY REPRODUCED (separate implementation, same project)` — **not** `INDEPENDENTLY VERIFIED`
(which requires a genuine third party). No third-party validation exists.
