# E128 Deployment Readiness Report

**Entity:** FIRME AI CORPORATION · **System:** CAIN-42 · **Generated:** 2026-11-21T17:37:39Z

| Component | Local Status | Live Production Status | Action Required |
|---|---|---|---|
| `cain.cain2027.e128.api` (`/api/v1/research/*`) | PASS (13 endpoints + real SSE tested on local uvicorn) | NOT DEPLOYED (live gateway started 04:32Z returns 404) | Authorized reload/restart of `cain-platform-gateway.service` after commit |
| `clawx.click` Observatory + Explorer | PASS (`clawx-site/index.html`, `e128-observatory.html`, `.js`, data) | Static files served from disk immediately | Verify live HTTPS fetch of `/e128-observatory.html` |
| `cainstudio.online` Research Workspace | PASS (`platform-gateway/frontend/index.html`, `e128-workspace.html`) | Static files served from disk immediately | Verify live HTTPS fetch of `/e128-workspace.html` |
| `mcpgate.online` Governance Boundary | PASS (`platform-gateway/frontend/mcpgate_home.html`, `e128-governance.html`) | Static files served from disk immediately | Verify live HTTPS fetch of `/e128-governance.html` |
| Evidence Bundle & Offline Verifier | PASS (normal + unprivileged `nobody` verified) | Mirrored under `clawx-site/evidence/` & `platform-gateway/frontend/proof/bundle/` | Publish immutable release tag |
| Hugging Face Space | ASSESSED (stale at E123) | NOT PUSHED | Authorized `hf` push after review |
