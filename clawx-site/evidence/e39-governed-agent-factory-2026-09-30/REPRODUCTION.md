# Reproducing E39

1. Download the bundle (keep sub-directories).
2. Save `E39_CLEANROOM/verify_e39.py.txt` as `verify_e39.py`; `pip install cryptography`.
3. `python3 verify_e39.py .` -- result must be `INTACT` and every object in MALICIOUS.json must be rejected.
