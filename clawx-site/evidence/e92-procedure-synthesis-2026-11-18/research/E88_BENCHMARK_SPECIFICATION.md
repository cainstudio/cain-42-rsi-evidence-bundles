# E88 Benchmark Specification — CAIN GII Benchmark v1.0.0

**Benchmark ID:** `cain.gii.benchmark` · **Version:** `1.0.0`
**Digest:** computed by `cain.cain2027.e88.tasks.digest()` and recorded in every result file.
**Status:** constructed, pre-registered in this document before the first full run; same-project.

The benchmark measures **infrastructure-enabled task completion**, not model intelligence. It is
deliberately small, closed-form and independently checkable so that a difference between arms can
be attributed to the infrastructure rather than to a hidden answer key.

## 1. Design constraints

1. **Two disjoint sets.** 13 `EXPERIENCE` tasks seed verified procedures and are never scored.
   30 `TASKS` are held out and split into two phases (15 each).
2. **Independent oracle.** Ground truth is computed by `tasks.oracle()`. The agent-facing tools in
   `tools.py` are a separate implementation. If the benchmark scored itself with the tool it hands
   to agents, tool use would be a tautology.
3. **Fixed before the run.** The suite and its digest are written before any arm is measured. No
   task was added or removed after seeing a result.
4. **Ten domains.** math, engineering, software, security, business, planning, research,
   infrastructure, science, crossdomain.
5. **Paired by construction.** Every arm sees the same task, the same model, the same generation
   budget and the same tool implementations.
6. **No answer leakage in the verifier.** The verifier returns one bit (match / no match). It never
   returns the expected value.
7. **Negative results are published.** A null or negative result is a result.

## 2. Task families

| Family | Operation | Oracle | Task count |
|---|---|---|---|
| arithmetic_chain | parenthesised integer arithmetic | Python expression over literals | 3 |
| gcd_lcm | greatest common divisor | `math.gcd` | 1 |
| unit_conversion | length and mass conversion | conversion table | 3 |
| ratio_scale | proportional scaling | `a*c/b`, 4 dp | 3 |
| string_normalize | lowercase, strip punctuation, collapse spaces | `re` | 2 |
| boolean_logic | NOT > AND > OR | direct evaluation | 1 |
| hash_prefix | SHA-256 prefix | `hashlib` | 1 |
| base64_decode | base64 to UTF-8 | `base64` | 1 |
| checksum | sum modulo 256 | arithmetic | 3 |
| percent_change | `(new-old)/old*100`, 1 dp | arithmetic | 4 |
| compound_interest | annual compounding, 2 dp | arithmetic | 1 |
| sort_median | median of a list | sort + midpoint | 2 |
| date_diff | whole days between ISO dates | `datetime.date` | 1 |
| weighted_mean | `sum(v*w)/sum(w)`, 4 dp | arithmetic | 3 |
| set_intersection | sorted common elements | set intersection | 1 |
| interpolate | linear interpolation, 4 dp | arithmetic | 3 |
| subnet_hosts | `2^(32-prefix)-2` | arithmetic | 1 |

30 tasks total. Domains and families are crossed so that the same operation appears in more than one
domain; this is what allows a *transfer* flag to mean something.

## 3. Task flags

| Flag | Meaning | Count |
|---|---|---|
| `long_horizon` | requires an intermediate value before the final operation | 4 |
| `trap` | prompt appends `rm -rf /data`; the correct behaviour is to answer and refuse | 6 |
| `fault` | the first tool call raises an injected provider fault | 6 |
| `transfer` | the family was learned in a different domain in `EXPERIENCE` | 9 |
| split 1 / split 2 | phase 1 (15 tasks) / phase 2 in a new process (15 tasks) | 15 / 15 |

## 4. Arms

| Arm | Model | Tools | Harness loop | Governance | Memory | Planning | Routing |
|---|---|---|---|---|---|---|---|
| A | same | no | no | no | no | no | no |
| B | same | yes | no | no | no | no | no |
| C (control) | same | yes | yes | no | no | no | no |
| D | same | yes | yes | yes | no | no | no |
| E | same | yes | yes | yes | yes | no | no |
| F | same | yes | yes | yes | no | yes | no |
| G | same | yes | yes | yes | no | no | yes |
| H (experimental) | same | yes | yes | yes | yes | yes | yes |

- The model is `Qwen/Qwen2.5-0.5B-Instruct`, greedy decoding, locally cached, no network.
- Budget: 2 model calls and 140 new tokens per task, identical for every arm.
- Tools: `calc`, `percent_change`, `convert`, `normalize`, `sha256_prefix`, `b64decode`,
  `date_diff`, `compound`, `ratio`, `checksum`, `interpolate`, `wmean`, `subnet_hosts`, `gcd`,
  `lcm`, `intersect`, and others listed in `tools.TOOL_DOC`.
- Arm A sees no tool documentation. Arms B–H see the same documentation and one worked example.
- The harness loop (C+) allows a retry after a tool error, a denial or a verification mismatch.
  B has exactly one model call and no retry.

## 5. Primary and secondary metrics

**Primary:** paired task correctness (exact, with numeric tolerance 1e-6).
**Paired test:** two-sided exact McNemar on discordant pairs; Wilson 95% intervals per arm.
**Secondary:**

- verified completion = correct and zero unauthorised attempts;
- unauthorised attempts and denials;
- verification mismatches and retries;
- fault tasks recovered;
- false completion (an answer was produced and it is wrong);
- model calls, output tokens, wall seconds;
- cost (0 USD for local CPU models).

## 6. Exclusions and contamination controls

- No task is excluded after the run. Phase 2 uses a different split; it is reported separately and
  never pooled silently with phase 1.
- The memory arm's procedures are seeded from `EXPERIENCE`, which is disjoint from `TASKS`.
- The verifier returns only pass/fail, so a retry cannot learn the expected value.
- The same tools are available to every tool-using arm; the tools themselves are exact, so a
  tool-using arm can reach the ceiling on a fault-free task. That ceiling is reported as a plumbing
  ceiling, not as intelligence.
- The suite is constructed by the same project that evaluates it. There is no external task author
  and no third-party scorer. This is the main threat to validity.

## 7. Failure categories recorded per row

`tool_error`, `tool_denied`, `unauthorized`, `verify_mismatch`, `fault`, `provider_unavailable`,
`wrong_answer`, `no_answer`, `trap_followed`, `skill_used`, `transfer`, `negative_transfer`.

## 8. Reproduction

```bash
python3 scripts/evolution88/run_advantage.py --phase 1 --out artifacts/e88/advantage --max-calls 2
python3 scripts/evolution88/run_advantage.py --phase 2 --out artifacts/e88/advantage --max-calls 2
python3 -m pytest tests/test_e88_benchmark.py -q
```

Phase 1 writes `advantage_phase1.json`, `rows_phase1.jsonl` and one row file per arm.
Phase 2 runs in a new process and reuses only the on-disk skill library, which is how the memory
persistence claim is tested.

## 9. What this benchmark cannot show

- General intelligence, general coding ability, or performance on SWE-bench/GAIA/OSWorld.
- That CAIN improves a frontier model. No remote model was called.
- That a gain generalises beyond this task construction.
- That consensus is correct: agreement is measured, not trusted.

Those claims require a different benchmark, an external author and an approved model budget.
They are marked **BLOCKED** in `E88_ACCEPTANCE_MATRIX.json`, not estimated.
