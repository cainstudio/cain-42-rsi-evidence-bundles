# E26 — 72-Hour Distributed Soak Report

**Status: NOT_MEASURED.**

No 72-hour distributed soak was run. `artifacts/e26/E26_SOAK_RESULTS.json` records a **bounded**
in-process soak (requested/actual seconds, settlements, rejects, RSS delta); it explicitly sets
`seventy_two_hour = "NOT_MEASURED"` whenever the actual elapsed time is under 72 hours.

The soak harness (`cain/e26/soak.py`) is real and records the exact elapsed duration and counts, so a
genuine 72-hour run can be executed later without code changes. Until then, G11 remains NOT_MEASURED
and E26 cannot be COMPLETE.

Integrity targets asserted by the bounded run (and required of a real soak):
0 unauthorized protected executions, 0 state divergences, 0 authority inflation, 0 invalid
settlements accepted, 0 evidence-integrity failures.
