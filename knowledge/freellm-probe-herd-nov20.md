# Free-model pool: hourly tool-call probe rate-limited every provider (2026-11-20 oversee)

- swarm.cloud_agent_models() started one la-cloud per listed proxy model (159) at the same time, hourly. route_health.json
  showed provider-wide failures clustered at the probe times (26 at 15:00-15:02, 15 at 12:0x); aion, cloudflare, cohere,
  gemini, groq, kilo, requesty circuits were open with rate_limit/provider_quota, and only 2 nvidia models passed, so
  la-cloud, fanout and the assist hook shared a thin pool. Self-fix 15:00 called it "transient quota, no code change".
- Fix: skip open circuits, probe one model at a time per provider, max PROBE_PER_PROV=4 per provider per round
  (previous passes first), keep models that passed within 6 h unless they failed this round. First run: 46 probed in
  28 s, 5 passed (3 nvidia + zhipu glm-4.5/4.7-flash).
- runner.py la-cloud health check now tries the cloud-agent fallback models (0.9 s) before restarting the proxy and
  running a 40-target conformance burst; the 'agent' route only contains ovh/kilo, so that burst ran every hour.
- Pollinations keyless limit: 1 reply per 45 s per IP (HTTP 402 text) - sequential probing still trips it.
- Tests: tests/swarm-probe-throttle.sh, tests/health-probe-order.sh.
Sources: local route_health.json / la-cloud probes only.
