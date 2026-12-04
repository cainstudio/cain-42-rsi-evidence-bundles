#!/usr/bin/env python3
"""E104 offline verifier (stdlib only, no CAIN imports): recomputes every comparison from rows.json."""
import hashlib, json, math, sys
from pathlib import Path
C = []
def check(n, ok, d=""): C.append((n, bool(ok), str(d)))
def sign(d):
    p = sum(x > 0 for x in d); n = sum(x < 0 for x in d); m = p + n; k = min(p, n)
    return p, n, (min(1.0, sum(math.comb(m, i) for i in range(k + 1)) / 2 ** m * 2) if m else 1.0)
st = lambda r: r["steps"] if r["success"] else 60
def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    man = json.loads((root / "MANIFEST.json").read_text())
    for rel, h in man["files"].items():
        check(f"hash {rel}", hashlib.sha256((root / rel).read_bytes()).hexdigest() == h)
    raw = json.loads((root / "rows.json").read_text()); s = json.loads((root / "summary.json").read_text())
    pairs = {"H1_grid_all": ("grid_learned", "grid_none"),
             "H2_service_lock": ("lock_learned", "lock_none"),
             "service_plain": ("service_learned", "service_none")}
    tpairs = {}
    for name, (a, b) in list(pairs.items()) + list(tpairs.items()):
        ra, rb = raw[a], raw[b]
        ref = s["tests"][name]
        check(f"{name}: same tasks in both arms", [r["id"] for r in ra] == [r["id"] for r in rb])
        check(f"{name}: success recount", sum(r["success"] for r in ra) == ref["success_a"] and sum(r["success"] for r in rb) == ref["success_b"])
        p, n, pv = sign([st(y) - st(x) for x, y in zip(ra, rb)])
        t = ref["steps_b_minus_a"]
        check(f"{name}: sign test recomputed", (p, n) == (t["pos"], t["neg"]) and abs(pv - t["p"]) < 1e-12, (p, n, pv))
    check("skill carries no authority", s["acceptance"]["skill"]["grants_authority"] is False)
    v = s["acceptance"]
    ok_rule = v["validation_ok"] and v["confirmation_ok"]
    check("acceptance verdict follows the preregistered rule", v["verdict"] == ("ACCEPTED" if ok_rule else "REJECTED"), v["verdict"])
    tr = raw["training"]
    check("bandit pull counts recomputed", all(sum(1 for r in tr if str(r["m"]) == k) == n for k, n in s["learning"]["pulls"].items()))
    passed = sum(ok for _, ok, _ in C)
    for n, ok, d in C: print(("PASS " if ok else "FAIL ") + n + ("" if ok else f" :: {d}"))
    print(f"\n{passed}/{len(C)} checks passed"); return 0 if passed == len(C) else 1
if __name__ == "__main__": raise SystemExit(main())
