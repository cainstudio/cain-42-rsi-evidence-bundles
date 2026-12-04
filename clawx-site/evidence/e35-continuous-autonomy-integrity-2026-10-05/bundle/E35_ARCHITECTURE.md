# E35 Architecture

Continuous autonomy integrity is not a one-time authorization. Every intended action is gated on the
CURRENT integrity state and an authorization bound to that integrity.

```
IDENTITY+AUTHORITY+CAPABILITY+POLICY+TRUST+ASSURANCE+MODEL+TOOL+RUNTIME+DEPENDENCIES+ENVIRONMENT
   -> attestation engine -> Autonomy Integrity Root
   -> CAIO (signed, epoch-bound, freshness-bound)
   -> independent integrity verifier network (diversity-qualified quorum)
   -> governance envelope compliance
   -> authorization bound to integrity_root + component hashes
   -> MCPGate  -> execution
   -> observation -> reconciliation -> integrity update
```

Invariant: NO CURRENTLY VALID INTEGRITY -> NO CURRENTLY VALID AUTHORIZATION -> NO EXECUTION.
