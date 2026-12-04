# E126.a Reproduce

```bash
# 1. canonical registry
python3 scripts/e126a/build_registry.py

# 2. three distinct first screens
python3 scripts/e126a/build_frontpages.py

# 3. static tests
python3 -m pytest tests/test_e126a_frontpages.py -q

# 4. bundle + verifier
python3 scripts/e126a/build_e126a_evidence.py
cd clawx-site/evidence/e126a-unified-evidence-frontpage-2026-11-21
python3 E126A_OFFLINE_VERIFIER.py
```

Unprivileged verifier test:

```bash
cp -r clawx-site/evidence/e126a-unified-evidence-frontpage-2026-11-21 /tmp/e126a
chmod -R a+rX /tmp/e126a
setpriv --reuid=nobody --regid=nogroup --clear-groups python3 /tmp/e126a/E126A_OFFLINE_VERIFIER.py /tmp/e126a
```

## What the commands prove

- The registry is generated from raw result files and their SHA-256 hashes.
- The three first screens contain distinct headlines and a shared AGI disclosure.
- Every registry record has a scientific status and an integrity status.
- The bundle manifest hashes match the files.

They do **not** prove AGI, external certification, external review, live deployment, or that a
verified hash establishes a scientific truth. Those remain separate and, where applicable, BLOCKED.

## Browser verification

A desktop browser was not connected in this session. Screenshots, Lighthouse, and live mobile
rendering are **BLOCKED**, not passed. Static responsive and accessibility markers are tested.
