# E72-O — ClawX workforce view

`python3 scripts/evolution72/clawx72.py` ingests signed mission bundles and E72 records into a local
`WorkforceStore`, then serves a **token-gated, tenant-isolated, read-only** view from backend records
(`artifacts/e72/clawx.json`, `artifacts/e72/clawx/view.json`).

Checks: authorized token 200; wrong token 403; cross-tenant query 403; 5 verified mission bundles; memory accuracy
1.0 from the memory artifact. Every displayed value originates from a backend record; there are no invented live
metrics. **Not deployed publicly.** A production deployment requires owner authorization, TLS, and an operator
identity source.
