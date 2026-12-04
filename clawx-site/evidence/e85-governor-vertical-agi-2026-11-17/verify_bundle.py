#!/usr/bin/env python3
"""Standalone verifier for the E85 positioning evidence bundle. No CAIN imports."""
import base64, hashlib, json, sys
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()

def main():
    here = Path(__file__).resolve().parent
    m = json.loads((here / "MANIFEST.json").read_text())
    payload = {k: v for k, v in m.items() if k not in ("signature_b64", "signer_public_key_b64", "signature_domain")}
    dg = hashlib.sha256(canon(payload)).hexdigest()
    ok = True
    try:
        Ed25519PublicKey.from_public_bytes(base64.b64decode(m["signer_public_key_b64"])).verify(
            base64.b64decode(m["signature_b64"]), dg.encode())
        print("PASS manifest_signature")
    except (InvalidSignature, KeyError, ValueError) as e:
        print("FAIL manifest_signature", e); ok = False
    for f in m.get("files", []):
        p = here / f["path"]
        if not p.exists():
            print("FAIL missing", f["path"]); ok = False; continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        good = h == f["sha256"]
        print(("PASS " if good else "FAIL ") + f["path"] + "  " + h[:16] + "…")
        ok &= good
    print("\n" + ("ALL_CHECKS_PASSED" if ok else "FAILED"))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
