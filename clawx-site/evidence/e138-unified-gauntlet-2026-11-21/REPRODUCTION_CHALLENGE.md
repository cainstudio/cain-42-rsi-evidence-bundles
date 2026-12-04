# CAIN-42 Evolution 138 — Public Independent Reproduction Challenge

- **Entity:** FIRME AI CORPORATION
- **System:** CAIN-42
- **Bundle:** `e138-unified-gauntlet-2026-11-21`
- **Current External Reproductions:** `0` (internal cleanroom reproduction ONLY; external validation OPEN)

## Quick Offline Cryptographic & Statistical Verification (No Network, No Credentials)

Dependencies: Python 3.10+ with `cryptography`.

```bash
python3 E138_OFFLINE_VERIFIER.py
```

## Full Experimental Re-Execution From Source

Dependencies: Python 3.10+, `scipy`, `cryptography`, optional local Ollama (`qwen2.5:0.5b` / `qwen2.5-coder:1.5b`). Estimated resources: 8 CPU cores, < 2 GiB RAM, ~60-300s wall-clock, `$0.00` paid API spend.

```bash
python3 -m cain.cain2027.unified.e138.orchestrator
```

## Classification & Honesty Rule
Internal reruns are classified strictly as `internal_reproduction`. Independent external engineers or institutions reproducing this bundle may submit signed verification logs; until then external reproduction count remains `0`.
