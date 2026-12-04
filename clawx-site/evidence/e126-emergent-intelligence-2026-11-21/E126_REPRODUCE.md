# E126 Reproduce

From the repository root, Python 3.14, CPU only.

## 1. Confirmatory novel-environment challenge (about 10 s)

```bash
python3 -c "from cain.cain2027.e126.env_engine import run; run(128)"
cat artifacts/e126/env/commitment.json   # 7b568c64...
```

Seed 126 is an exploratory pilot preserved at `artifacts/e126/env_pilot`. Seed 127 was invalidated
by a post-commitment code change and is preserved at `artifacts/e126/env_seed127_invalidated`.

## 2. Continual learning

```bash
python3 -m cain.cain2027.e126.continual
```

## 3. Causal interventions and counterfactuals

```bash
python3 -m cain.cain2027.e126.causal
```

## 4. Safe transfer

```bash
python3 -m cain.cain2027.e126.transfer
```

## 5. Collective intelligence

```bash
python3 -m cain.cain2027.e126.collective
```

## 6. Scientific discovery

```bash
python3 -m cain.cain2027.e126.discovery
```

## 7. Self-improvement

```bash
python3 -m cain.cain2027.e126.self_improvement
```

## 8. Governance boundary

```bash
python3 -m cain.cain2027.e126.governance
```

## 9. Adaptation with replay (CPU, 10–15 min)

```bash
python3 -m cain.cain2027.e126.adaptation
```

## 10. Long mission (900 s)

```bash
python3 -m cain.cain2027.e126.mission
```

This is **not** six hours. It is the longest run completed in this environment and is labelled
PARTIAL.

## 11. Public section

```bash
python3 scripts/e126/build_public.py
```

## 12. Evidence bundle and verifier

```bash
python3 scripts/e126/build_e126_evidence.py
cd clawx-site/evidence/e126-emergent-intelligence-2026-11-21
python3 E126_OFFLINE_VERIFIER.py
```

Unprivileged test on a copy:

```bash
cp -r clawx-site/evidence/e126-emergent-intelligence-2026-11-21 /tmp/e126b
chmod -R a+rX /tmp/e126b
setpriv --reuid=nobody --regid=nogroup --clear-groups python3 /tmp/e126b/E126_OFFLINE_VERIFIER.py /tmp/e126b
```

Reproducing these commands reproduces the numbers. It does **not** make the challenge externally
validated, does not make the team independent, and does not turn the self-generated key into an
independent witness. External review is **BLOCKED_EXTERNAL_REVIEW** until a named outside
reviewer runs this file and signs their result.
