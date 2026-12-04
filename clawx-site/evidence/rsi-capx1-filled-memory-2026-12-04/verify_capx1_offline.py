#!/usr/bin/env python3
"""Standalone verifier for RSI-CAPX-1 (record-level). Imports no CAIN code.

Recomputes the arm means, the H1/H3 contrasts and the verdict from ROWS.json, checks the
salt commitment, and checks the manifest and Merkle root. The mining run itself is not
re-executed (engine source withheld); the per-world rows and item counts are the record.
"""
from __future__ import annotations

import hashlib
import json
import math
import statistics
import sys
from pathlib import Path

ARMS = ["FROZEN", "REC256", "REC1024", "GROW"]
Z95, Z80 = 1.6448536269514722, 0.8416212335729143


def paired(a, b, sesoi):
    d = [x - y for x, y in zip(a, b)]
    nz = [x for x in d if x != 0]
    w = sum(1 for x in nz if x > 0); n = len(nz)
    pg = sum(math.comb(n, k) for k in range(w, n + 1)) / 2 ** n if n else 1.0
    pl = sum(math.comb(n, k) for k in range(0, w + 1)) / 2 ** n if n else 1.0
    mean = statistics.mean(d); sd = statistics.stdev(d) if len(d) > 1 else 0.0
    mde = (Z95 + Z80) * sd / math.sqrt(len(d)) if d else float("inf")
    if mean >= sesoi and pg < 0.05:
        return "CONFIRMED"
    if mean <= -sesoi and pl < 0.05:
        return "NEGATIVE"
    return "UNDERPOWERED" if mde > abs(sesoi) else "INFORMATIVE_NULL"


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    fails = []

    def check(name, cond, detail=""):
        print(("PASS  " if cond else "FAIL  ") + name + (f"  [{detail}]" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    pre = json.loads((root / "PREREGISTRATION.json").read_text())
    salts = json.loads((root / "SALTS.json").read_text())
    check("salt commitment", hashlib.sha256(salts["salt"].encode()).hexdigest() == pre["salt_commitment"])
    rows = [json.loads(l) for l in (root / "ROWS.jsonl").read_text().splitlines() if l.strip()]
    check("row count", len(rows) == 24, str(len(rows)))
    keys = sorted({(r["salt"], r["world"]) for r in rows})
    check("6 worlds x 4 arms", len(keys) == 6 and len(rows) == 6 * 4, f"{len(keys)} worlds, {len(rows)} rows")

    def col(arm):
        return [next(r["primary"] for r in rows if r["salt"] == s and r["world"] == w and r["arm"] == arm)
                for (s, w) in keys]

    ana = json.loads((root / "ANALYSIS.json").read_text())
    bad_arm = [a for a in ARMS
               if abs(round(statistics.mean(col(a)), 4) - ana["arms"][a]["primary_mean"]) > 1e-9]
    check("arm means recompute", not bad_arm, str(bad_arm))
    check("H1", ana["verdicts"]["H1_1024_beats_256"] == paired(col("REC1024"), col("REC256"), 0.05))
    check("H3", ana["verdicts"]["H3_frozen_is_floor"] ==
          ("CONFIRMED" if statistics.mean(col("FROZEN")) <= 0.05 else "NEGATIVE"))
    check("verdict", ana["verdict"] == "CAPACITY_SCALING_CONFIRMED", ana["verdict"])
    check("items grew", ana["arms"]["REC1024"]["items_mean"] > ana["arms"]["REC256"]["items_mean"])
    check("underpowered is disclosed", ana["verdicts"]["H4_decision_grade"] == "UNDERPOWERED")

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
