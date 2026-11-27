# Runner: future-stamped discovery tasks starved the queue (2026-11-17 oversee)
- Discovery runs named new finds tasks/<future HHMM>-slug.md (each one hour after the newest), and runner.task_not_yet_due() treated every future stamp as a dated reminder. 11 tasks waited (04:00-15:00) while discovery ran 13x in 90 min (runner.log 23:33-00:57).
- Fix: a future stamp waits only for WILD_RE system schedules or tasks whose name/first 800 chars say due/recheck/remind/not before/revisit/scheduled. Health check flags >=6 discovery runs in 2 h while a non-reminder task waits on a future stamp.
- Also: game-lab.py refuse_user_game() and sweep.py refuse the user's own games (tools/cursorfix.py USER_GAMES, parsed not imported).
