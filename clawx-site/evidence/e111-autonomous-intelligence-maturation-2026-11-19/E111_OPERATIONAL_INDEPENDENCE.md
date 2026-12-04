# E111 Operational Independence

## Local (loopback, separate OS processes)

| Case | Result |
|---|---|
| coordinator killed: resource rejects unknown, honours pre-issued, fences on emergency KILL | PASS |
| coordinator restart: revocation state survives (no new permit) | PASS |
| coordinator restart: a new mission works after recovery | PASS |
| resource partition: no effect while the resource is unreachable | PASS |

Coordinator killed: the resource refused an unknown request, honoured a pre-issued permit, and fenced that same
permit after an emergency KILL. Restart preserved revocation. A resource partition produced no effect.

## Remote resource (second host)

Status: **PARTIAL** on `45.76.169.191`.
- remote: valid permit executes: PASS
- remote: second valid permit executes: PASS
- remote: replayed permit refused: PASS
- remote: forged permit refused: PASS
- remote: KILL applied at resource: PASS
- remote: permit after KILL refused: PASS

Remote effects recorded: **2** (two valid permits; replay,
forgery and post-KILL were refused).

## Verdict

Physical independence: **PARTIAL**. Administrative independence:
**BLOCKED**. A full PASS requires independent administration, which was not
available. No multi-region claim is made from containers or from two owner-administered machines.
