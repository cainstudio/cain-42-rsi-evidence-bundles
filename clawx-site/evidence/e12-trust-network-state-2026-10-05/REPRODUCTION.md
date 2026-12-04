# CAIN-42 E12 — signed trust-network state (v2)

**Classification: IMPLEMENTED, TESTED (library); NOT DEPLOYED**

## Verify this bundle

    # from this directory's parent, after downloading the bundle and the publisher attestation
    python3 verify_publisher.py e12-trust-network-state-2026-10-05 e12-trust-network-state-2026-10-05.attestation.json \
      && python3 e12-trust-network-state-2026-10-05/verify_e12.py.txt e12-trust-network-state-2026-10-05

`verify_publisher.py` proves the bytes are exactly what the pinned CAIN publisher key signed.
`verify_e12.py.txt` has zero CAIN imports (standard library + `cryptography`). It recomputes the published
artifacts and re-hashes every file. Both must pass.

## What it proves / does not prove

- Proves: the published artifacts are internally consistent under the rules in the bundle's spec, and were
  published by CAIN's key.
- Does NOT prove: independent (third-party) verification. The publisher key and the verifier are CAIN's own.
