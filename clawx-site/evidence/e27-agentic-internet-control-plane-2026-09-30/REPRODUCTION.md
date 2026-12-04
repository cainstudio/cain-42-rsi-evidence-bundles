# Reproducing and verifying E27

1. `python3 scripts/cain45/build_evolution27_bundle.py`.
2. Save `verify_e27.py.txt` as `verify_e27.py` and run `python3 verify_e27.py .`.
3. `python3 scripts/cain45/cain_e27_cli.py audit | adversarial | e2e | scorecard`.
