# E121 Verification Report

**Method:** each published bundle is copied to an empty directory and its own verifier is run with
`python3 -I`; headline metrics are recomputed from raw rows.

| Bundle | Verifier | Recomputed |
|---|---|---|
| E118 | rc=0, 26/26 checks passed | gain +0.7361 |
| E119 | rc=0, 16/16 checks passed | gain +0.6667; 8 macros |

This is same-project clean-copy verification on the same host. It is **not** an external review.

## Six-hour

State **RUNNING**, journal events **4145**, passed **False**.
If it is not PASS, the gate is not PASS.

## E120 dependency

E120 status **PENDING**; bundles `[]`. E121 does not claim G4/G5 until E120's raw
evidence is merged and re-verified.
