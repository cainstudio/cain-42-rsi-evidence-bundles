# Reproduce E114

```bash
git checkout evolution-114
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -m pytest -q tests/test_e114_*.py
nice -n 15 python3 -m cain.e114.lab artifacts/e114/run      # ~409 s on 1 CPU thread
python3 scripts/e114/write_reports.py
python3 scripts/e114/build_bundle.py --run artifacts/e114/run
cd clawx-site/evidence/e114-agi-research-lab-3-0-2026-11-19 && python3 -I verify_e114_offline.py .
```
Worlds, tasks and streams are seeded from content hashes, so reruns reproduce the world specs and split hashes exactly.
Signing keys are generated per run, so signatures and verdict public keys differ between runs. Pin the published verifier key
(second verifier argument) to check this specific bundle. Timing values vary with host load.
