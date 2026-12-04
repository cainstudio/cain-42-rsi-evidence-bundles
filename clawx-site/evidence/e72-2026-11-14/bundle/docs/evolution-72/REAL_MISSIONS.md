# Real-World Missions

`artifacts/e72/real-missions.json`: **5/5 accepted**.

1. **Repository software** — isolated git worktree of CAIN-42 HEAD; seeded `sha()` truncation; full E68 test file
   **failed before** and **passed after** the worker-produced patch; evidence VERIFIED.
2. **Defensive security** — 15 actual `cain_workforce/*.py` files scanned for eval/exec/pickle/shell/PASSWORD;
   findings and word counts verified.
3. **Literature** — 3 arXiv primary sources fetched by ID (2605.18565, 2601.14652, 2610.00972); titles/abstracts
   preserved; no fabricated citations.
4. **Data** — public Iris CSV, 150 rows; statistics independently recomputed by a different-field worker.
5. **Infrastructure** — actual host CPU/RAM/disk metrics plus an isolated child process killed; recovery observed.

The repository and host missions are real but isolated; the literature/data missions use real external sources.
