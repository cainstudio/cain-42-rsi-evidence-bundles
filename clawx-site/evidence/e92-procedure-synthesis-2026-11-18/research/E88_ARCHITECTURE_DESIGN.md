# E88 Architecture Design

**As built, not as imagined.** Branch `evolution-88`, package `cain/cain2027/e88/`.
E88 adds **no new CAIN moat**. It is a product-level research and intelligence layer over the
existing seven moats and the E63–E87 substrate.

## 1. Position

CAIN-42 is a Byzantine trust fabric. The seven moats decide who may act, whether authority survives a
boundary, how entities relate, what actually happened, what could happen, whether the fabric can
break itself, and whether verified experience changes future trust.

E88 asks a narrower, testable question:

> Can a governed substrate make autonomous work *more persistent, more measurable and more
> defensible*, without weakening the authority boundary?

It does not claim to be an AGI model. It does not claim general intelligence. The architecture is
designed so that a negative answer is publishable.

## 2. Layer map

```
+-----------------------------------------------------------------------------------+
| L6  RESEARCH & IMPROVEMENT      research_engine.py  -> proposals -> human approval |
+-----------------------------------------------------------------------------------+
| L5  ORGANISATION / STRATEGY     memory.py strategic/collective, clawx knowledge    |
+-----------------------------------------------------------------------------------+
| L4  SWARM                       teams.py, specialists.py (evaluation only)        |
+-----------------------------------------------------------------------------------+
| L3  MISSION                     planning.py ClockedRuntime, levels 0-6, clocked    |
+-----------------------------------------------------------------------------------+
| L2  SPECIALIST / SKILL          learning.py SkillLibrary, experience.py procedures |
+-----------------------------------------------------------------------------------+
| L1  TASK                        arms.py harness loop, verification retry          |
+-----------------------------------------------------------------------------------+
| L0  ACTION / TOOL               tools.py deterministic tools, governance.py grant  |
+-----------------------------------------------------------------------------------+
|     MODEL RUNTIME               model_runtime.py provider-neutral, local only      |
+-----------------------------------------------------------------------------------+
|     EVIDENCE                    clawx.py immutable events + derived index           |
+-----------------------------------------------------------------------------------+
|     AUTHORITY                   governance.py signed grant, epoch fence, resource  |
+-----------------------------------------------------------------------------------+
```

The authority and evidence planes are not levels of intelligence. They cut across every level.

## 3. Modules and responsibilities

| Module | Responsibility | Explicit non-responsibility |
|---|---|---|
| `governance.py` | Ed25519 grants, exact action binding, pure `decide()`, epoch fence, fenced resource, audit chain, capability manifest | Does not decide *what* to do; does not hold production keys |
| `planning.py` | Seven levels with horizon/budget/escalation, durable mission file, clocked tick, claim/reclaim, verification states, advisory lock | Not a distributed lock; not an OS scheduler |
| `memory.py` | One SQLite store, seven record classes, provenance, confidence, validity, supersession, contradiction flags, tombstones, per-tenant chain | Not seven databases; retrieval is lexical, not a vector index |
| `learning.py` | Verified skill promotion, hash-chained history, skill-state digest, experience replay, transfer report | No gradient updates; no model fine-tuning |
| `experience.py` | Latent-rule environment, eight memory strategies, tiny CART induction, poison/expiry/transfer experiments | Not CL-Bench; the rules are constructed |
| `arms.py` | Eight benchmark arms, tool loop, verification retry, per-task outcome | Does not hide failures; no post-hoc task selection |
| `advantage.py` | McNemar exact, Wilson intervals, paired summaries, subgroups | No p-value without its test and pair count |
| `teams.py` | Six multi-agent strategies, false accept/reject, agreement, token cost | Consensus is never treated as truth |
| `model_runtime.py` | Local model adapters, budget, recorder, explicit `ProviderUnavailable`, registry | No network; no silent substitution |
| `research_engine.py` | Question → hypothesis → design → authorise → run → reproduce → verify → contradiction → proposal → human approval; hash-chained ledger | A research agent cannot approve its own change |
| `formal.py` | Narrow requirement compiler, spec validation, Z3 abstract model, exhaustive equivalence | Does not claim the Python bytecode is proved |
| `verticals.py` | Software repair, security remediation, research analysis with objective checks | No physical actuation; no claim that a demo is a product |
| `clawx.py` | Tenant-scoped missions, chained events, receipts, knowledge, sanitised export, offline verification | Immutable evidence ≠ derived summary |
| `endurance.py` | Real OS-process scaling, PSS, resource-side fence, continuous endurance | One host; deterministic tasks, not inference |
| `lab.py` | 28 governance scenarios, positive controls, property test | Same-project lab, not an audit |

## 4. Authority flow (the invariant that matters)

```
AGENT PROPOSES
  action = {tool, args, tenant, mission, agent, nonce}
        |
        v
AUTHORITY DECIDES                      Authority.issue()
  grant binds: tenant, mission, agent, tool scope, action digest,
               issued_at, expires_at, epoch, nonce, issuer public key
        |
        v
RESOURCE RE-CHECKS INSIDE THE COMMIT   FencedResource.commit()
  signature, pinned issuer, revocation, not-future, not-expired,
  epoch, digest, nonce, tenant, mission, agent, scope, tool allowlist,
  single-use nonce, kill-switch epoch and post-fence timestamp
        |
        v
EFFECT + CHAINED RECORD
```

A grant is not a permission to "use a tool". It is bound to one exact action digest. Changing an
argument, the tenant, the mission, the agent or the nonce invalidates it. A worker that keeps running
after revocation cannot commit, because the resource, not the worker, checks the chain.

The kill switch bumps a monotonic epoch. Any grant minted before the bump is stale at the resource.
The lab measures the exact instant and asserts no effect after it.

## 5. Persistence flow

```
ClockedRuntime.tick()
  lock mission file
  re-read mission (so another process's progress is visible)
  pick a ready step (respecting dependencies, retries and claims)
  claim -> ATTEMPTED -> handler -> EXECUTED
  save + hash-chained history event
  release lock
Verification (separate, independent recomputation)
  EXECUTED -> VERIFIED | FAILED
Completion
  COMPLETED only when every step is VERIFIED
```

A task is not complete because an agent says so. `COMPLETED` is a function of verified state.

## 6. Memory flow

One store, record classes rather than seven databases:

- **working**: short-lived task state (not separately persisted in E88);
- **episodic**: verified (state, action, outcome) pairs;
- **semantic**: consolidated decision rules and facts;
- **procedural**: validated macros/skills;
- **causal**: records carrying feature/outcome attribution and contradiction flags;
- **strategic**: goals and constraints (schema present, lightly used in E88);
- **collective**: organisation-level knowledge in ClawX.

Every record: tenant, class, text, provenance, confidence, valid-from, optional expiry, supersedes,
contradicts, metadata, chain-prev, chain-hash, created-at, deleted flag. A retrieval hit is annotated
`grants_authority: false`, `authority_effect: "none"`, `executable: false`. A tombstone erases content
and keeps the proof of deletion. A contradiction is flagged and never auto-resolved.

The E88 learning result is explicit about what this buys: on a *learnable latent structure*,
consolidation improves held-out decisions; on closed-form tasks with a 0.5B model, it does not. Both
are reported.

## 7. Evidence flow

ClawX stores two physically separate things:

1. **Immutable evidence**: append-only hash-chained events and receipts, tenant-scoped.
2. **Derived index**: summaries and knowledge candidates, labelled `derived: true`, rebuildable,
   and never a replacement for the events they summarise.

The public export is a projection: sanitised, tenant-filtered, with an explicit
`derived_index: "excluded from evidence; rebuildable"` marker and an export hash. An offline
verifier checks schema, hash, sequence continuity and the absence of sensitive content.

## 8. Research flow

```
QUESTION -> HYPOTHESIS (with falsifier) -> DESIGN (config, code/dataset refs, budget)
-> AUTHORISE (approver != requester) -> RUN -> second run -> VERIFY (digest match)
-> CONTRADICTION (optional) -> PROPOSAL -> HUMAN APPROVAL (pending in E88)
```

Every ledger row is deep-copied at append time, so later mutation of a live object cannot rewrite
history. A negative result is preserved. A proposal is never applied by the ledger; the capability
manifest sets `code_generation`, `code_modification`, `deployment`, `production_execution`,
`credential_management`, `governance_changes` and `self_approval` to **false**.

## 9. Model-independence

`LocalModel` is an adapter (transformers, chat template, greedy decode). `ModelRegistry` exposes
health, explicit substitution and an explicit `ProviderUnavailable`. The mission runtime records the
model id as provenance per step; a withdrawn model causes the next step to route to a healthy one
without replaying verified steps. E88 calls **0 remote models**. Remote providers are BLOCKED (no
credential, no spend approval), not simulated.

## 10. Deliberate omissions

E88 did not build:

- a distributed lock or shared database across hosts (the file lock is single-host);
- a vector index or causal-graph retrieval over ClawX;
- an LLM natural-language→formal-spec compiler;
- a calibrated FDR bound for multi-agent verification;
- a multi-day endurance campaign;
- a physical/robotics actuation path;
- a production deployment;
- a new moat, a new product surface, or a change to the seven-moat doctrine.

Each omission is recorded in the acceptance matrix as PARTIAL or BLOCKED rather than papered over.

## 11. Compatibility with the canonical architecture

| Moat | E88 relationship |
|---|---|
| 1 Trust State | Evidence-derived inputs only; memory never grants authority |
| 2 Security Context | Grants carry tenant, mission, agent, scope, epoch, nonce across boundaries |
| 3 Trust Graph | ClawX lineage provides the edges; E88 does not build a new graph service |
| 4 Provenance | Every effect is chained; the export is offline-verifiable |
| 5 Predictive Trust | `worldmodel.py` is a bounded predictor with explicit UNSUPPORTED domains |
| 6 Adversarial Trust | `lab.py` attacks the fabric; two real defects found and fixed |
| 7 Autonomous Control | Clocked runtime + fence + verification + research loop, all proposal-only |

No moat was renamed, reordered, removed or invented.

## 12. Design decisions and their reasons

1. **One store, many classes.** Seven databases would look like an architecture and cost seven
   consistency problems. The ablation separates mechanisms without duplicating storage.
2. **Pure decision function.** `decide()` over an ordered field list makes exhaustive equivalence
   possible and makes a missing field deny by construction.
3. **Pinned issuer.** Found by the lab: a self-consistent grant from another coordinator was accepted.
   The resource now refuses any issuer key that is not its own.
4. **No post-hoc benchmark edits.** The suite was fixed and hashed before the full run. The phase-2
   negative result is published unchanged.
5. **Human approval left pending.** No human reviewed a proposal during this session, so the ledger
   must not record an approval. The API supports it; the evidence does not claim it.
6. **Deterministic verticals.** A model writing a plausible report is not evidence. Each vertical
   produces an objective check (a failing→passing test, a blocked exploit, a reproducible digest).
