# E20 — Governed Autonomous Intelligence Substrate (evidence bundle)

Generated 2026-10-04. This bundle records the E20 substrate implementation and the live Frontier-20
fleet evidence. It is honest by construction:

* the Frontier-20 probe records **reachability**, not correctness;
* E20 formal invariants are **runtime checks**, not machine proofs;
* performance, chaos and composition execution are **NOT_MEASURED**.

Verify integrity offline (no CAIN imports):

    python3 e20_bundle_verify.py .
