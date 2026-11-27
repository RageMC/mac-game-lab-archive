# Process safety: pkill -f matches prompt text; single scheduler (2026-11-10)
- `pgrep/pkill -f PATTERN` matches the full argv. Our claude -p runs, fanout.py asks and Claude Bash tool shells carry
  prompt/command text in argv, so unanchored patterns like `llama-server` or `launchers/<appid>/` also match them
  (seen: pgrep -f llama-server listed a fanout ask whose prompt mentioned llama-server). Use executable-anchored
  patterns (`^/opt/homebrew/bin/llama-server`) or game-lab.py pkill_safe() (skips claude/node/python/agentiloop, `sh -c`, ancestors).
- runner.py had no single-instance guard: any invocation without a known flag ran a 2nd main loop. Now flock logs/runner.lock
  (exit 75), unknown args refused. fds are non-inheritable, so execv reloads drop and re-take the lock.
- limit_risk() kills runs whenever a usage read is stale and the week is >= 95%: starting Opus there wastes the run.
- Mullion releases checked 2026-11-10: newest still v0.5-alpha.2 (2026-11-03), no DD2 mention (src: https://github.com/dttdrv/mullion/releases).
