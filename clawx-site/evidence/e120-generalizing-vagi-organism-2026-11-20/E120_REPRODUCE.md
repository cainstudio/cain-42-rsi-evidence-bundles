# Reproduce E120

```bash
git checkout evolution-120
pytest -q tests/test_e120_organism.py
python3 -m cain.e120.lab
python3 -m cain.e120.evidence
cd clawx-site/evidence/e120-generalizing-vagi-organism-2026-11-20
python3 -I verify_e120_offline.py .
```
