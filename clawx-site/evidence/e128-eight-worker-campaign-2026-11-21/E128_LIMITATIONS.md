# E128 Complete Limitations Report

**Entity:** FIRME AI CORPORATION · **System:** CAIN-42 · **Evolution:** E128 · **AGI Status:** AGI NOT ESTABLISHED

1. **Constructed Environments & Same-Team Authorship:** All 8 experimental domains use procedurally constructed environments and mechanisms authored by the same engineering team as the CAIN engines. Strong performance on constructed benchmarks does not prove open-world general intelligence.
2. **Small Local Quantized LLMs (0.5B–1.5B) & Hybrid Split:** Of the 2,000 valid trials, 64 (8 per worker across all 8 workers) executed real neural LLM inference via local Ollama (`qwen2.5:0.5b`, `qwen2.5:1.5b`, `qwen2.5-coder:1.5b` on CPU at $0.00 paid spend), while 1,936 executed symbolic/Bayesian/planning engines. Both are strictly segregated in every record (`worker_type`). Paid frontier cloud APIs were intentionally not called ($0.00 paid budget).
3. **No Official External Benchmarks or Human Baseliners:** ARC-AGI-2, ARC-AGI-3, and METR/HCAST/RE-Bench are `BLOCKED_UNAVAILABLE`. Worker 4's interactive grids and Worker 6's L1–L5 missions are clearly labeled internal proxies.
4. **Zero External Independent Reproductions:** Worker 8's 7 domain audits are explicitly classified `internal_reproduction`. Independent third-party reproduction remains OPEN.
5. **Single-Host SQLite WAL Queue:** The durable campaign scheduler runs on one host with SQLite WAL; it is NOT distributed and NOT Byzantine fault tolerant.
6. **Loopback Governance Keys:** MCPGate's Ed25519 issuer and kill-switch keys run on one host without remote hardware enclave attestation.
7. **Live Production API & Legacy Page Contradictions:** Static HTML pages (`clawx.click`, `cainstudio.online`, `mcpgate.online`) serve E128 strips from disk, but `cain-platform-gateway.service` (started 2026-11-21T04:32:34Z) has not been restarted, so live `/api/v1/research/*` returns 404 until an authorized reload. Legacy `Proto-VAGI` sections remain lower down on existing pages.
8. **No Headless Browser Installed:** Mobile/responsive markup and JS syntax (`node --check`) passed, but live headless-browser visual screenshots are BLOCKED (no chromium/playwright installed).
9. **Hugging Face Space Not Pushed:** Local HF Space files were assessed and remain unpushed without explicit deployment authorization.
10. **AGI Status:** AGI is **NOT ESTABLISHED**. Neither 2,000 trials nor Merkle-verified evidence hashes establish AGI.
