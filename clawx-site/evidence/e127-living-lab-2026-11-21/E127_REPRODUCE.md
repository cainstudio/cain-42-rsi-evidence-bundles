# E127 Reproduce

```bash
python3 -m cain.cain2027.e127.agents
python3 -m cain.cain2027.e127.run 60 6 5
python3 - <<'PY'
from fastapi.testclient import TestClient
from cain.cain2027.e127.api import app
c=TestClient(app)
for p in ['/api/v1/research/status','/api/v1/research/metrics','/api/v1/research/agents','/api/v1/research/missions','/api/v1/research/experiments','/api/v1/research/events','/api/v1/research/history','/api/v1/research/agents/E127-001']:
    print(p, c.get(p).status_code)
PY
python3 scripts/e127/build_public.py
python3 scripts/e127/build_e127_evidence.py
cd clawx-site/evidence/e127-living-lab-2026-11-21
python3 E127_OFFLINE_VERIFIER.py
```

Unprivileged:

```bash
cp -r clawx-site/evidence/e127-living-lab-2026-11-21 /tmp/e127
chmod -R a+rX /tmp/e127
setpriv --reuid=nobody --regid=nogroup --clear-groups python3 /tmp/e127/E127_OFFLINE_VERIFIER.py /tmp/e127
```

The run is local and measured. It does not create 24/7 operation or production deployment.
