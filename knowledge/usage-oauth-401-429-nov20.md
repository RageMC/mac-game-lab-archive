# Claude usage endpoint: 401 and 429 (research 2026-11-20)
- /api/oauth/usage throttles hard and some reports show no Retry-After: https://claudeissues.com/issue/31021-oauth-usage-api-api-oauth-usage-returns-persistent-429-rate-limit ; https://claudeissues.com/issue/31637-bug-api-oauth-usage-endpoint-aggressively-rate-limits-making-usage-monitoring-un
- Many concurrent sessions saturate the limit for hours: https://claudeissues.com/issue/31319-statusline-usage-data-unavailable-with-multiple-concurrent-sessions-oauth-rate-l
- Headless -p mode does not refresh the OAuth access token: https://claudeissues.com/issue/28827-oauth-token-refresh-fails-in-non-interactive-headless-mode
- Stale refresh token: only re-login recovers: https://claudeissues.com/issue/65761-stale-oauth-refresh-token-causes-persistent-401-invalid-authentication-credentia
- Refresh returns 400 when refresh tokens rotate: https://github.com/anthropics/claude-code/issues/54443
Status: user reports, no official Anthropic statement found. Our runner.log: 438 HTTP 429, 74 HTTP 401 (last 2026-11-20 21:11).
