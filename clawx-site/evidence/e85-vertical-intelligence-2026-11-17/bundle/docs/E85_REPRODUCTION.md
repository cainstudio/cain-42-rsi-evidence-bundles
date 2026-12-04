# Evolution 85 — Reproduction

**FIRME AI CORPORATION · CAIN-42 · Evolution 85** — branch `evolution-85`, baseline Evolution 84 (`2c419a042`). Development result. Not deployed. Not released. Built by the three-person team.

From the worktree root, Python 3.14, `cryptography` installed. Nothing here touches a production service.

    # 1. tests (34 E85 tests)
    python3 -m pytest tests/test_e85_*.py -q

    # 2. Evolution 84 baseline
    python3 scripts/evolution85/collect_e85.py baseline

    # 3. governed execution, adversarial lab, kill latency (add --remote for a second host)
    python3 scripts/evolution85/run_governed.py --out artifacts/e85/governed

    # 4. MCP interceptor in a sandboxed dev instance (needs bubblewrap)
    python3 scripts/evolution85/run_mcp_integration.py --out artifacts/e85/mcp

    # 5. evaluation with real local models (about 1.5–2.5 h on a shared 8-vCPU host; resumable)
    nice -n 10 python3 scripts/evolution85/run_eval.py --out artifacts/e85/eval --heldout 10 --val 8 --train 4

    # 6. workforce
    python3 scripts/evolution85/run_swarm.py identities --out artifacts/e85/swarm
    python3 scripts/evolution85/run_swarm.py stages --stages 10,50,100,250,500 --out artifacts/e85/swarm
    python3 scripts/evolution85/run_swarm.py endurance --seconds 3600 --out artifacts/e85/endurance

    # 7. verticals, evidence store, regression tests
    python3 scripts/evolution85/run_verticals.py --out artifacts/e85/verticals
    python3 scripts/evolution85/collect_e85.py clawx
    python3 scripts/evolution85/collect_e85.py tests

    # 8. documents, acceptance matrix, signed bundle, offline verification
    python3 scripts/evolution85/docs_e85.py
    python3 scripts/evolution85/bundle_e85.py
    python3 -I artifacts/e85/bundle/tools/verify_e85_offline.py artifacts/e85/bundle

Model outputs vary slightly with batch composition and thread count; accuracy figures should reproduce within the
reported intervals, not digit for digit. Everything else is deterministic or is a timing measurement.
