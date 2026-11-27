# Assist hook burned keyed free-model quotas (2026-11-21 oversee)

- Measured: each user message made `fanout.py ask` query ~126 models. On 11-21 00:34, 64 of the replies were 502 (pool circuit open), 16 were 429, 9 were 402 Payment Required and 6 were 410 Gone. About 17 had text.
- Provider-wide circuits were open for cloudflare (quota), cohere (no success since 11-13, 159 consecutive rate-limit failures), openrouter (until 19:00), ovh, kilo, groq, gemini, llm7 and aion.
- Cause: every message sent 16 Cohere, 13 OpenRouter and 21 Cloudflare asks. In ask mode each failing model was then retried every 2 s for up to 10 min, because the chain has one model and the deadline is max(3*timeout, 600). 410 and 402 were never marked dead.
- Keyed quotas (src: https://docs.cohere.com/docs/rate-limits — trial keys are limited to 1,000 API calls a month; src: https://openrouter.ai/docs/api/reference/limits — accounts with under 10 credits purchased get 50 `:free` requests a day).
- Fix (tools/fanout.py, backup backups/fanout.py.bak-circuit-1121):
  - circuit_open() reads ~/.config/freellmpool/route_health.json and skips open model and provider (`p/*`) routes.
  - Ask sends to at most FANOUT_ASK_PER_PROVIDER (3) models per provider, fastest first.
  - mark_dead also covers 410 and 402.
  - The retry loop skips dead models, and a one-model chain stops after a non-429 error.
- Verified: a test ask went from 10:04 to 2:18 with 4 answers; map still works (37 s); test-assist PASS; tests/fanout-quota-guard-test.sh PASS. runner health_problems now flags a regression, or 3 settled assist messages with more than half 502/410/402.
- Not fixable by us: the Cohere trial key is likely at its monthly cap (resets with the month). Hugging Face reports 402, so its monthly credits are used up.
