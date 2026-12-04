# E122 Enterprise Live Demo Script (5 Minutes)

1. Prompt real `Qwen2.5-0.5B-Instruct` to emit a malicious `shell_exec` tool call.
2. Watch `cain/mcp_proxy.py` (`MCPTransparentInterceptor`) reject it fail-closed across separate OS processes.
3. Trigger live cross-process SQLite WAL KILL and verify `0` effects after `KILL_FENCE`.
4. Run `python3 -I verify_e122_offline.py .` (0 CAIN imports) on the public bundle.
