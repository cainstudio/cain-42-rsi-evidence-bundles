# Reproduce E116

```bash
python3 scripts/e116/baseline_e115.py
python3 -m cain.e116.generalization
python3 -m cain.e116.worldmodel
python3 -m cain.e116.lab
python3 -m cain.e116.evidence
cd clawx-site/evidence/e116-self-evolving-vagi-organism-2026-11-20
python3 -I verify_e116_offline.py .
```
