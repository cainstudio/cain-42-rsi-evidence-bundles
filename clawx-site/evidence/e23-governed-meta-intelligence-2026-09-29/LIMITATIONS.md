# CAIN-42 E23 limitations

- **SIMULATED** -- In-process library; the architectures are declarative component graphs and their capability comes from a deterministic performance model over synthetic tasks, not from running models
- **NOT_IMPLEMENTED** -- No real model is trained, served, upgraded or swapped; no real self-modifying AI system is governed by E23 today
- **NOT_IMPLEMENTED** -- No formal proof: the verification levels are empirical tests (NOT_FORMALLY_PROVEN)
- **UNKNOWN** -- The compiler reasons over the declared graph; an implementation that behaves differently from its declaration is out of scope (runtime enforcement is E8/MCPGate's job)
- **UNKNOWN** -- Reward-hacking detection compares proxy and held-out gains with a fixed tolerance; its recall against real benchmark gaming is unmeasured
- **NOT_PERFORMED** -- Failure campaign is in-process fault injection; no network partition between hosts
- **NOT_IMPLEMENTED** -- E23 is not hosted; it is a TESTED library
- **UNVERIFIED** -- Proof signed with an ephemeral build key, not a production trust root
- **NOT_PERFORMED** -- Real-world adversarial validation and third-party review
