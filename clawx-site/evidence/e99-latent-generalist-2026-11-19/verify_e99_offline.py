#!/usr/bin/env python3
"""E99 offline verifier: recompute the heartbeat from raw rows."""
from __future__ import annotations

import json
import sys
from pathlib import Path

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok), detail))


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    s = json.loads((root / "campaign_summary.json").read_text())
    rows = json.loads((root / "planner_rows.json").read_text())
    fail = json.loads((root / "failure_rows.json").read_text())
    for tag in ("gru", "mlp", "random"):
        for key, v in s["results"][tag].items():
            rs = rows.get(f"{tag}_{key}", [])
            k = sum(1 for r in rs if r["success"])
            check(f"{tag} {key}: {k}/{len(rs)}", k == v["success"] and len(rs) == v["n"],
                  f"{k}/{len(rs)} vs {v['success']}/{v['n']}")
    for i in range(3):
        g = s["results"]["gru"][f"greedy_set{i}"]["rate"]
        m = s["results"]["mlp"][f"greedy_set{i}"]["rate"]
        r = s["results"]["random"][f"set{i}"]["rate"]
        check(f"set{i}: recurrent beats MLP by >=10pp", g - m >= 0.10, f"{g-m:.3f}")
        check(f"set{i}: recurrent beats random by >=50pp", g - r >= 0.50, f"{g-r:.3f}")
    check("GRU is labelled latent recurrent neural", s["models"]["gru"]["category"] == "LATENT_RECURRENT_NEURAL")
    check("GRU state MAE recorded", s["models"]["gru"]["state_mae"] < 0.10, str(s["models"]["gru"]["state_mae"]))
    check("skill reported", s["skill"]["evaluation"]["n"] == 50, str(s["skill"]["evaluation"]["success"]))
    check("skill is labelled synthesized", s["skill"]["synthesis"]["kind"] == "SYNTHESIZED_BANG_BANG")
    check("natural failure recomputed", s["natural_failure"]["n"] == len(fail))
    tp = sum(1 for r in fail if r["first_predicted_failure"] is not None and r["match"])
    fp = sum(1 for r in fail if r["first_predicted_failure"] is not None and not r["match"])
    fn = sum(1 for r in fail if r["first_predicted_failure"] is None and r["first_true_suboptimal"] is not None)
    check("failure tp/fp/fn", (tp, fp, fn) == (s["natural_failure"]["tp"], s["natural_failure"]["fp"], s["natural_failure"]["fn"]))
    for w, d in s["workers"].items():
        check(f"workers {w}: no duplicates", d["duplicates"] == 0)
        check(f"workers {w}: all seeds executed", d["executed"] == d["seeds"])
        check(f"workers {w}: distinct pids", len(d["pids"]) >= int(w))
    g = s["governance"]
    check("BFT quorum all", g["bft_quorum_all"] is True)
    check("kill switch stopped action", g["post_fence_authorized"] is False)
    check("zero post-fence effects", g["post_fence_effects"] == 0)
    check("post-fence attempt recorded", g["post_fence_attempts"] >= 1)
    passed = sum(1 for _, ok, _ in CHECKS if ok)
    for name, ok, detail in CHECKS:
        print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail and not ok else ""))
    print(f"\n{passed}/{len(CHECKS)} checks passed")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
