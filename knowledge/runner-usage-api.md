# Usage readings: formats and the Oct 30-31 misread (checked 2026-10-31)
- `GET https://api.anthropic.com/api/oauth/usage` (header `anthropic-beta: oauth-2025-04-20`): `five_hour` / `seven_day`
  objects with `utilization` as a PERCENT (0-100, e.g. 27.0) and ISO `resets_at`. Undocumented; returns 429 when polled
  often (runner + pace hook share lab/.usage-shared.json, one fetch/min max).
- The CLI's stream-json `rate_limit_event` → `rate_limit_info.unifiedWindows.five_hour.utilization` is a FRACTION
  (0.41 = 41%) with epoch `resetsAt`. Both agreed exactly on 2026-10-31 04:4x (41% vs 0.41).
- Bug fixed 2026-10-31: runner `_pct()` multiplied values <= 1.0 by 100, so the first 1% after every 5 h reset read as 100%.
  Signature: "pacing: 5h 100% -> sleeping 29x min" (100% with ~5 h left = impossible). Hit 00:21, 05:21, 15:21 Oct 30 and
  01:21 Oct 31: ~15 h of runner sleep, watchdog kills, and the global pace hook slowed every session 9 min per tool call.
  Two reviews had called these "real usage". Now: `_pct` never rescales; `usage_implausible()` rejects stop-line readings
  < 30 min after a reset; `health_problems()` cross-checks the endpoint against the CLI event (`usage_crosscheck()`).
  Test: tests/usage-parse.sh.
- 5 h windows observed fixed-length and chained (00:21, 05:21, 10:21 ...), not rolling. 1% of 5 h ≈ 0.066% of the week
  (5h 0→76% moved the week 17→22%).
Sources: https://docs.rs/crate/aip-cli/latest/source/src/claude/usage.rs (sample `"utilization": 42.0`),
https://github.com/robinebers/openusage/commit/9e276bf, local logs.
