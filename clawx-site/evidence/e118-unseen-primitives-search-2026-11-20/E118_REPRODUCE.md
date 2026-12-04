# Reproduce E118

```bash
python3 scripts/e118/baseline.py
python3 -m cain.e118.ood2
python3 -m cain.e118.selfimprove
python3 -m cain.e118.realworld
python3 -m cain.e118.lab
python3 -m cain.e118.evidence
cd clawx-site/evidence/e118-unseen-primitives-search-2026-11-20
python3 -I verify_e118_offline.py .
```
