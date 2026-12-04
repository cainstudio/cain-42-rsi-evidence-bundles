# E37 Byzantine Autonomous Federation bundle

Rebuild: `python3 scripts/cain42_e37/build_e37_bundle.py`. Tests: `pytest tests/test_cain42_e37_federation.py`.
Clean-room: `python3 verification/govfederation/cleanroom/verify_e37.py E37_TEST_VECTORS.json`.
Replay: `python3 scripts/cain42_e37/e37.py federation replay fed-A-B 1`.

Start with E37_STATUS.json, then E37_FINAL_FORENSIC_REPORT.md. Everything is self-assessed; scale is SIMULATION.
