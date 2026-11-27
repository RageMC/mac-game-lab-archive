# Unattended sweeps, patch attempts, model check, CPU worker (built 2026-11-07, lab paused)

## Built (all dry-tested; no game launched)
- tools/sweep.py <appid> <matrix.json>: variants back to back, no Claude in the loop. Per variant: quit Steam, set the Steam
  LaunchOptions (env vars reach the game this way: MULLION_DIAG worked through it on 2026-11-07; NotProton only forwards
  CX_GRAPHICS*/D3DM_/DXMT_/DXVK_/FEX_/MTL_/ROSETTA_/Steam* from the shell env), run `game-lab.py run` with LAB_NO_MST=1
  (no xctrace attach, so no "Developer Tools Access" prompt), walk lab/<id>/sweep-flow.json with every click gated on OCR
  (forbidden text: Player, Lv 26, overwrite, delete save, erase), measure Metal-HUD fps/GPU ms for window_s from the moment
  the scene is reached, stop, restore the user's launch option. Report: lab/<id>/SWEEP-<stamp>.md ranked by fps, failures listed.
- Start: `touch lab/<id>/sweeps/<matrix>.json.queue`; the local worker runs it when lab/AWAY exists, no PAUSE file, no wine,
  no running lab task. Health check "no sweep ran in 24 h while a game is in tuning" (runner.py) skips while any PAUSE exists.
- tools/patch-try.py: free models draft diffs, code gates (git apply --check, build, test on a scratch copy), survivors saved
  to lab/<id>/patches with a ready sweep variant. tools/model-bench.py: local-model grading. tools/macload.py + llm route "cpu".
- Tests: tests/sweep-test.sh, tests/speedup-tools-test.sh (in tests.list).

## Known gaps (need a real run; listed in REPORT.md)
- sweep-flow.json is UNVERIFIED (coordinates from APPROACHES.md notes); the "scene" is the post-New-Game prologue, not ComputerBase's open-world run.
- Slot 2 is no longer empty after variant 1 (flow then stalls safely at "pick"); resetting slot 2 needs the save-file location and a Steam Cloud check.
- MULLION_DIAG=profile in gameplay (the 11-07 profile was on the menu) still has to be run once.

## Links rejected (user list, 2026-11-07)
- free-claude-code (github.com/Alishahryar1/free-claude-code): needs provider keys/sign-ups. DeepAI Code: web chat, scripting it is not an allowed API use.
  kimi-k3-in-c: 2.78T params on an 8 GB CPU is far too slow. Obsidian/second-brain, MetaGPT, prompts.chat: knowledge/, memory, runner/supervisor/swarm roles already cover it.
