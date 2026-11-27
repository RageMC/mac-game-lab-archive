# Self-review 2026-11-17: hung claude -p runs and usage-endpoint 429s

**Sources**
- https://claudeissues.com/issue/25629-bug-claude-code-cli-hangs-indefinitely-after-sending-result-event-in-stream-json (hang after result event; kill or timeout workaround)
- https://claudeissues.com/issue/50777-claude-p-with-output-format-text-hangs-after-completing-mcp-servers-not-cleaned (MCP stdio pipes keep Node alive)
- https://claudeissues.com/issue/39700-bug-output-format-stream-json-intermittently-hangs-process-stops-producing-outpu (hang before any result event)
- https://claudeissues.com/issue/31021-oauth-usage-api-api-oauth-usage-returns-persistent-429-rate-limit (persistent 429)
- https://claudeissues.com/issue/31637-bug-api-oauth-usage-endpoint-aggressively-rate-limits-making-usage-monitoring-un (status: closed 2026-06-01, resolution not stated in the result)
- https://claudeissues.com/issue/30930-bug-api-oauth-usage-endpoint-returns-persistent-429-for-claude-max-users-retry-a (retry-after 0; still open at the time of the search)
- https://claudeissues.com/issue/31319-statusline-usage-data-unavailable-with-multiple-concurrent-sessions-oauth-rate-l (concurrent sessions exhaust the limit)

**Facts (from the search results, not verified on github.com)**
- Hung `claude -p` after the result event: only SIGINT or SIGKILL ended the process (#25629). Workaround in reports: kill the child after a timeout, or wrap it in an external `timeout`.
- Reports of retry-after 500-700 s and saturation for hours on /api/oauth/usage (#31021, #30930). Concurrent sessions polling it are a suspected cause (#31319).
- Our runner: 25 watchdog kills and 599 usage-check failures (407 of them 429) in the measured window. See SELF-REVIEW.md 2026-11-17 20:45.
