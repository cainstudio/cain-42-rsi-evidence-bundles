# E403-MR — one governed memory, many agents, bounded composition

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Verdict: NOT_SUPPORTED** (one preregistered hypothesis failed; the collective and governance results held).

Four deterministic research agents shared one signed, hash-chained memory. The shared library reached **52** verified macros against **9–10** per isolated agent. On the sealed composition set, the shared library solved **24/24** in both salts; the best isolated agent solved **4/24** and **6/24**. Poison: **3** forged macro claims were signed into memory, **0 admitted**, **3/3 promotions refused**. Integrity: **42/42** signed entries and the hash chain verify.

**Why the verdict is NOT_SUPPORTED:** H3 claimed generation-3 compounding would work *only* with the shared library. The no-library baseline solved **2/24** (salt1) and **4/24** (salt2), so that "only" premise is false. The shared-library coverage is real (H2/H6), but the causal "only with memory" claim is not. We publish the negative unchanged.

## Verify
- `E403MR_EVIDENCE.json` — signed evidence statement
- `E403MR_RUN_REPORT.json` — full report, rows, libraries, memory entries
- `E403MR_PREREGISTRATION.json` — design, hypotheses and salt commitments
- `verify_e403mr_offline.py` — standalone verifier: **15/15**, imports no CAIN code
- `SALTS.json` — revealed derivation salts

```bash
python3 verify_e403mr_offline.py
```

## Limits
Constructed 6-value unary microcosm; deterministic in-process research agents, **not LLM agents**; 0 model calls; one host; SQLite store; no external reviewer; no third-party audit; not AGI or general RSI. Record-level verifier: it does not re-execute the microcosm.
