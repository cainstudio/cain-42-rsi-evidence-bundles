# E26 — Third-Party Verification Kit

**Status: NOT_OBTAINED.** No independent third party has verified CAIN-42. This kit enables one to do
so reproducibly; until a named external party runs it and signs a report, the classification stays
`NOT_MEASURED`, and it must not be counted as independent verification.

## What an independent verifier receives
- `CAIN42_E26_COMPLETION_EVIDENCE_BUNDLE.json` (this bundle)
- `E26_SETTLEMENT_PROOF.json` (the settlement proof)
- `verifier.py` (zero CAIN imports; recomputes hashes/roots/quorum/lineage/certificate/epistemics)
- `E26_MULTIHOST_RESULTS.json` (4 independent hosts), `E26_FRONTIER_MATRIX_RESULTS.json`,
  `E26_LIVE_ENFORCEMENT_RESULTS.json`, `E26_INVARIANTS.json`, `E26_CHAOS_RESULTS.json`

## Offline verification (no CAIN code, no network needed after download)
```bash
mkdir e26 && cd e26
# download the bundle from any of the three sites, e.g.:
# https://cainstudio.online/proof/bundle/e26-completion-2026-10-04/
python3 -m pip install --quiet cryptography
python3 verifier.py E26_SETTLEMENT_PROOF.json   # expect: E26 SETTLEMENT PROOF VERIFIED
python3 e26_completion_verify.py .              # expect: BUNDLE VERIFIED
```
Negative checks (each MUST fail verification):
- change `settlement.authority_after` → expect authority-expansion failure
- change `settlement.outcome_layer` to `PREDICTED` → expect epistemic failure
- change `settlement.committed_state_root` → expect settlement-root mismatch
- change a lineage `kind` → expect lineage failure
- change the certificate `settlement_root` → expect certificate-binding failure
- corrupt an observation signature → expect signature failure

## What third-party verification would establish (and would not)
- **Would:** that the published proofs reconstruct independently; that tampering is detected; that the
  authority/epistemic/lineage/quorum laws hold for the published settlement.
- **Would not:** that the multi-host hosts are geographically independent; that the system is safe at
  production scale; that any certification applies; that customers exist.

## Attestation block (to be completed by the external verifier)
```
verifier_identity:
organisation:
date:
commit_verified:
settlement_proof:  PASS / FAIL
bundle:            PASS / FAIL
negative_cases:    PASS / FAIL
signature:
```
