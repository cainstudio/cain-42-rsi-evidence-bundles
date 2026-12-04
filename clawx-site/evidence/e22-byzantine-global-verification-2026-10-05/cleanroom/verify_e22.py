#!/usr/bin/env python3
"""CAIN-42 E22 MVP CLEAN-ROOM VERIFIER (ZERO CAIN imports).

Independently verifies a portable E22 verification package (bundle) using only the Python standard
library and ``cryptography``. It re-implements the canonical encoding and the verification protocol from
the specification. It has no access to, and does not import, any CAIN runtime, database, or helper.

Usage:
    verify_e22.py BUNDLE.json
Exit codes:
    0 = VALID
    1 = INVALID / EXPIRED / REVOKED / UNVERIFIABLE
    2 = usage/IO error
Output: JSON {"status","reasons","checks",...}

This is an independent re-implementation by the same project, not a third-party implementation.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import sys
from typing import Any, Dict, List, Mapping, Optional

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
except Exception:  # pragma: no cover
    Ed25519PublicKey = None  # type: ignore

S = {"grant": "cain.govverify.authority_grant.v1", "authz": "cain.govverify.authorization.v1",
     "request": "cain.govverify.request.v1", "evidence": "cain.govverify.evidence.v1",
     "claim": "cain.govverify.claim.v1", "proof": "cain.govverify.proof.v1",
     "receipt": "cain.govverify.execution_receipt.v1", "certificate": "cain.govverify.certificate.v1",
     "action": "cain.govverify.action.v1", "revocation": "cain.govverify.revocation.v1"}

VALID, INVALID, EXPIRED, REVOKED, UNVERIFIABLE, CONTESTED = (
    "VALID", "INVALID", "EXPIRED", "REVOKED", "UNVERIFIABLE", "CONTESTED")


def cj(x: Any) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def dg(domain: str, obj: Any) -> str:
    return hashlib.sha256(cj({"d": domain, "o": obj})).hexdigest()


def excl(d: Mapping[str, Any], *keys: str) -> Dict[str, Any]:
    return {k: v for k, v in d.items() if k not in keys}


def sig_ok(pub_b64: str, domain: str, body: Mapping[str, Any], sig: str) -> bool:
    if Ed25519PublicKey is None:
        return False
    try:
        pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(pub_b64))
        pub.verify(base64.b64decode(sig), cj({"d": domain, "o": body}))
        return True
    except (InvalidSignature, ValueError, TypeError, Exception):
        return False


class Result:
    def __init__(self) -> None:
        self.status = VALID
        self.reasons: List[str] = []
        self.checks = 0

    def fail(self, status: str, reason: str) -> None:
        order = [VALID, CONTESTED, UNVERIFIABLE, EXPIRED, INVALID, REVOKED]
        if order.index(status) >= order.index(self.status):
            self.status = status
        self.reasons.append(reason)

    def check(self, ok: bool, status: str, reason: str) -> bool:
        self.checks += 1
        if not ok:
            self.fail(status, reason)
        return ok


def verify(bundle: Mapping[str, Any]) -> Dict[str, Any]:
    r = Result()
    public = bundle.get("public") or {}
    policy = bundle.get("policy") or {}
    pkg = bundle.get("package") or {}
    now_ms = int(bundle.get("now_ms", 0))
    epoch = int(public.get("governance_epoch", -1))
    revs = list(public.get("revocations") or [])

    def revoked(target_id: str) -> bool:
        return any(x.get("target_id") == target_id and now_ms >= int(x.get("revoked_at", 0)) for x in revs)

    claim = pkg.get("claim") or {}
    proof = pkg.get("proof") or {}
    evidence = list(pkg.get("evidence") or [])
    grant = pkg.get("grant") or {}
    request = pkg.get("request") or {}
    authz = pkg.get("authorization") or {}
    receipt = pkg.get("receipt") or {}
    cert = pkg.get("certificate") or {}

    # --- required material
    for name, obj in (("claim", claim), ("proof", proof), ("grant", grant), ("authorization", authz),
                      ("receipt", receipt)):
        r.check(bool(obj), UNVERIFIABLE, "MISSING_" + name.upper())

    # --- claim integrity
    if claim:
        want_id = dg(S["claim"], excl(claim, "claim_id", "claim_digest"))[:32]
        r.check(claim.get("claim_id") == want_id, INVALID, "CLAIM_ID_MISMATCH")
        r.check(claim.get("claim_digest") == dg(S["claim"], excl(claim, "claim_digest")),
                INVALID, "CLAIM_DIGEST_MISMATCH")
        r.check(claim.get("governance_epoch") == epoch, INVALID, "CLAIM_EPOCH_MISMATCH")
        r.check(claim.get("policy_version") == policy.get("policy_version"), INVALID, "CLAIM_POLICY_MISMATCH")
        r.check(now_ms <= claim.get("expires_at", 0), EXPIRED, "CLAIM_EXPIRED")
        r.check(not revoked(claim.get("claim_id", "")), REVOKED, "CLAIM_REVOKED")

    # --- evidence chain + integrity
    seen_prev: Dict[str, Optional[str]] = {}
    for e in evidence:
        r.check(e.get("integrity_digest") == dg(S["evidence"], {"body": excl(e, "sig", "integrity_digest"),
                                                                "sig": e.get("sig")}),
                INVALID, "EVIDENCE_INTEGRITY_MISMATCH:" + str(e.get("evidence_id")))
        r.check(sig_ok(e.get("producer_pub", ""), S["evidence"], excl(e, "sig", "integrity_digest"),
                       e.get("sig", "")), INVALID, "EVIDENCE_SIGNATURE:" + str(e.get("evidence_id")))
        r.check(e.get("governance_epoch") == epoch, INVALID, "EVIDENCE_EPOCH_MISMATCH:" + str(e.get("evidence_id")))
        subj = e.get("subject")
        r.check(e.get("previous_evidence") == seen_prev.get(subj), INVALID,
                "EVIDENCE_CHAIN_DIVERGENCE:" + str(e.get("evidence_id")))
        seen_prev[subj] = e.get("integrity_digest")
    have = {e.get("integrity_digest") for e in evidence}

    # --- proof integrity + binding
    if proof:
        r.check(sig_ok(public.get("proof_issuer_pub", ""), S["proof"], excl(proof, "sig", "proof_digest"),
                       proof.get("sig", "")), INVALID, "PROOF_SIGNATURE")
        r.check(proof.get("proof_digest") == dg(S["proof"], excl(proof, "proof_digest")),
                INVALID, "PROOF_DIGEST_MISMATCH")
        r.check(proof.get("claim_digest") == claim.get("claim_digest"), INVALID, "PROOF_CLAIM_MISMATCH")
        r.check(proof.get("authority_reference") == claim.get("authority_reference"), INVALID,
                "PROOF_AUTHORITY_MISMATCH")
        r.check(proof.get("policy_version") == claim.get("policy_version"), INVALID, "PROOF_POLICY_MISMATCH")
        r.check(proof.get("governance_epoch") == epoch, INVALID, "PROOF_EPOCH_MISMATCH")
        refs = set(proof.get("evidence_references") or [])
        r.check(refs.issubset(have), UNVERIFIABLE, "PROOF_EVIDENCE_MISSING")
        r.check(sorted(proof.get("evidence_references") or []) == sorted(claim.get("evidence_references") or []),
                INVALID, "PROOF_CLAIM_EVIDENCE_MISMATCH")
        r.check(not revoked(proof.get("proof_id", "")), REVOKED, "PROOF_REVOKED")
        r.check(now_ms <= proof.get("expires_at", 0), EXPIRED, "PROOF_EXPIRED")

    # --- grant integrity
    if grant:
        r.check(sig_ok(grant.get("issuer_pub", ""), S["grant"], excl(grant, "sig", "grant_digest"),
                       grant.get("sig", "")), INVALID, "GRANT_SIGNATURE")
        r.check(grant.get("grant_digest") == dg(S["grant"], excl(grant, "grant_digest")),
                INVALID, "GRANT_DIGEST_MISMATCH")
        r.check(grant.get("governance_epoch") == epoch, INVALID, "GRANT_EPOCH_MISMATCH")
        r.check(grant.get("effective_ms", 0) <= now_ms <= grant.get("expires_ms", 0), EXPIRED,
                "AUTHORITY_NOT_EFFECTIVE")
        r.check(not revoked(grant.get("grant_id", "")), REVOKED, "AUTHORITY_REVOKED")

    # --- authorization integrity + scope
    if authz:
        r.check(sig_ok(public.get("governor_pub", ""), S["authz"], excl(authz, "sig", "authz_digest"),
                       authz.get("sig", "")), INVALID, "AUTHORIZATION_SIGNATURE")
        r.check(authz.get("authz_digest") == dg(S["authz"], excl(authz, "authz_digest")),
                INVALID, "AUTHORIZATION_DIGEST_MISMATCH")
        r.check(authz.get("action_digest") == dg(S["action"], authz.get("action") or {}),
                INVALID, "ACTION_DIGEST_MISMATCH")
        r.check(authz.get("grant_digest") == grant.get("grant_digest"), INVALID, "AUTHORIZATION_GRANT_MISMATCH")
        r.check(authz.get("governance_epoch") == epoch, INVALID, "AUTHORIZATION_EPOCH_MISMATCH")
        r.check(now_ms <= authz.get("expires_ms", 0), EXPIRED, "AUTHORIZATION_EXPIRED")
        r.check(not revoked(authz.get("authz_id", "")), REVOKED, "AUTHORIZATION_REVOKED")
        act = authz.get("action") or {}
        r.check(act.get("capability") in (grant.get("capabilities") or []), INVALID, "CAPABILITY_NOT_GRANTED")
        r.check(act.get("resource") in (grant.get("resources") or []), INVALID, "RESOURCE_NOT_GRANTED")
        if request:
            r.check(request.get("request_digest") == dg(S["request"], excl(request, "request_digest")),
                    INVALID, "REQUEST_DIGEST_MISMATCH")
            r.check(request.get("action_digest") == dg(S["action"], request.get("action") or {}),
                    INVALID, "REQUEST_ACTION_DIGEST_MISMATCH")
            r.check(sig_ok(public.get("agent_pub", ""), S["request"], excl(request, "sig", "request_digest"),
                           request.get("sig", "")), INVALID, "REQUEST_SIGNATURE")
            r.check(authz.get("request_digest") == request.get("request_digest"), INVALID,
                    "AUTHORIZATION_REQUEST_MISMATCH")

    # --- execution receipt binding
    if receipt and authz:
        r.check(sig_ok(public.get("executor_pub", ""), S["receipt"], excl(receipt, "sig", "receipt_digest"),
                       receipt.get("sig", "")), INVALID, "RECEIPT_SIGNATURE")
        r.check(receipt.get("receipt_digest") == dg(S["receipt"], excl(receipt, "receipt_digest")),
                INVALID, "RECEIPT_DIGEST_MISMATCH")
        r.check(receipt.get("authz_digest") == authz.get("authz_digest"), INVALID,
                "RECEIPT_NOT_BOUND_TO_AUTHORIZATION")
        r.check(receipt.get("action_digest") == authz.get("action_digest"), INVALID, "RECEIPT_ACTION_SUBSTITUTED")
        r.check(receipt.get("tool") == (authz.get("action") or {}).get("tool"), INVALID, "TOOL_SUBSTITUTED")

    # --- authorization must actually have been issued before execution
    if receipt and authz:
        r.check(receipt.get("timestamp", 0) >= authz.get("issued_ms", 0), INVALID, "EXECUTION_BEFORE_AUTHORIZATION")

    # --- certificate must not create authority and must bind
    if cert:
        vpub = (public.get("verifier_pubs") or {}).get(cert.get("verifier_identity", ""))
        r.check(vpub is not None, UNVERIFIABLE, "UNKNOWN_VERIFIER")
        if vpub:
            r.check(sig_ok(vpub, S["certificate"], excl(cert, "sig", "certificate_digest"), cert.get("sig", "")),
                    INVALID, "CERTIFICATE_SIGNATURE")
            r.check(cert.get("certificate_digest") == dg(S["certificate"], excl(cert, "certificate_digest")),
                    INVALID, "CERTIFICATE_DIGEST_MISMATCH")
        r.check(cert.get("grants_authority") is False, INVALID, "CERTIFICATE_GRANTS_AUTHORITY")
        r.check(cert.get("claim_digest") == claim.get("claim_digest")
                and cert.get("proof_digest") == proof.get("proof_digest"), INVALID, "CERTIFICATE_BINDING_MISMATCH")
        r.check(now_ms <= cert.get("expires_at", 0), EXPIRED, "CERTIFICATE_EXPIRED")
        r.check(not revoked(cert.get("certificate_id", "")), REVOKED, "CERTIFICATE_REVOKED")

    return {"status": r.status, "reasons": sorted(set(r.reasons)), "checks": r.checks,
            "verifier": "e22-cleanroom/1.0.0"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("bundle")
    a = ap.parse_args(argv)
    try:
        bundle = json.load(open(a.bundle))
    except Exception as e:
        print(json.dumps({"status": "UNVERIFIABLE", "reasons": [f"IO:{e}"], "checks": 0}))
        return 2
    out = verify(bundle)
    print(json.dumps(out, indent=2))
    return 0 if out["status"] == "VALID" else 1


if __name__ == "__main__":
    sys.exit(main())
