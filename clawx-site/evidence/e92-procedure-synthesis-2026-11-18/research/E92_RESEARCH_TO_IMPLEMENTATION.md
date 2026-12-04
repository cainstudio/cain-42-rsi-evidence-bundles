# E92 Research to Implementation

| Research idea | E92 implementation | Evidence |
|---|---|---|
| Inductive program synthesis | typed DSL + bounded schema-parameter search | `cain/cain2027/e92/synthesis.py`, candidate histories |
| Library learning | procedure store with provenance and lifecycle | `store.py`, `procedures.json` |
| Verified skill acquisition | dev → val → counterexample → held-out → independent approval | `experiment.py` |
| Safe experimentation | tool allowlist, budget, step limit, tenant, epoch | `security.py` |
| Continual learning | candidates preserved; rejected candidates kept | `candidate_history` |
