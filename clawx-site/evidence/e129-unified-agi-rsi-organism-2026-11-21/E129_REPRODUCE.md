# E129 Independent Reproduction Guide

## 1. Zero-Dependency Offline Verification (No CAIN Imports)
```bash
python3 clawx-site/evidence/e129-unified-agi-rsi-organism-2026-11-21/E129_OFFLINE_VERIFIER.py
```

## 2. Unprivileged & Read-Only Verification
```bash
cp -r clawx-site/evidence/e129-unified-agi-rsi-organism-2026-11-21 /tmp/e129_ro && chmod -R a+rX,a-w /tmp/e129_ro
su -s /bin/sh nobody -c 'python3 /tmp/e129_ro/E129_OFFLINE_VERIFIER.py /tmp/e129_ro'
```

## 3. Re-Run Unified Organism & Full Regression Suite
```bash
python3 -m cain.cain2027.e129.unified_organism
pytest tests/e129/ tests/test_e128_campaign.py tests/test_e127_lab.py tests/test_e126b_core.py tests/test_e126a_frontpages.py tests/test_e126_core.py tests/test_e129_rsi.py -q
```
