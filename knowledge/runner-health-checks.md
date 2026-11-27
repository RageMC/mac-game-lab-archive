# Runner health checks: pitfalls
- A task moved from tasks/ to done/ keeps its queue-time mtime. Never use done/ file mtimes as "last activity"; use runner.log lines.
- `lab_slot_problems` (runner.py) flags an idle active lab slot after 45 min with nothing queued/running. Its "last activity" now also reads the latest runner.log line naming the game.

## 2026-11-04 additions
- `selftest_problems`: runs `runner.py --selftest` at most hourly. It must skip itself inside a selftest (`--selftest` in argv or RUNNER_SELFTEST_CHILD), because the selftest calls health_problems; the unguarded version fork-bombed.
- Selftest asserts that pass a fixed `now` must not depend on live file mtimes (lab/run-blocked.txt); bound such checks with `0 <= now - mtime`.
- `task_not_yet_due`: tasks named with a future YYYYMMDD-HHMM wait until that time.

## 2026-11-04 22:55 additions (supervisor)
- Oversee gap now counts from the last oversee *run* (`last_oversee_run`, `oversee_run_hist`), not only from queueing: a task that waited 4.5 h made two opus audits run 67 min apart. The health check reads both histories.
- tools/digest.sh digests files over 60 KB from their newest 30 KB (`digests/<name>.tail.txt`). runner.log (170 KB) had timed out every time, and its digest was 18 h stale. A timed-out digest is reused only while it is less than 6 h old; health flags digests 6 h or more older than runner.log, REPORT.md or lab/state.json.
- Health: local scout silent for 3 h or more (`inbox/.scout-seen.json` mtime); NEEDS-USER.md sections that ask the user to accept a EULA (the lab accepts EULAs itself).
- freellm-assist.py drops answers that are only fake tool calls (`TOOLCALL`: `<invoke`, `<dots_function_call`, `tool:`/`path:` lines).
- game-lab.py score_risk: +2 for games with a native macOS build, so Windows-only games are tested first.
