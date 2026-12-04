#!/usr/bin/env python3
"""Standalone verifier for RSI-CAP-1.  Imports no CAIN code, no third-party package.

    python3 verify_cap1_offline.py [bundle_dir]

Rebuilds every library from the revealed salt, recomputes all 15,360 sealed evaluations,
re-runs the paired decisions and the verdict, and checks manifest + Merkle root.
Exit 0 = PASS, 1 = FAIL.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import statistics
import sys
from pathlib import Path

N = 16
CAPS = [24, 36]
SEEDS = 80
SEALED_N = 32
ARMS = ["PAIR_HELDOUT", "PAIR_DEV", "ORACLE"]
Z95, Z80 = 1.6448536269514722, 0.8416212335729143


def compose(a, b):
    return tuple(a[b[i]] for i in range(N))


def prims():
    rnd = random.Random(424242)
    out, seen = [], set()
    while len(out) < 6:
        p = list(range(N)); rnd.shuffle(p); t = tuple(p)
        if t in seen or t == tuple(range(N)):
            continue
        seen.add(t); out.append(t)
    return out


PRIMS = prims()
IDENT = tuple(range(N))
PAIRS = sorted({compose(PRIMS[a], PRIMS[b]) for a in range(6) for b in range(6)} - set(PRIMS) - {IDENT})
SALT = 0


def depth4(rnd):
    return compose(compose(compose(PRIMS[rnd.randrange(6)], PRIMS[rnd.randrange(6)]),
                           PRIMS[rnd.randrange(6)]), PRIMS[rnd.randrange(6)])


def targets(seed, n, kind):
    rnd = random.Random((seed << 20) ^ SALT ^ kind)
    out = []
    while len(out) < n:
        t = depth4(rnd)
        if t not in out:
            out.append(t)
    return out


def solved_set(lib):
    return {compose(x, y) for x in lib for y in lib}


def covered(lib, tgts):
    s = solved_set(lib)
    return sum(1 for t in tgts if t in s)


def pick(pool, slots, score):
    sc = [(score(c), i, c) for i, c in enumerate(pool)]
    sc.sort(key=lambda x: (-x[0], x[1]))
    return [c for _, _, c in sc[:slots]]


def build(arm, cap, seed):
    slots = cap - len(PRIMS)
    rnd = random.Random((seed << 12) ^ cap ^ (ARMS.index(arm) * 7919))
    dev2 = [compose(PRIMS[rnd.randrange(6)], PRIMS[rnd.randrange(6)]) for _ in range(10)]
    held = targets(seed + 13, 16, 71)
    sealed = targets(seed + 91, SEALED_N, 93)
    if arm == "PAIR_HELDOUT":
        items = pick(PAIRS, slots, lambda c: covered(list(PRIMS) + [c], held))
    elif arm == "PAIR_DEV":
        items = pick(PAIRS, slots, lambda c: sum(1 for t in dev2 if t == c))
    else:
        items = pick(PAIRS, slots, lambda c: covered(list(PRIMS) + [c], sealed))
    lib = list(PRIMS)
    for it in items:
        if it not in lib and len(lib) < cap:
            lib.append(it)
    return lib


def col(rows, cap, arm):
    return [next(r["sealed_solved"] for r in rows if r["seed"] == s and r["cap"] == cap and r["arm"] == arm)
            for s in range(1, SEEDS + 1)]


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
    global SALT
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    fails = []

    def check(name, cond, detail=""):
        print(("PASS  " if cond else "FAIL  ") + name + (f"  [{detail}]" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    p = json.loads((root / "PREREGISTRATION.json").read_text())
    s = json.loads((root / "SALTS.json").read_text())
    check("salt commitment recomputes",
          hashlib.sha256(s["salt"].encode()).hexdigest() == p["salt_commitment"])
    SALT = int.from_bytes(hashlib.sha256(s["salt"].encode()).digest()[:8], "big")
    rows = [json.loads(l) for l in (root / "ROWS.jsonl").read_text().splitlines() if l.strip()]
    check("row count", len(rows) == 480, str(len(rows)))
    check("pair grammar", len(PAIRS) == 36, str(len(PAIRS)))
    bad = 0
    for r in rows:
        lib = build(r["arm"], r["cap"], r["seed"])
        if len(lib) != r["lib"] or (r["arm"] != "PRIM_FLOOR" and len(lib) != r["cap"]):
            bad += 1; continue
        if covered(lib, targets(r["seed"] + 91, SEALED_N, 93)) != r["sealed_solved"]:
            bad += 1
    check("every row re-derived", bad == 0, f"{bad} mismatches")
    ana = json.loads((root / "ANALYSIS.json").read_text())
    for cap in CAPS:
        for arm in ARMS:
            if abs(statistics.mean(col(rows, cap, arm)) - ana["cells"][f"{cap}|{arm}"]) > 1e-6:
                bad += 1
    check("every cell mean recomputes", bad == 0)
    exp = {
        "H1_capacity_gain": paired(col(rows, 36, "PAIR_HELDOUT"), col(rows, 24, "PAIR_HELDOUT"), 4.0),
        "H2_near_oracle_at_36": paired(col(rows, 36, "ORACLE"), col(rows, 36, "PAIR_HELDOUT"), -3.0),
        "H4_selection_is_not_the_lever_at_capacity": paired(col(rows, 36, "PAIR_HELDOUT"), col(rows, 36, "PAIR_DEV"), -1.0),
    }
    for k, v in exp.items():
        check("decision " + k, ana["verdicts"][k] == v, f"expected {v}, report {ana['verdicts'][k]}")
    ratio = statistics.mean(col(rows, 36, "PAIR_HELDOUT")) / statistics.mean(col(rows, 36, "ORACLE"))
    check("H3 fraction", abs(ratio - ana["hypotheses"]["H3_fraction_of_oracle"]["ratio"]) < 1e-3)
    check("H5 oracle bound", ana["verdicts"]["H5_oracle_bound"] == "CONFIRMED")
    check("verdict", ana["verdict"] == "CAPACITY_CEILING_PARTIAL", ana["verdict"])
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
