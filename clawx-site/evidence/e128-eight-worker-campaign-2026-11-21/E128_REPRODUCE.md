# E128 Independent Reproduction Instructions

**Entity:** FIRME AI CORPORATION · **System:** CAIN-42 · **Evolution:** E128

## 1. Offline Cryptographic Verification (Zero CAIN Imports)
```bash
python3 clawx-site/evidence/e128-eight-worker-campaign-2026-11-21/E128_OFFLINE_VERIFIER.py
```

## 2. Unprivileged Verification Test
```bash
cp -r clawx-site/evidence/e128-eight-worker-campaign-2026-11-21 /tmp/e128_ro && chmod -R a+rX,a-w /tmp/e128_ro
su -s /bin/sh nobody -c 'python3 /tmp/e128_ro/E128_OFFLINE_VERIFIER.py /tmp/e128_ro'
```

## 3. Re-Run the Campaign & Submit an Independent Reproduction
```bash
python3 -m cain.cain2027.e128.campaign
curl -X POST http://127.0.0.1:8088/api/v1/research/reproductions -H 'Content-Type: application/json' -d '{
  "experiment_id": "E128-W3-CAU-0001",
  "classification": "independent_researcher_reproduction",
  "researcher_id": "external-researcher-name",
  "outcome_matches": true,
  "challenge_interpretation": "Independent replication notes...",
  "environment_fingerprint": "linux-x86_64-py3.14"
}'
```

Conflicting reproductions are preserved verbatim. Internal Worker-8 audits are never counted as independent reproductions.
