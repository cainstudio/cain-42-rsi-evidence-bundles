# Reproducing and verifying E29

1. Download every file of this bundle into one directory.
2. Save `verify_e29.py.txt` as `verify_e29.py`; `pip install cryptography`.
3. `python3 verify_e29.py .` -- `result` must be `INTACT`.

The verifier imports nothing from CAIN. Implementation source is not published; SIGNATURE.json carries sha256 commitments to it.
