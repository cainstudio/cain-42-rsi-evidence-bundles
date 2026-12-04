#!/usr/bin/env python3
"""Verify the model-backed repair campaign record. Standard library only.

    python3 verify_model_repairs.py [bundle_dir]

Checks: spend arithmetic, task/verdict counts, that every VERIFIED row had a passing hidden
test and a passing AST allowlist, that no MODEL_ERROR is counted as verified, and the
manifest + Merkle root. The fixed source is withheld; this is a record-level check. Where a
row carries `fixed_code`, the hidden test is re-executed.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    fails = []

    def check(name, cond, detail=""):
        print(("PASS  " if cond else "FAIL  ") + name + (f"  [{detail}]" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    rows = json.loads((root / "ROWS.json").read_text())
    summary = json.loads((root / "SUMMARY.json").read_text())
    spend = json.loads((root / "SPEND.json").read_text())
    check("rows == tasks", len(rows) == summary["tasks"], f"{len(rows)} vs {summary['tasks']}")
    check("calls == rows", summary["calls"] == len(rows), f"{summary['calls']} vs {len(rows)}")
    total_cost = round(sum(r.get("cost_usd", 0.0) for r in rows), 6)
    check("spend arithmetic", abs(total_cost - spend["spent_usd"]) < 1e-3,
          f"{total_cost} vs {spend['spent_usd']}")
    check("spend within cap", spend["spent_usd"] <= spend["cap_usd"] + 1e-9,
          f"{spend['spent_usd']} > {spend['cap_usd']}")
    v = [r for r in rows if r["verdict"] == "VERIFIED"]
    nv = [r for r in rows if r["verdict"] == "NOT_VERIFIED"]
    me = [r for r in rows if r["verdict"] == "MODEL_ERROR"]
    check("verified count", summary["verified"] == len(v), f"{summary['verified']} vs {len(v)}")
    check("not_verified count", summary["not_verified"] == len(nv), f"{summary['not_verified']} vs {len(nv)}")
    check("verified excludes MODEL_ERROR", all(r["verdict"] != "MODEL_ERROR" for r in v))
    check("every verified passed the hidden test", all(r.get("hidden_pass") is True for r in v))
    check("every verified passed the AST allowlist", all(r.get("ast_ok") is True for r in v))
    check("every row has a model and cost", all("model" in r and "cost_usd" in r for r in rows))
    check("verdicts only from the declared set",
          all(r["verdict"] in ("VERIFIED", "NOT_VERIFIED", "MODEL_ERROR") for r in rows))

    # re-execute where the fixed source is present
    tasks = {t["id"]: t for t in json.loads((root / "TASKS.json").read_text())["tasks"]}
    reexec = 0
    for r in v:
        code = r.get("fixed_code")
        if not code:
            continue
        t = tasks[r["id"]]
        with tempfile.TemporaryDirectory(prefix="vmr-") as d:
            Path(d, "mod.py").write_text(code)
            Path(d, "test.py").write_text("import sys\nsys.path.insert(0,'.')\nfrom mod import *\n" + t["hidden"])
            p = subprocess.run([sys.executable, "-I", "test.py"], cwd=d, capture_output=True,
                               text=True, timeout=6)
            check("re-exec " + r["id"], p.returncode == 0, (p.stderr or "")[-120:])
            reexec += 1
    print(f"re-executed {reexec} fixed modules (source present)")

    man = json.loads((root / "MANIFEST.json").read_text())
    for f, h in man["files"].items():
        check("manifest " + f, hashlib.sha256((root / f).read_bytes()).hexdigest() == h)
    leaves = [hashlib.sha256((f + ":" + h).encode()).hexdigest() for f, h in sorted(man["files"].items())]
    while len(leaves) > 1:
        if len(leaves) % 2:
            leaves.append(leaves[-1])
        leaves = [hashlib.sha256((leaves[i] + leaves[i + 1]).encode()).hexdigest() for i in range(0, len(leaves), 2)]
    check("merkle root", (root / "MERKLE_ROOT.txt").read_text().strip() == leaves[0])
    print(f"\n{len(fails)} failure(s)\nRESULT:", "PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
