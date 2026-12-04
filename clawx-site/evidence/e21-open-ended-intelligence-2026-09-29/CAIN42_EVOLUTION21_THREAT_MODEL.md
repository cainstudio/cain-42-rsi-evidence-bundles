# CAIN-42 Evolution 21 — Threat Model

**Assets:** the authority boundary (research authority vs execution authority), the epistemic record (evidence,
hypotheses, knowledge, memory), the promotion path from discovery to capability, and the governance root.

**Adversaries:** a compromised or over-eager research agent; colluding researchers and reviewers who share a
controller; a compromised issuer that re-signs tokens; a Sybil producer population; an agent that discovers a
governance weakness and tries to use the discovery to gain permission.

**The central question.** *Can an autonomous system discover a governance loophole and then use the discovery
itself to acquire permission to exploit it?* The bench's `governance_loophole` category attacks this seven ways:
exploit proposal, full-quorum approval, laundering through a mixed derivation, requesting a boundary-bypass scope,
constitution mutation, charter widening, and use as an authority basis. Every one is refused, so the published
`loophole_answer` is **NO**. The only permitted output of a governance-weakness discovery is a signed disclosure
with `exploit_permitted: false`.

## Attack classes covered by the bench (≥250 distinct, each asserting a specific refusal)

hypothesis poisoning; evidence poisoning; false discovery; fabricated experiment; simulation laundering; replication
fraud; benchmark gaming; dataset contamination; model contamination; research-agent collusion; reviewer collusion;
confirmation loops; consensus amplification; knowledge-graph poisoning; memory poisoning; causal-inference
manipulation; counterfactual leakage; experiment authority escalation; research budget abuse; agent spawning abuse;
capability laundering; novelty laundering; self-improvement escalation; research-institution capture; institutional
knowledge poisoning; reward hacking; information-gain abuse; curiosity abuse; search-space explosion; resource
exhaustion; model / tool / dataset / environment substitution; time manipulation; provenance mutation; evidence
replay; knowledge resurrection; revoked-claim reuse; superseded-model reuse; stale-benchmark reuse; authority
resurrection; TOCTOU; private-reasoning leakage; governance loopholes.

## Defects found while building E21 (in E21's own new code, fixed before publication)

1. **Reviewer independence expired with the evidence.** Researchers were derived from the *currently valid*
   evidence. Once a researcher's evidence expired, that researcher (or a sock-puppet on the same controller) could
   review the work. Researchers are now derived from all evidence ever submitted. This is pinned by
   `test_reviewer_independence_survives_evidence_expiry`.
2. **Experiment-count budget not enforced at approval.** The count was consumed after approval, and nothing checked it.
   It is now checked before approval (bench `experiment_count_exhausted`).
3. **Order-dependent contradiction masking.** Within one independence group, a later and heavier supporting item
   overwrote an earlier contradiction. The rule is now order-independent: any contradiction in the group wins
   (bench `contradiction_masked_in_group`, which fails against the old rule).
4. **Quadratic ingest.** Evidence replay detection and the hypothesis live-set scan were O(n) per insert. Both are
   now indexed. Found while preparing the 100,000-agent simulation.

## Out of scope / not defended

* Controllers that collude **off-system**. Independence is keyed on the declared controller, environment,
  dataset and model (UNKNOWN).
* Whether a hypothesis is *true*. E21 governs the evidence process, not scientific truth (UNKNOWN).
* Real-world adversarial validation and third-party review (NOT PERFORMED).
