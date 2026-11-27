# /api/oauth/usage 429s (researched 2026-11-17)
Community reports (not official docs): the OAuth usage endpoint returns persistent 429s; retry-after is unreliable (sometimes 0); concurrent sessions share the limit.
Workarounds seen: cache results, serve last good reading on 429, cache errors too.
Our runner already does all three (runner.py _get_usage_locked: 60 s floor, 30 min stale fallback, doubling backoff to 15 min).
Sources:
- https://claudeissues.com/issue/31637-bug-api-oauth-usage-endpoint-aggressively-rate-limits-making-usage-monitoring-un
- https://claudeissues.com/issue/31021-oauth-usage-api-api-oauth-usage-returns-persistent-429-rate-limit
- https://claudeissues.com/issue/30930-bug-api-oauth-usage-endpoint-returns-persistent-429-for-claude-max-users-retry-a
- https://claudeissues.com/issue/31319-statusline-usage-data-unavailable-with-multiple-concurrent-sessions-oauth-rate-l
