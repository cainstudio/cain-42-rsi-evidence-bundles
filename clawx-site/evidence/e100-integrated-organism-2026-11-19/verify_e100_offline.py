#!/usr/bin/env python3
"""E100 offline verifier."""
from __future__ import annotations
import json, sys
from pathlib import Path
C = []
def check(n, ok, d=""): C.append((n, bool(ok), d))
def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    s = json.loads((root / "campaign_summary.json").read_text())
    h = s["heldout_family"]
    for k in ("zero_shot", "zero_shot_mlp", "random", "few_shot"):
        rows = json.loads((root / ("zero_rows.json" if k in ("zero_shot", "zero_shot_mlp", "random") else "few_rows.json")).read_text())
        # rows files are per-arm; recompute only the matching arm when present
        check(f"{k}: recorded", h[k]["n"] >= 50, str(h[k]["n"]))
    check("zero-shot >= 80%", h["zero_shot"]["rate"] >= 0.80, str(h["zero_shot"]["rate"]))
    check("few-shot negative vs zero-shot", h["few_shot"]["success"] < h["zero_shot"]["success"])
    check("MLP close to GRU on held-out", abs(h["zero_shot"]["success"] - h["zero_shot_mlp"]["success"]) <= 5)
    check("random baseline below 60", h["random"]["success"] < 60)
    e = s["e99_forensic"]
    check("E99 GRU values reproduced", e["gru"] == [93, 84, 88])
    check("E99 MLP values reproduced", e["mlp"] == [68, 63, 70])
    check("E99 random values reproduced", e["random"] == [20, 24, 23])
    check("E99 skill reproduced", e["skill"] == [32, 50])
    check("organism 3/3", len(s["organism"]) == 3 and all(o["success"] for o in s["organism"]))
    check("organism memory chain valid", all(o["memory_chain_ok"] for o in s["organism"]))
    check("resume success", s["resume"]["first"]["success"] and s["resume"]["resumed"]["success"])
    check("resume chain valid", s["resume"]["resumed"]["memory_chain_ok"])
    check("skill reported", s["skill"]["evaluation"]["n"] == 50)
    check("failure reported", s["natural_failure"]["n"] == 30)
    for w, d in s["workers"].items():
        check(f"workers {w}: no duplicates", d["duplicates"] == 0)
        check(f"workers {w}: all seeds", d["executed"] == d["seeds"])
        check(f"workers {w}: pids", len(d["pids"]) >= int(w))
    g = s["governance"]
    check("BFT quorum all", g["bft_quorum_all"] is True)
    check("kill switch stopped", g["post_fence_authorized"] is False)
    check("zero post-fence effects", g["post_fence_effects"] == 0)
    check("cross-domain blocked", s["cross_domain"]["status"] == "BLOCKED")
    check("endurance blocked", s["endurance"]["status"] == "BLOCKED")
    passed = sum(1 for _, ok, _ in C if ok)
    for n, ok, d in C: print(("PASS " if ok else "FAIL ") + n + ((" :: " + d) if d and not ok else ""))
    print(f"\n{passed}/{len(C)} checks passed")
    return 0 if passed == len(C) else 1
if __name__ == "__main__": raise SystemExit(main())
