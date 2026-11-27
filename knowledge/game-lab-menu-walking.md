# Game lab: walking game menus (2026-11-03)

- One-click-per-run is too slow: Underworlds took 6 lab runs (~5 h incl. queue gaps) to go OFFLINE -> BEGIN -> Guided Match
  -> BOT MATCH -> warband picker, because each run replayed the fixed `ingame-clicks` file and only then read the shots.
- `game-lab.py gclick <appid> relX relY [--shot FILE]` (added 2026-11-03) queues a click into the running game window; `run`'s
  15 s poll loop makes it (same limits as ingame-clicks: nobody at the Mac, tracked window, labguard focus-hold) and appends
  `<at_s> relX relY` to ingame-clicks, so later runs replay it. Stale requests are cleared at `run` start.
  Pattern: `nohup game-lab.py run <id> 900 > run.out 2>&1 &`, then shot -> read -> gclick --shot -> repeat.
- Screenshot captions: tools/local-worker.py captions the active game's shots with local `qwen3-vl:8b` into
  lab/<appid>/SHOTS.md (~10 s each, only with no game running). qwen3-vl ignores Ollama `think:false`: it always thinks first,
  so num_predict must be ~1500 or the answer is empty. Captions read button text well; coordinates still need the png.
- Health checks (runner.py): lab_menu_walk_problems, shot_caption_problems.
