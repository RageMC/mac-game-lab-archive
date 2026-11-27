# Usage endpoint (api/oauth/usage) callers, 2026-11-17

Sources: https://claudeissues.com/issue/31021-oauth-usage-api-api-oauth-usage-returns-persistent-429-rate-limit ; https://claudeissues.com/issue/31637-bug-api-oauth-usage-endpoint-aggressively-rate-limits-making-usage-monitoring-un ; https://claudeissues.com/issue/30930-bug-api-oauth-usage-endpoint-returns-persistent-429-for-claude-max-users-retry-a ; https://claudeissues.com/issue/31319-statusline-usage-data-unavailable-with-multiple-concurrent-sessions-oauth-rate-l

- Live code: only runner.py `_fetch_usage()`, reached only via `get_usage()` -> `_get_usage_locked()` (flock on lab/.usage-shared.json.lock, 60 s floor, 429/401 backoff).
- Callers of get_usage(): runner main loop; `runner.py --usage` (spawned every 5 min by tools/usage-board.py); tools/pace.py hook (every tool call of every Claude session, incl. subagents, via `pace.py --hook`).
- Before 2026-11-17: pace.py kept a private cache (lab/.usage-cache.json) and the selftest called `_fetch_usage()` directly. Both removed; test tests/usage-single-cache.sh guards it.
- Not controllable from here: the Claude CLI's own `claude -p` processes and Claude Code sessions may read the endpoint themselves.
- Old root copies runner.agyiso.py, runner.dd2lessons.py, runner.good.py, runner.prev-20261107.py still contain direct endpoint calls; not launched by local.claude-runner.
