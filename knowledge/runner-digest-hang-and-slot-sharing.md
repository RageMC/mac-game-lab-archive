# Runner: digest hang and lab slot sharing (2026-11-04)

- subprocess.run(cmd, capture_output=True, timeout=N) on a shell script kills only the shell on timeout; grandchildren
  that inherited stdout keep the pipe open and communicate() can block indefinitely. Use Popen(start_new_session=True)
  + communicate(timeout) + os.killpg(pid, SIGKILL). runner.py _digest_one does this (tested: 2 s timeout, 0 orphans).
- Serial pre-task digests (3 files x 600 s) held the runner 18 min before a run (04:23-04:41) and likely 01:28-03:05.
  Now parallel, 240 s cap, reuse a digest younger than 45 min.
- "Stay on a game until perfect" plus a single lab slot pinned the lab to Underworlds (57 fps) for 13 h / 17+ attempts
  while 9 retry games waited; the >= 30 fps count did not move. Fix: lab_park_if_capped holds a counted game after a
  round (status "held", stays installed, sweep skips it), maybe_lab alternates held/new via lab["next_pick"].
  Health check: lab_stagnation_problems.
