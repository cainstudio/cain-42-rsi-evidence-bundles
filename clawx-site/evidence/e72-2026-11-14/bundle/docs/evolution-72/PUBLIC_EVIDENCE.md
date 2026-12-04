# Public evidence on clawx.click

Everything measured by E72 is published at:

- **Evidence page:** https://clawx.click/evidence/e72-2026-11-14/
- **Signed bundle manifest:** https://clawx.click/evidence/e72-2026-11-14/bundle/manifest.json
- **Pinned key:** https://clawx.click/evidence/e72-2026-11-14/bundle/pinned-key.json
- **Standalone verifier:** https://clawx.click/evidence/e72-2026-11-14/bundle/scripts/evolution72/verify_e72_offline.py
- **Final audit:** https://clawx.click/evidence/e72-2026-11-14/FINAL_AUDIT.md
- **Gate registry:** https://clawx.click/evidence/e72-2026-11-14/gates.json
- **Archive + SHA-256 sums:** `cain72-evidence-bundle.tar.gz`, `SHA256SUMS`

Verify offline:

```bash
curl -O https://clawx.click/evidence/e72-2026-11-14/bundle/manifest.json   # or download the archive
python3 verify_e72_offline.py bundle --json
```

The verifier checks the Ed25519 manifest signature against the pinned key, recomputes every file digest, requires
supporting files for each PASS/PARTIAL gate, re-derives the arithmetic claims and verifies the embedded v5 mission
bundles. The key is self-generated: it proves internal consistency and detects tampering; it is not a third-party
identity or external anchor. Pin the fingerprint out of band for that use.

History (the earlier partial E72 audit) is preserved unchanged at
https://clawx.click/evidence/e72-2026-11-14/history/FINAL_AUDIT_1c928a4ca.md and
`https://clawx.click/evidence/history/2026-11-14-EVOLUTION-72.md`.

No production gateway, DNS, Stripe, customer data or credentials were changed. The clawx-site process serves these
files from `/root/cain-studio-platform/clawx-site/evidence/e72-2026-11-14/`.
