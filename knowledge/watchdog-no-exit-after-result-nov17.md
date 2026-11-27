# Watchdog "no exit after the result event" (25 kills, 2026-11-02..11-17)

Finding: the watchdog is not too early. The Claude CLI really stays alive after its result event when the agent
left a backgrounded Bash task running (task_started with is_backgrounded true, then a result event while the shell
waits). Example: triptych-x86pc-display-check, 2026-11-17 20:17:32. Its result text is complete; the kill only costs
the run slot (about 180 s). Clean runs exit about 1 s after the result (measured 2026-11-17: haiku with the same
flags, 0.6-1.1 s; with --advisor opus, 0.8 s).

Fix applied: tools/runner-no-background.py (PreToolUse hook in tools/runner-settings.json) refuses Bash with
run_in_background in headless runs. Test: tests/runner-no-background-test.sh. Runner's 180 s grace kept.

Sources: runner.log watchdog lines; logs/20261117-200932-triptych-x86pc-display-check.jsonl (result is last line,
task_started/background_tasks_changed events for bfc7xgjvr, bw0i3tjak, bqvzkxwhv, bvqz1alyg, bte8h038g).
