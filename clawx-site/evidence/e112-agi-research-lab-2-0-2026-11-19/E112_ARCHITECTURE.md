# E112 Architecture — merging VAGI agents with CAIN-42 infrastructure

```
2,000 VAGI identities (Ed25519, scoped, no authority)
        -> authority issues a single-use permit per task
        -> 1,000 OS processes verify the permit at the resource
        -> the agent executes a deterministic procedure and signs the result
        -> the coordinator verifies the signature and appends a chained receipt
        -> the lab measures identity, scaling, quality, error structure, collaboration, KILL
```

The merge is real at the governance layer: identity, permit, scope, signature, receipt, revocation and kill
fence. It is deliberately thin at the intelligence layer: the agents run deterministic procedures, so the lab
can isolate governance and coordination effects without confusing them with model capability.
