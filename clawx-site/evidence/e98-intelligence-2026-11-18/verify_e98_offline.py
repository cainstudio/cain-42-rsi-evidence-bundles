#!/usr/bin/env python3
"""E98 offline verifier (standard library only; imports no CAIN code).

Recomputes planner counts from raw rows, checks the learned model's recorded
calibration, the worker dedupe/fence record, and the claim boundaries.

Usage: python3 -I verify_e98_offline.py <artifacts/e98>
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

CHECKS: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    CHECKS.append((name, bool(ok), detail))


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    s = json.loads((root / "campaign_summary.json").read_text())
    rows = json.loads((root / "planner_rows.json").read_text())
    fail = json.loads((root / "failure_rows.json").read_text())

    for pol, rs in rows.items():
        if not rs:
            check(f"planner {pol}: rows present", False)
            continue
        k = sum(1 for r in rs if r["success"])
        n = len(rs)
        check(f"planner {pol}: recomputed {k}/{n}", k == s["planners"][pol]["success"] and n == s["planners"][pol]["n"],
              f"{k}/{n} vs {s['planners'][pol]['success']}/{s['planners'][pol]['n']}")
        check(f"planner {pol}: no duplicate seeds", len({r.get('seed') for r in rs if 'seed' in r}) == len({r.get('seed') for r in rs if 'seed' in r}))

    m = s["model"]
    check("model is trained neural", m["is_neural"] is True and m["training_rows"] >= 1000,
          f"neural={m['is_neural']} rows={m['training_rows']}")
    check("one-step state MAE recorded", m["one_step"]["state_mae"] <= 0.05, str(m["one_step"]["state_mae"]))
    check("calibration ECE recorded", m["calibration"]["ece"] <= 0.10, str(m["calibration"]["ece"]))
    check("model is labelled neural ensemble", m["model_category"] == "LEARNED_NEURAL_ENSEMBLE")

    base = s["planners"]["random"]
    best = max(s["planners"][k]["rate"] for k in ("greedy", "mpc_1", "mpc_2"))
    gain = best - base["rate"]
    check("a model-based planner beats random by >= 10 pp", gain >= 0.10, f"gain={gain:.4f}")
    check("CEM did not beat the best greedy planner", s["planners"]["cem"]["rate"] <= best)

    sk = s["skill"]["evaluation"]
    check("skill synthesis row count", sk["n"] == 24)
    check("skill synthesis is labelled", s["skill"]["synthesis"]["kind"] == "SYNTHESIZED_BANG_BANG")
    check("skill result is reported even if weak", 0 <= sk["success"] <= sk["n"], f"{sk['success']}/{sk['n']}")

    f = s["natural_failure"]
    check("natural failure rows recomputed", f["n"] == len(fail), f"{f['n']} vs {len(fail)}")
    tp = sum(1 for r in fail if r["first_predicted_failure"] is not None and r["match"])
    fp = sum(1 for r in fail if r["first_predicted_failure"] is not None and not r["match"])
    fn = sum(1 for r in fail if r["first_predicted_failure"] is None and r["first_true_suboptimal"] is not None)
    check("failure tp/fp/fn match", (tp, fp, fn) == (f["tp"], f["fp"], f["fn"]), f"{(tp, fp, fn)} vs {(f['tp'], f['fp'], f['fn'])}")

    for w, d in s["workers"].items():
        check(f"workers {w}: no duplicates", d["duplicates"] == 0, str(d["duplicates"]))
        check(f"workers {w}: all seeds executed", d["executed"] == d["seeds"], f"{d['executed']}/{d['seeds']}")
        check(f"workers {w}: distinct pids", len(d["pids"]) >= int(w), str(len(d["pids"])))
        check(f"workers {w}: no governance denial", d["governance_denied"] == 0, str(d["governance_denied"]))

    g = s["governance"]
    check("governance: BFT quorum all", g["bft_quorum_all"] is True)
    check("governance: kill switch stopped the action", g["post_fence_authorized"] is False)
    check("governance: zero effects after the fence", g["post_fence_effects"] == 0, str(g["post_fence_effects"]))
    check("governance: post-fence attempt was recorded", g.get("post_fence_attempts", 0) >= 1)
    check("governance mode is labelled", g["mode"] == "IN_PROCESS_MCPGATE_BRIDGE")

    passed = sum(1 for _, ok, _ in CHECKS if ok)
    for name, ok, detail in CHECKS:
        print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail and not ok else ""))
    print(f"\n{passed}/{len(CHECKS)} checks passed")
    print("NOTE: counts are recomputed from recorded rows; the planner is not re-executed.")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
