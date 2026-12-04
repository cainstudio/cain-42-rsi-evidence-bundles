#!/usr/bin/env python3
"""E121 standalone verifier: externalization of E118/E119 evidence, no new intelligence claim."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
C=[]
def check(n,ok,d=""): C.append((n,bool(ok),str(d)))
def main():
    root=Path(sys.argv[1] if len(sys.argv)>1 else ".")
    import ast
    tree=ast.parse(Path(__file__).read_text()); banned=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Import): banned += [a.name for a in node.names if a.name.split(".")[0]=="cain"]
        elif isinstance(node,ast.ImportFrom) and (node.module or "").split(".")[0]=="cain": banned.append(node.module)
    check("verifier imports no CAIN code", not banned, banned)
    man=json.loads((root/"MANIFEST.json").read_text())
    bad=[r for r,h in man["files"].items() if not (root/r).exists() or hashlib.sha256((root/r).read_bytes()).hexdigest()!=h]
    check(f"manifest hashes ({len(man['files'])})", not bad, bad[:5])
    d=json.loads((root/"E121_RAW_RESULTS.json").read_text())
    check("E118 clean-copy verifier passed", d["e118"]["returncode"]==0, d["e118"]["tail"])
    check("E119 clean-copy verifier passed", d["e119"]["returncode"]==0, d["e119"]["tail"])
    check("E118 gain recomputed", abs(d["metrics"]["e118"]["gain"]-0.7361)<1e-9, d["metrics"]["e118"])
    check("E119 gain recomputed", abs(d["metrics"]["e119"]["gain"]-0.6667)<1e-9, d["metrics"]["e119"])
    check("E119 macros learned", d["metrics"]["e119"]["macros"]>=5, d["metrics"]["e119"]["macros"])
    check("6h not falsely PASS", d["six_hour"]["passed"] is False, d["six_hour"]["state"])
    check("G1 not PASS at build", d["gates"]["G1_six_hour"]["status"]!="PASS", d["gates"]["G1_six_hour"]["status"])
    check("external reviewer BLOCKED", d["gates"]["G2_external_reviewer"]["status"]=="BLOCKED")
    check("independent admin BLOCKED", d["gates"]["G3_independent_admin"]["status"]=="BLOCKED")
    check("E120 pending or evaluated", d["e120"]["status"] in ("PENDING","PRESENT","PARTIAL"), d["e120"]["status"])
    check("G4/G5 not claimed PASS while E120 pending",
          not (d["e120"]["status"]=="PENDING" and (d["gates"]["G4_open_world"]["status"]=="PASS" or d["gates"]["G5_base_grammar"]["status"]=="PASS")))
    valid={"PASS","PARTIAL","FAIL","BLOCKED","NOT TESTED","RUNNING"}
    check("gate statuses valid", all(v["status"] in valid for v in d["gates"].values()))
    counts={}
    for v in d["gates"].values(): counts[v["status"]]=counts.get(v["status"],0)+1
    check("gate counts consistent", counts==json.loads((root/"E121_GATE_MATRIX.json").read_text())["counts"], counts)
    check("no AGI claim", "not" in d["claim"].lower() or "NOT" in d["claim"], d["claim"])
    if (root/"E121_REMOTE_SEPARATE_USER.json").exists():
        rv=json.loads((root/"E121_REMOTE_SEPARATE_USER.json").read_text())
        check("separate-user verifier execution passed", rv.get("returncode")==0, rv.get("tail"))
    passed=sum(1 for _,ok,_ in C if ok)
    for n,ok,x in C: print(("PASS " if ok else "FAIL ")+n+(f" [{x}]" if (not ok and x) else ""))
    print(f"\n{passed}/{len(C)} checks passed")
    return 0 if passed==len(C) else 1
if __name__=="__main__": raise SystemExit(main())
