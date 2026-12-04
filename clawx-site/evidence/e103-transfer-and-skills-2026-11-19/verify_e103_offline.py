#!/usr/bin/env python3
"""E103 offline verifier (stdlib only, no CAIN imports): recomputes every comparison from rows.json."""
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
    pairs = {"S1_identify_vs_none_grid_visible": ("skilltest_identify_only_grid_visible", "skilltest_none_grid_visible"),
             "S2_composed_vs_none_f9": ("skilltest_composed_grid_f9", "skilltest_none_grid_f9"),
             "S3_composed_vs_none_service": ("skilltest_composed_service", "skilltest_none_service")}
    tpairs = {"T1_grid_to_service": ("transfer_service_G_E", "transfer_service_A_none"),
              "T2_GE_vs_GB_service": ("transfer_service_G_E", "transfer_service_G_B"),
              "T3_service_to_grid": ("transfer_grid_S_E", "transfer_grid_A_none"),
              "reference_in_domain_service": ("transfer_service_S_E", "transfer_service_A_none")}
    for name, (a, b) in list(pairs.items()) + list(tpairs.items()):
        ra, rb = raw[a], raw[b]
        ref = s["skill_tests"].get(name) or s["transfer"].get(name)
        check(f"{name}: same tasks in both arms", [r["id"] for r in ra] == [r["id"] for r in rb])
        check(f"{name}: success recount", sum(r["success"] for r in ra) == ref["success_a"] and sum(r["success"] for r in rb) == ref["success_b"])
        p, n, pv = sign([st(y) - st(x) for x, y in zip(ra, rb)])
        t = ref["steps_b_minus_a"]
        check(f"{name}: sign test recomputed", (p, n) == (t["pos"], t["neg"]) and abs(pv - t["p"]) < 1e-12, (p, n, pv))
    check("skills carry no authority", all(not v["grants_authority"] for v in s["skills"]["accepted"].values()))
    passed = sum(ok for _, ok, _ in C)
    for n, ok, d in C: print(("PASS " if ok else "FAIL ") + n + ("" if ok else f" :: {d}"))
    print(f"\n{passed}/{len(C)} checks passed"); return 0 if passed == len(C) else 1
if __name__ == "__main__": raise SystemExit(main())
