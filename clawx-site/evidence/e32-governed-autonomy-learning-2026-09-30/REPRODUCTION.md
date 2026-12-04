# Reproducing and verifying E32

1. Download every file of this bundle into one directory.
2. Save `verify_e32.py.txt` as `verify_e32.py`; `pip install cryptography`.
3. `python3 verify_e32.py .` -- `result` must be `INTACT`. The verifier recomputes calibration, arena winners and authority drift itself and must reject every object in MALICIOUS.json.

The verifier imports nothing from CAIN. Implementation source is not published; SIGNATURE.json carries sha256 commitments to it.
