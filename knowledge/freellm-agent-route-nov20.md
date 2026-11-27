# freellm 'agent' route with tools, 2026-11-20
- Proxy 'agent' route returns no_providers when every tools-capable candidate is circuit-open. On 2026-11-20 that was ovh/* (rate_limit, ~21 h) and kilo/* (rate_limit).
- nvidia/* models in lab/swarm-self/cloud-agent-models.json answer tool calls; la-cloud routes to them automatically.
- Check: `python3 runner.py` health_problems(state) returns 0 problems on 2026-11-20 with la-cloud working.
- Sources: local runs (proxy curl tests, freellmpool conformance run --features chat,tools --providers ovh,kilo, la-cloud PONG test). Upstream rate limits: no public URL.
