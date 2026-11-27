# Runner parallel lanes (2026-11-09)
- Design: runner.py main() is a scheduler tick; each lane is a thread around one `claude -p`. Lane G: max 1 game-launching task (lane_of: names -lab-/-deep-/sweep/metalsharp/benchmark/mlx/..., or body `game-lab.py run`/`sweep.py`/`steam://run`). Lanes S1..S3: everything else; started by lane_count(). Audit tasks (oversee/self-fix/self-review/memory-upkeep/speedup-triage) claim "*": run only with no other S lane.
- Claims: hot files named in the task body (tools/*, runner*.py, notproton-overlay.json) in running/<task>.md.claims; overlapping tasks wait.
- Only the scheduler loads/saves state.json (atomic replace); lanes send updates via LANE_UPDATES. runner.py reload (execv) waits until all lanes are idle.
- Backstop: RUNNER_LANE=S* makes game-lab.py run and sweep.py exit 3 REFUSED. lab/.lane-g-busy (pid) blocks local-worker sweeps.
- Risk (web): concurrent claude CLI processes race on the single-use OAuth refresh token and can log all sessions out (anthropics/claude-code #24317, #98693, #41507, #43392, #54443). Mitigation: 20 s start gap, login-failure breaker (lanes off 1 h, task re-queued). Watch runner.log for "login failure".
- LESSON: two sessions both used runner.next.py and one overwrote the other's swap on 2026-11-09; use a unique name (runner.<topic>.py) and diff against runner.py before swapping.
- Tests: runner.py --selftest (lanes_selftest), tests/runner-lanes-main-test.py, tests/lanes-findings-sweep-test.py (tests.list lines runner-lanes-*, game-lab-system-lane-refused, findings-env-sweep-direct).
