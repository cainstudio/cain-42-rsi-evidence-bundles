# E86 Reproduction

From `/root/cain-e86-worktree`, branch `evolution-86`, Python 3.14, no production service.

```bash
python3 -m pytest tests/test_e86_foundation.py tests/test_e86_infrastructure.py \
  tests/test_e85_killswitch.py tests/test_e85_governed.py tests/test_e84_receipt.py -q
# 43 passed

python3 scripts/evolution86/external_agent_demo.py
# ok=true, receipt_valid=true, mission COMPLETED_VERIFIED

python3 scripts/evolution86/killfence_lab.py --out artifacts/e86/killfence
# 50 workers, 2000 commits, 0 effects after the effective engage

python3 scripts/evolution86/build_e86_evidence.py
# builds and verifies artifacts/e86/bundle
```

Frontier evidence (already produced; key in /root/cain-studio-platform/.env, not printed):

```bash
python3 scripts/evolution85/run_frontier_eval.py --model claude-sonnet-5-5 \
  --arms A_single,B_learned --out artifacts/e85/frontier --budget-usd 8
```

Not reproduced: 1,000+ workers, 6/24/72 h, hosted MCP, independent witness, production deployment.
