# E127 Negative and Partial Results

- **Continuous research:** only 177.87 s measured; 24/7 is **NOT TESTED**.
- **Agent count:** 100 registered, 8 configured, 5 peak real workers; claiming 100 active would be false.
- **API:** SSE endpoint not stream-tested; production gateway route not verified live.
- **Reliability:** two controlled worker kills were recovered, but no multi-day soak, host reboot, or network partition test.
- **Intelligence:** no E126.b metric improved. Causal active still fails its paired test; novel environments still miss H1; adaptation still forgets.
- **Deployment:** no live production or Hugging Face deployment.
- **External review:** BLOCKED.
