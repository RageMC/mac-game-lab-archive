# Lab slot sharing and the health checks (2026-11-04)

- `lab_park_if_capped` holds a game at >= 30 fps (status `held`) only when a `retry*` game waits AND `n >= LAB_CAP` (6) attempts. It runs from two places: the task-finish path (only when the round printed LAB_CONTINUE) and `maybe_lab` when no lab task is queued. A round that is killed by the watchdog reaches neither until it is moved to done/.
- `lab_stagnation_problems` now counts only rounds since `waiting_since` (set by `maybe_lab` while a retry game waits). Counting from game start flagged rounds where no retry game existed.
- Focus-theft events by `labguard` in lab/coexist/guard.log are not yet explained; reproduce in a live lab session.

Related: [[SELF-REVIEW.md]] (2026-11-04 entry).

## 2026-11-04 follow-up
- The `focus-restored by labguard 1050 ms` "thefts" were `selfcheck`'s own probe window (app name `labguard`), logged into the same guard.log as real games. labguard.js now adds `"probe":true` to every event in selfcheck mode; `coexist_problems` skips them (selfcheck.json judges the probe at >1000 ms). Old log lines without the flag stay counted until they age out of 24 h.
- Lab slot idle 63 min (04:23 -> 05:19): not a re-queue of a killed round. `next_task` was FIFO by mtime, so the lab task waited behind the older oversee (04:41-05:03) and self-fix (05:10-05:19) tasks, with digest timeouts adding gaps. The 05:25 watchdog kill was a normal post-result hang. `next_task` now puts `-lab-` tasks first.

## 2026-11-04 21:50: polish cap and round start
- `started` is rewritten by game-lab.py on every re-download, so it cannot count a round. The runner sets `round_since` only when it picks a game; `lab_round_start()` prefers it.
- A game that already counts (>= 30 fps) gets at most LAB_POLISH_CAP=3 attempts per round while an uncounted retry game waits. Uncounted retry games are picked before counted ones. Health: `lab_polish_problems`.
