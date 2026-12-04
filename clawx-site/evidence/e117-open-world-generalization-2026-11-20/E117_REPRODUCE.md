# Reproduce E117

```bash
python3 scripts/e117/baseline.py
python3 -m cain.e117.ood
python3 -m cain.e117.selfimprove
python3 -m cain.e117.worldmodel
python3 -m cain.e117.lab
python3 -m cain.e117.evidence
cd clawx-site/evidence/e117-open-world-generalization-2026-11-20
python3 -I verify_e117_offline.py .
```
