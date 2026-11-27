# API 429 / retry handling (Anthropic) — learned 2026-10-31
- Honor the retry-after header on 429 (seconds); do not send earlier, it only yields more 429s.
- No header: exponential backoff with jitter, capped retry count.
- 429 = your own rate limit (RPM/input TPM/output TPM); 529 = Anthropic overload. Handle them differently.
- SDK built-in retries (default 2, honors retry-after); configure with max_retries.
- A 429 with no retry-after and an enforced_spend_limit code is not transient: stop and alert.
- Rate-limited (429) requests are reported as not billed.
Sources: https://dev.to/claudeguide/claude-api-error-handling-rate-limits-retries-patterns-4nbc ; https://www.developersdigest.tech/blog/ai-api-rate-limit-retry-guide-2026

## Our usage endpoint (runner.py get_usage, learned 2026-10-31)
- Every caller (runner.py watchdog/loop/self-test, tools/pace.py PostToolUse hook) goes through `get_usage()`: one fetch per cache age, flock-serialised, shared cache in lab/.usage-shared.json.
- Failed fetch -> backoff: 300 s, raised to retry-after (max 3600) plus 0-30 s jitter; a "spend" 429 backs off 1 h.
- Log: one "usage check failed" line per backoff window (err_logged_until), not per call.
- The 307 429s came from a fixed 5-min retry that ignored retry-after; the endpoint's retry-after value is not in runner.log, so it is unverified.

## 401 (expired token), 2026-11-04
- The 401 short backoff (~90 s, `auth` flag in `_FAIL`) was already in `_fetch_usage`. The 05:24 and 05:30 Nov 3 lines (323 s, 600 s) predate it: the 600 s was the generic doubling path.
- Gap found: while a stale reading (<30 min) was cached, `get_usage()` never returned None, so the main loop's `claude -p` token refresh never ran. Fix: `c["auth"]` is saved on a 401; `usage_refresh_due()` makes the main loop refresh at most every 5 min; `usage_mark_refresh()` clears the backoff so the next fetch runs at once.
- Test: `usage-401-refresh` in tests/tests.list. Full suite: 136 passed, 0 failed.
