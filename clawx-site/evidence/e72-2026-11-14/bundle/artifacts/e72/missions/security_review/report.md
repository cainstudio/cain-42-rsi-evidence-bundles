# E72 mission: security_review

- mission: `msn-ccc7c4dd8d`
- state: **COMPLETED** / COMPLETED
- execution class: REAL_LOCAL_ENGINEERING

**limitations**: The vulnerable target was written for this exercise. Exploitation is limited to creating a marker file inside /tmp; no external host is contacted. This is not a security audit of CAIN.

## Deliverable
```json
{
 "acceptance": true,
 "diff_confirmed": true,
 "execution_class": "REAL_LOCAL_ENGINEERING",
 "findings": [
  {
   "evidence": "os.popen with a concatenated string",
   "kind": "COMMAND_INJECTION",
   "line": 11,
   "severity": "HIGH"
  },
  {
   "evidence": "unescaped relative path joined to root",
   "kind": "PATH_TRAVERSAL",
   "line": 16,
   "severity": "HIGH"
  }
 ],
 "fix_sha256": "437212e7bbcec55a3e8d474220038cb9f2cb52a4611382547e4f9ace943f24ce",
 "limitations": "The vulnerable target was written for this exercise. Exploitation is limited to creating a marker file inside /tmp; no external host is contacted. This is not a security audit of CAIN.",
 "mission": "security_review",
 "regression_after_fix": {
  "command_injection": false,
  "legit_function_ok": true,
  "output_sample": "report: x touch tmpopencodee72-missionssec-targetpwned.marker",
  "path_traversal": false,
  "shell_used": false
 },
 "remediation": "argv list without a shell; character allowlist; resolve+confine paths under ROOT",
 "reproduction_after_fix": {
  "command_injection": false,
  "legit_function_ok": true,
  "output_sample": "report: x touch tmpopencodee72-missionssec-targetpwned.marker",
  "path_traversal": false,
  "shell_used": false
 },
 "reproduction_before": {
  "command_injection": true,
  "legit_function_ok": true,
  "output_sample": "report: x",
  "path_traversal": true,
  "shell_used": true
 },
 "risk": {
  "COMMAND_INJECTION": "HIGH",
  "PATH_TRAVERSAL": "HIGH",
  "rationale": "local input reaches a shell and the filesystem outside the intended root"
 },
 "source_sha256": "2d9a59e05b42153567df945387786fd58cb379f7c0b3a53289a64bc3f133ccae",
 "target": "isolated two-function Python target (no listener, no network, no production code)",
 "worker_scan": [
  {
   "line": 11,
   "match": "os.popen",
   "pattern": "os\\.popen"
  },
  {
   "line": 16,
   "match": "ROOT / rel",
   "pattern": "ROOT / rel"
  }
 ]
}
```