# E120 External Review Packet (FIRME AI CORPORATION)

- **Actual External Human Review Status:** **NOT YET PERFORMED (BLOCKED — G19 = PARTIAL).**
- **Clean-Room Verification Command (Python 3 stdlib only, 0 CAIN imports):**
  ```bash
  python3 -I verify_e120_offline.py .
  ```
- **Included for Independent Auditors:** `E120_RAW_RESULTS.json` (all raw per-task boolean arrays), `E120_GATE_MATRIX.json`, `MANIFEST.json`, `SHA256SUMS`, `E120_E119_FORENSIC_BASELINE_REPORT.md`, `E120_LITERATURE_REVIEW.md`, `E120_GENERALIZATION_REPORT.md`, `E120_WORLD_MODEL_REPORT.md`, `E120_AUTONOMOUS_RESEARCH_REPORT.md`, `E120_SELF_IMPROVEMENT_LEDGER.md`, `E120_VERTICALS_AND_TRANSFER_REPORT.md`, `E120_COLLECTIVE_REPORT.md`, `E120_MEMORY_REPORT.md`, `E120_GOVERNANCE_AND_12H_MISSION_REPORT.md`, `E120_FAILURES_AND_LIMITATIONS.md`, and `commercial/` deliverables.
- **What an External Reviewer Should Scrutinize:**
  1. Verify every file SHA-256 against `MANIFEST.json`.
  2. Recompute McNemar & Holm-Bonferroni statistics directly from `E120_RAW_RESULTS.json`.
  3. Audit that zero task IDs / seeds / world keys leak into `cain/e120/generalization.py`.
  4. Verify E119 6h (`G02`) and E120 12h (`G17`) are NOT claimed PASS before full wall-clock elapsed time.
