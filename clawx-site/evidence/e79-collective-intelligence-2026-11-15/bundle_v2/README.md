# CAIN-42 Evolution 79 evidence bundle (v2)

## Verify it yourself

```
python3 -I verify_e79_v2_offline.py . --artifacts .
```

The verifier imports no CAIN code. It recomputes every headline number from the raw
per-task rows in `bench/` and `bench_replication/` and compares them to the signed values.

## What is signed

`evidence_v2.json` holds 20 fields, an Ed25519 signature over a canonical manifest, a
Merkle root over the field hashes, a cross-signed key-rotation statement, and SHA-256
hashes of every artifact listed in the manifest.

## What is not claimed

- No transparency-log entry exists.
- No independent witness signature exists.
- The signing key is self-generated; pin `fingerprint_sha256` out of band before trusting it.
- The remote verification below proves the record is intact on a second host, not that the
  host is independent (same administrative domain).
