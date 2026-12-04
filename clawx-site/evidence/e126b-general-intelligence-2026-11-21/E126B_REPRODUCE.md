# E126.b Reproduce

```bash
# confirmatory novel environments (200 instances, seed 130)
python3 -c "from cain.cain2027.e126b.env_engine import run; run(130,10)"

# continual learning (seed 131)
python3 -c "from cain.cain2027.e126b.continual import run; run(131)"

# causal EIG (seed 132, 80 worlds)
python3 -c "from cain.cain2027.e126b.causal import run; run(132)"

# metacognition
python3 -m cain.cain2027.e126b.metacognition

# discovery / collective / self-improvement / governance
python3 -m cain.cain2027.e126b.discovery
python3 -c "from cain.cain2027.e126b.collective import run; run(132)"
python3 -m cain.cain2027.e126b.self_improvement
python3 -m cain.cain2027.e126b.governance

# mission (600 s)
python3 -m cain.cain2027.e126b.mission

# registry and public strips
python3 scripts/e126b/build_registry.py
python3 scripts/e126b/build_public.py

# bundle + verifier
python3 scripts/e126b/build_e126b_evidence.py
cd clawx-site/evidence/e126b-general-intelligence-2026-11-21
python3 E126B_OFFLINE_VERIFIER.py
```

Unprivileged verifier test:

```bash
cp -r clawx-site/evidence/e126b-general-intelligence-2026-11-21 /tmp/e126b
chmod -R a+rX /tmp/e126b
setpriv --reuid=nobody --regid=nogroup --clear-groups python3 /tmp/e126b/E126B_OFFLINE_VERIFIER.py /tmp/e126b
```

These commands reproduce the numbers in the bundle. They do not create external validation or an
independent reviewer. External review remains BLOCKED_EXTERNAL_REVIEW.
