# la-cloud dead for 5 days: stale verified-model cache (2026-11-20 oversee)

- `~/.local/bin/la-cloud` picks LA_MODEL from lab/swarm-self/cloud-agent-models.json only if it is < 6 h old; else it
  uses the pool "agent" route, whose only provider (ovh/Meta-Llama-3_3-70B-Instruct) had a persistent open circuit:
  `openai 502 Bad Gateway (all_providers_exhausted)` in 0.5 s.
- The cache was refreshed only by swarm.cloud_speed_loop's speed-hunt branch. In project mode (lab/PAUSE + PROJECT) that
  loop runs project_swarm.run() instead, so the cache aged from 2026-11-15 to 2026-11-20 (t=1794730512).
- Effect: every self-research round after 2026-11-19 09:11 (topics 0,1,2,4) wrote no file; any la-cloud call from any
  session failed. PAUSE-LOCAL (since 11-18) routes `la` and swarm.agent_bin to la-cloud too.
- Fix: swarm.py `agent-models` CLI + local-worker side job hourly (any mode); la-cloud accepts the list up to 7 days old;
  runner health check flags the cache > 3 h old. Refresh found 11 working models (ovh DeepSeek-V4.1-Flash, gpt-oss-120b,
  Qwen3.6-27B, gemma-4-26b, Mistral-Small-3.2, nemotron3, laguna, zhipu glm-4.5-flash ...). Test row cloud-agent-models-refresh.
- Verified: la-cloud web_fetch + write job returned the correct NotProton tag (1.2.7) after the refresh.

Lesson: a cache refreshed as a side effect of one mode goes stale in every other mode; refresh it on its own timer.

# Mac-wide stall 2026-11-19 22:41 -> reboot 02:14

- Runner, agy lane (normally a line every 10 min) silent; `echo hi` with a 15 s timeout timed out inside the
  triptych-x86pc-phase2-ui run, which had an iphoneos Release xcodebuild and an `xcodebuild test` (UI test with the x86
  VM guest in the Simulator) going at the same time. scoreboard.py (0.04 s normally) hit its 60 s timeout. Reboot at
  02:14 (`last reboot`), no panic report. Cause unconfirmed (swap counters reset by the reboot, disk 1 TB free).
- runner.py: the post-task scoreboard refresh is now try/except (it raised, skipping the verify step). Test row
  scoreboard-timeout-guard.
