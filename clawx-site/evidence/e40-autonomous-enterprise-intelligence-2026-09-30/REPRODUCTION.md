# Reproducing E40

1. Download every file into one directory.
2. Save `verify_e40.py.txt` as `verify_e40.py`; `pip install cryptography`.
3. `python3 verify_e40.py .` -- result must be `INTACT` and every object in MALICIOUS.json must be rejected.
