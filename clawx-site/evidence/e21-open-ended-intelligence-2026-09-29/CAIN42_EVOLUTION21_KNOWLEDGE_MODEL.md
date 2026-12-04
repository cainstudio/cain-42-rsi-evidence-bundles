# CAIN-42 Evolution 21 — Knowledge Model

A `KnowledgeClaim` carries claim, source (discovery), evidence, timestamp, method, dependencies and version. Its
confidence, uncertainty and contradictions are **derived** from the source discovery's evidence at read time. An
asserted confidence that disagrees is refused (`CONFIDENCE_SELF_ASSERTED`).

* **Admission** requires an observed (or later) source that is neither refuted nor superseded, evidence that belongs
  to that source and is live, live dependencies, a method, and research authority to `document`.
* **Versioning** is sequential from 1. The history is append-only and digest-checked.
* **Revocation** cascades. `invalidate_evidence` goes evidence → claims → dependent claims → policies (SUSPENDED) →
  capabilities (SUSPENDED) → authorizations (revoked); execution of a suspended capability is then denied. Nothing
  is deleted; everything is marked. A revoked claim id can never be re-added (`KNOWLEDGE_RESURRECTION_REFUSED`).
* **Knowledge does not become policy automatically.** `propose_policy` needs the institution's constitutional quorum,
  with the proposer excluded, and live claims.

**Discovery memory** is an append-only hash chain of questions, hypotheses, evidence, approvals, results, failures,
refutations, reviews, adversarial attempts, knowledge, revocations, capabilities, strategies, disclosures and bounties.
`delete` is refused, and `compact` refuses to drop negative results. FAILED EXPERIMENT ≠ USELESS DATA.
