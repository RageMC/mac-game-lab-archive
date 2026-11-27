# Oversee 2026-11-13 07:20 findings

- Lane G order bug: task_rank() matched only `-lab-<appid>.md`, so `20261113-0545-lab-2322010-rerun.md` (GoW Ragnarok, the
  only active game, no launch attempt for 14 h) ranked 2, same as `-lab-test-findings-N` stacks for KCD2/DD2 items, and
  waited behind them. Fixed: `-lab-\d+(-suffix)?.md` ranks 0. Health check: active game with no result/sweep/baseline in 12 h.
- The CrossOver Preview wineserver-x86 (pid 60260) "of the user" was started 2026-11-12 13:40:17, the same second as a lab
  nxm test Vortex (pids 60254/60286, killed by local-worker 20:57 "stopped lab test Vortex"). Its services stayed up 17 h.
  game-lab can-run ignores it (ok). The RULES forbid killing that bottle, so it was left alone.
- local-worker.wine_running() regex `^[^ ]*wineserver` does NOT match `/Applications/CrossOver Preview.app/...` (space in
  path), so the worker was not blocked by it (the 2026-11-13 self-review's worry about runner.py:976 / local-worker was moot).
- Local speed-hunt agents ran only under lab/PAUSE; with the lab on, the worker idled ("everything digested") and
  agent-health 'local' showed 0 rows for 116 h. Now an idle pass runs swarm.speedhunt(n_cloud=0) (focus game topics).
- swarm self-research appended a non-row echo ("The content of the self-3.md document"); now only `|` rows with a URL are kept.
- BlockRun (https://blockrun.ai/api/v1, src: https://blockrun.ai/signal/free-llm-api-no-key-models-you-can-curl) answers with
  no key, but every model id asked for (free or paid) was answered by nvidia/nemotron-3-nano-omni-30b-a3b-reasoning
  (response "model" field). provider-check: 2/3 correct in 110.5 s -> rejected.
- GoWR web check: CrossOver 26 (Feb 2026) lists God of War Ragnarok as newly supported
  (src: https://alternativeto.net/news/2026/2/crossover-26-released-with-wine-11-ntsync-on-linux-and-support-for-many-new-games-on-mac,
  https://appleinsider.com/articles/26/02/10/crossover-26-update-adds-compatibility-for-blockbuster-expedition-33-and-helldivers-2);
  F16C patch still cited for Steam version (src: https://community.pcgamingwiki.com/files/file/3214-god-of-war-ragnarök-f16c-patch,
  https://www.applegamingwiki.com/wiki/God_of_War_Ragnarök).

## 2026-11-13 07:55 addendum (root cause of the idle local agents)
- tools/macload.py game_running() used `pgrep -f "wineserver(-x86|-arm64)?( |$)|..."`: it matched the idle CrossOver Preview
  wineserver-x86 AND swarm python processes whose prompt text contains "wineserver". local_agents() returned 0, so
  every speedhunt round started 0 local agents ('local' agent-health 0/3 rows, 116 h). Fixed on `ps -axo comm=`
  (executable paths only). After: {'game': False, 'local_agents': 3}. A hand `la` job answered correctly (agent-fast).
- The same argv false-match risk exists in game-lab.py WINE_RE (pgrep -f, unanchored `(^|/)wineserver( |$)`); not changed
  this run (lane G owns game-lab.py claims). The earlier local-worker idle-branch edit was redundant and reverted.
- swarm.stale() treated GAME-RESEARCH.md / research-to-sweep.json (written every few minutes by the swarm's own research
  and a side job) as new evidence: the GoWR game swarm re-ran back to back. Now excluded.
