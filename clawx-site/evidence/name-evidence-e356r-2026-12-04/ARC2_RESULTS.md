# ARC2-1 — ARC-AGI-2 official, per-task rows

External frontier benchmark, **1,120 per-task rows** (120 public evaluation + 1,000 training).

- Engine: `cain/cain2027/e280/arc2_symbolic_dsl.py::eval_arc2_object_dsl_split` (frozen E280 engine)
- Dataset: official ARC-AGI-2 zip, SHA-256 recorded
- 0 model calls
- Verifier: **12/12** from the shipped rows + dataset

## Result

| Split | Solved | Total |
|---|---|---|
| Public evaluation | **0** | **120** |
| Training | **47** | **1,000** |

## What this says

The symbolic object-DSL solves **47 training tasks** and **zero public-evaluation tasks**.
The 47 solved training tasks are listed row-by-row; the 0/120 is the headline. This is the
external ceiling that blocks the AGI part of the name, and it is published as such.

## Limit

Symbolic engine, not a neural model. Same team. **0 external attestations.**

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
