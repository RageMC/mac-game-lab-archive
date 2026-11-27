# Digest timeouts and agy cooldown spin (2026-11-20 oversee)
- Every runner task start waited 240 s (DIGEST_TIMEOUT) because tools/digest.sh called llm.cloud with timeout=50 per
  model over 5 models; ovh/* routes go through fanout.call with max(timeout, 200), so worst case ~550 s, then an
  uncapped la-cloud agent loop. One cloud call on a 30 KB tail answers in ~19 s when the first model is up.
  Fix: llm.cloud(budget=) total deadline (per-model timeout = min(timeout, time left)); digest.sh budget 140 s +
  la-cloud 80 s under a perl fork/setpgrp/alarm watchdog that kills the process group; `la` skipped under PAUSE-LOCAL.
- agy-lane.py: on agy-run rc 75 (quota cooldown) the worker thread renamed the task back into the queue and slept
  600 s. The main loop only limits by MAX_PAR (3) and there were 2 tasks, so it restarted the task every 20 s.
  Fix: write `not-before: now+600` and return. Health check counts waits per task per 15 min.
- Lesson: a sleep inside a worker thread is not a queue hold when the job file is already visible to the scheduler.
