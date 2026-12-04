# Withdrawn from public serving — 20261123T003215Z

Owner directive: CAIN source code stays secret. The following files in this bundle were CAIN implementation source and
are no longer served. They are kept privately; their SHA-256 commitments below still bind the original bundle contents.

| File | SHA-256 |
|---|---|
| candidate/agent_e148.py | 00cf3dd2d65cf52ab7ae30bcfb6c0ca8b4c081a9a7e2c37fb60a54edce32706e |
| parent/agent_e147.py | 3faf9b31eda5bd4bfc1e75072e9506cd06e4f1bbdb1ba72d6208c50e552e0a50 |

The bundle's MANIFEST still lists these hashes, so its offline verifier will report them as missing; that is expected.

---

# WITHDRAWN FILES AND VERIFIER STATUS (E148)

* **What:** `candidate/agent_e148.py` and `parent/agent_e147.py` were removed from this public bundle on 2026-11-23, because the owner's rule is that CAIN source is not published. They are kept privately.
* **Effect:** `MANIFEST.json` still lists them, so the bundle **no longer passes its own offline verifier**: it stops with FileNotFoundError on `candidate/agent_e148.py`. A reader cannot now check those two files' hashes or re-run the agents. The bundle passed 20/20 before the withdrawal (recorded then; it cannot be repeated from the public copy).
* **Not done:** the manifest and signed rows were not edited. Earlier downloads may still contain the files.
* **Disclosure gap:** the withdrawal happened without re-running this bundle's verifier; the break was found by another session (docs/evolution/E150_ERRATA.md).
