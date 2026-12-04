#!/usr/bin/env python3
"""E105 offline verifier (stdlib only, no CAIN imports)."""
import hashlib, json, math, sys
from pathlib import Path
C = []
def check(n, ok, d=""): C.append((n, bool(ok), str(d)))
def mc(a, b):
    n01 = sum(1 for x, y in zip(a, b) if x and not y); n10 = sum(1 for x, y in zip(a, b) if y and not x); n = n01 + n10
    return n01, n10, (min(1.0, sum(math.comb(n, i) for i in range(min(n01, n10) + 1)) / 2 ** n * 2) if n else 1.0)
def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    for rel, h in json.loads((root / "MANIFEST.json").read_text())["files"].items():
        check(f"hash {rel}", hashlib.sha256((root / rel).read_bytes()).hexdigest() == h)
    raw = json.loads((root / "rows.json").read_text()); s = json.loads((root / "summary.json").read_text())
    for name in ("edge_lock", "grid_key_door", "grid_other"):
        a, b = raw[f"{name}_w0.5"], raw[f"{name}_w0.0"]; t = s["tests"][name]
        check(f"{name}: same tasks", [r["id"] for r in a] == [r["id"] for r in b])
        check(f"{name}: success recount", (sum(r["success"] for r in a), sum(r["success"] for r in b)) == (t["success_a"], t["success_b"]))
        x, y, p = mc([r["success"] for r in a], [r["success"] for r in b])
        check(f"{name}: McNemar recomputed", (x, y) == (t["mcnemar"]["a_only"], t["mcnemar"]["b_only"]) and abs(p - t["mcnemar"]["p"]) < 1e-12)
    for k in ("edge", "grid"):
        pr = raw[f"practice_{k}"]
        check(f"practice {k} recount", sum(r["success"] for r in pr) == s[f"prior_{k}"]["practice_solved"])
    v = s["tests"]["verdicts"]
    check("H1 verdict matches McNemar", v["H1"] == (s["tests"]["edge_lock"]["mcnemar"]["p"] < 0.05 and s["tests"]["edge_lock"]["mcnemar"]["a_only"] > s["tests"]["edge_lock"]["mcnemar"]["b_only"]))
    check("guardrail verdict matches the prior's own report", v["H2_guardrail_prior_off"] == (not s["prior_grid"]["informativeness"]["usable"]))
    passed = sum(ok for _, ok, _ in C)
    for n, ok, d in C: print(("PASS " if ok else "FAIL ") + n + ("" if ok else f" :: {d}"))
    print(f"\n{passed}/{len(C)} checks passed"); return 0 if passed == len(C) else 1
if __name__ == "__main__": raise SystemExit(main())
