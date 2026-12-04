# Model-backed RSI repairs — 240 accepted, 0 rejected

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

A real Anthropic model (`claude-sonnet-5-5`) repaired **240** small buggy Python modules.
For each task it saw the buggy source and ONE public failing example; it never saw the hidden
test. A fix counted only if the hidden test **failed on the original and passed on the fix**,
the source passed an AST safety allowlist (no os/sys/subprocess/eval/open), and the fix was
not a no-op.

## Measured

- 240 calls, **240 VERIFIED, 0 not verified**, **$0.2484** spent (hard cap $2.00).
- Independent reference test per task; subprocess with a 6 s timeout.
- API key never written to the bundle; model-written source withheld (record-level).

## What this is and is not

It is real model-in-the-loop RSI evidence with independent verification: the model wrote
code, CAIN decided. It is **not** general software engineering — the tasks are single-function,
single-bug repairs with a hidden test. A 240/240 rate on this task class says the verifier
pipeline works and the model can do these repairs; it says nothing about AGI.

## Verify

```bash
python3 verify_model_repairs.py .
```

Checks spend arithmetic, counts, that every VERIFIED row passed the hidden test and the AST
allowlist, that MODEL_ERROR is never counted, and the manifest/Merkle.
