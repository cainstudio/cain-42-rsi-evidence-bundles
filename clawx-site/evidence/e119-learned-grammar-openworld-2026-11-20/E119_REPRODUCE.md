# Reproduce E119

```bash
python3 -m cain.e119.grammar
python3 -m cain.e119.lab
python3 -m cain.e119.evidence
cd clawx-site/evidence/e119-learned-grammar-openworld-2026-11-20
python3 -I verify_e119_offline.py .
```
