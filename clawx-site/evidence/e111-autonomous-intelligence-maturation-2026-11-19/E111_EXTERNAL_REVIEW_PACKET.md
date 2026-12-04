# E111 Independent Reviewer Packet

**Purpose.** Let a reviewer who is not on the CAIN team reproduce the E111 claims.

1. **Revision.** Branch `evolution-111`, final commit recorded in `REVISION.txt`. The evidence tree is
   `clawx-site/evidence/e111-autonomous-intelligence-maturation-2026-11-19/`.
2. **Reproduce.**
   - `python3 -m cain.e111.skills`
   - `python3 -m cain.e111.skill_registry`
   - `python3 -m cain.e111.transfer`
   - `python3 -m cain.e111.collective`
   - `python3 -m cain.e111.improve`
   - `python3 -m cain.e111.independence --no-remote` (remote needs the reviewer's own host)
   - `python3 -m cain.e111.realworld`
   - `python3 -m cain.e111.challenge`
3. **Verify.** `cd <bundle> && python3 -I verify_e111_offline.py .`
4. **Expected.** The verifier prints `N/N checks passed` and exits 0. It recomputes skills, transfer, collective,
   challenge and endurance metrics from raw rows; it rejects a modified file hash.
5. **Inspect.** `E111_GATE_MATRIX.json` (PASS/PARTIAL/FAIL/BLOCKED), `E111_NEGATIVE_RESULTS.md`,
   `E111_LIMITATIONS.md`, `E111_SIX_HOUR_MISSION.md`.
6. **Scope of claims.** No AGI/VAGI claim, no external certification, no production deployment, no customer data.
7. **Findings template.** Reviewer name, affiliation, date, revision, commands run, environment, discrepancies,
   verdict per gate, signature or attributable statement.
8. **Status.** This packet was prepared and not sent. A packet is not a review; G7 is BLOCKED until an external
   reproduction is attached.
