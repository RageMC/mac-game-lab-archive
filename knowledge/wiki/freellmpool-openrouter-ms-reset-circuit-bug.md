---
type: concept
title: freellmpool OpenRouter ms reset circuit bug
aliases: ["freellmpool openrouter ms reset circuit bug"]
tools: []
games: []
status: unknown
origin: fileback
updated: 2026-11-15
sources: ["https://openrouter.ai/blog/tutorials/llm-api-rate-limits/", "https://openrouter.ai/docs/api/reference/limits"]
---
# freellmpool OpenRouter ms reset circuit bug

## Current
- Symptom: every OpenRouter model in the freellm proxy answered "skipped (persistent circuit open)" for ~44 h (since 2026-11-13 ~17:15). route_health.json had `openrouter/*` open_until = 1794600960000 (ms value stored as seconds). (src: query 2026-11-15)
- Cause: OpenRouter sends `X-RateLimit-Reset` as a Unix timestamp in MILLISECONDS (src: https://openrouter.ai/docs/api/reference/limits , https://openrouter.ai/blog/tutorials/llm-api-rate-limits/). freellmpool client.py `_retry_after_seconds` treats any value >= 1e9 as epoch seconds, so the delay became ~1.79e12 s; route_health.py used it uncapped as the circuit cooldown. (src: query 2026-11-15)
- Local patch (uv tool dir site-packages/freellmpool, backups *.bak-msreset): client.py divides values >= 1e12 by 1000; route_health.py caps any reset hint at 24 h. route_health.json routes with open_until > 2 days were reset (backup ~/.config/freellmpool/route_health.json.bak-msreset). Verified: header ms/s/delay forms all give ~60 s / 30 s; after the fix OpenRouter got a normal 60 s rate-limit cooldown. (src: query 2026-11-15)
- A `uv tool upgrade freellmpool` drops the patch: runner.py health_problems() flags "freellmpool ms-reset patch missing" and any circuit open > 2 days; tests.list line freellm-ms-reset-patch. Re-apply the two edits above (search for "epoch MILLISECONDS" / "bad header units"). (src: query 2026-11-15)
- Not shared upstream (rules). (src: query 2026-11-15)
- swarm.project_topics() took the text before "1." in STATUS.md "Not done yet" (the "no IPA until every item below is done" sentence) as a topic: 9192 of 16089 confirmed findings (57%) were filed under it. Fixed: items[1:]. (src: query 2026-11-15)
- project_swarm.py: 402 Payment Required (Hugging Face credits used up) counted as hard error now (bench 6 h after 3), verify() errors too; errors.log rotates at 4 MB (was 12.5 MB, 84% refill lines); digest backlog > 1.5 MB is parked (offset jumps to newest 400 KB, raw text stays in SWARM-CONFIRMED.md), 3 more fallback digest models. (src: query 2026-11-15)
- The digest competes with the nonstop swarm for provider rate limits (26 of 154 routes open at 11:25, mostly rate_limit). That is the swarm working at the free tier's limit, not a fault. (src: query 2026-11-15)

## Superseded
- (none yet)

## Sources
- https://openrouter.ai/blog/tutorials/llm-api-rate-limits/
- https://openrouter.ai/docs/api/reference/limits
See also: [[lab-system-notes]]
