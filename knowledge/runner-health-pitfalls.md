# Runner health-check pitfalls (2026-11-01 oversee)
- A health check that counts log lines must match the logging rate: "waiting to install" was throttled to 1/h, so the
  ">=5 per hour" check could never fire. Track a start time in state (`lab_blocked_since`) instead.
- Audit records written by an old counter keep firing for their whole window. health_problems() now re-audits each
  la-violations.log entry with the current counter (`audit_run(..., record=False)`, cwd from the jsonl init event).
- Selftests must not write to runner.log: the la-audit selftest logged 8 fake "la-skipped selftest" WARNINGs in 3 h, and
  the local-model digest then reported "la integration non-functional".
- Problems already handed to the user ("(see NEEDS-USER)") are excluded from self-fix triggers; otherwise a 3-hourly
  haiku self-fix re-runs on something code can't fix. The real fix for launcher stalls is an automatic Play click
  (task 20261101-0215-lab-auto-play-click).
- When the knowledge index moved to a hub (INDEX.md + knowledge/index/<group>.md), tests that grepped INDEX.md broke;
  grep both.
Related: [[runner-memory]], [[runner-usage-api]].
- (2026-11-01 02:45 oversee) Timestamps set by maybe_*() (last_oversee) lived only in memory until the end of the next
  run; the runner restarted at 02:17 with no "reloading" line and queued a second opus oversee 85 min after the first.
  The main loop now saves state right after the maybe_*() calls; health check flags oversee runs < 2 h apart.
- A parsed-but-unused flag hides failures: content_log_activity() had "canceled" since Oct 31 but nothing read it.

## 2026-11-01 22:00 oversee
- A self-fix had raised FIVE_STOP/WEEK_STOP/PACE_TARGET/WEEKLY_RESERVE to 98 ("end each window near 100%"); the supervisor's
  stop lines are 93% (5h) / 95% (week). Restored; health_problems() now flags any value above 93/95; tests line runner-stoplines-93-95.
- maybe_lab() only ran on cycles that started a Claude task, so while the pace gate held tasks back (15:07-18:25) no game
  was installed even though installs cost no Claude usage. It now also runs in the pace-gate and rest branches.
- "cause ''" in the nonui log line is just why[:60] truncating at the quote, not an empty cause.

## Hung `claude -p` runs (2026-11-03)
- A timeout checked inside `for line in p.stdout` never fires when output stops; the Nov 3 run went silent 01:13-10:58 (tool heartbeats every 30 s also stopped) and blocked the runner through the weekly reset.
- Fix in runner.py: watchdog thread enforces RUN_TIMEOUT, a 30 min silence limit, and "no exit 3 min after the result event" (known CLI bug); child runs in its own session and is killed with killpg so grandchildren cannot keep the pipe open; SIGTERM to the runner kills the child group.
- Caveat: a grandchild that calls setsid itself leaves the group and can still hold the pipe (forge.lthn.ai commit 73ed30d).
- Tests that fail in every run for 12 h+ are now a health problem (logs/tests-history.log); "pre-existing" is not an answer. The 93/95 test was stale: stop lines are 98 by the user's 11-02 goal.

## 2026-11-05 (oversee)
- Under a binding weekly pace (week used == even line), Claude tasks run only every 1-2 h. Scripted lab steps must not wait
  for them: the runner now runs `game-lab.py run <appid> 300` itself when a download finishes (lab_baseline) and holds the
  Claude test task until it ends. Task order is game test > per-game deep dive > other lab > rest (task_rank).
- A runner killed mid-run (SIGKILL, no traceback in launchd.out, no DiagnosticReports, no reboot) leaves its task in running/.
  `launchctl print gui/$UID/local.claude-runner` showing `runs = 1` after such a gap means the job was bootstrapped again,
  not KeepAlive-restarted. Startup now re-queues any running/ task with no live claude process; downtime >35 min is logged.
- Selftest temp dirs named by pid (/tmp/lab-defer-selftest-<pid>) must be wiped first: 1323 leftovers made pid reuse inject
  stale files, which was the "flaky" 149/1 and 160/4 suite results.
Sources: https://github.com/D0n9X1n/copilot-relay/wiki/EN-macOS-LaunchAgent, https://codemia.io/knowledge-hub/path/what_is_killed9_and_how_to_fix_in_macos_terminal

## 2026-11-07 supervisor findings
- macOS "Developer Tools Access is trying to take control of another process" password dialog appears when a run attaches
  a debugger/profiler (lldb, debugserver, sample, vmmap, dtruss) and DevToolsSecurity is off. Only the user can answer it;
  keyword regexes ("password") then misread it as a sign-in. Now: runner-read-guard ATTACH blocks those tools in runs,
  runner dismisses the dialog with Escape via the Accessibility helper (AWAY only), DEVTOOLS regex excluded from sign-in.
- Strict rank ordering + a binding pace gate = starvation: a game test that is always re-queued wins every slot. Age-based
  promotion (task_rank(name, age)) is required for audits and maintenance tasks.
- la-cloud (agent loop) is slow for one-shot summaries; it re-reads files with tools. One plain llm.py cloud() request
  answers in ~17 s (tools/digest.sh).
- Local-GPU-only swarm jobs vanish while a game runs; route them to la-cloud then (swarm.agent_bin()).

## 2026-11-23 — Rank and delegate eligibility are independent

An overdue system audit can rank first with zero Claude system slots at 93% weekly usage. The usage board must classify supervisor audits by task type because their prompts mention lab logs. Once an audit moves to another lane, the scheduler must check that lane's pending jobs and result timestamps before issuing another audit. Regression: `tests/supervisor-audit-routing-test.py`.
