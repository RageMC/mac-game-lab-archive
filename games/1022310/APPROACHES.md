## 2026-11-04 04:30 deep dive: RANKED APPROACHES (read first; normal attempts work down this list)
Root-cause findings (from metal-HUD timestamps, shot mtimes and the game's own Player.log, run 20261104-001854):
- fps_min 0.4 is the FIRST presented frame (2367 ms at 00:22:36), a startup artifact, not gameplay. All "0.4 fps stall" notes = this.
- The only real hitch: 00:24:16-00:24:33 (17 s of 300-2068 ms frames, GPU 0-5 ms = CPU-bound). It matches Player.log
  "WUO Bootup test 1 00:24:16" -> "Bootup test 2 00:24:24" = the game's OFFLINE->main-menu load (Mono/C# + asset load on the
  main thread). One 178 ms frame later (00:28:53). Menus are otherwise locked at 60 Hz (16.7 ms), so GPU/backend is not the limit.
- The runner was FEX (ARM64 Wine, x86-64 code JIT-translated by FEX). D3DMetal is x86-only: the FEX run script drops
  CX_GRAPHICS_BACKEND=d3dmetal on aarch64-unix, so the 031600 "d3dmetal" attempt could never work on this runner.
- Player.log: "Shader Unsupported: Hidden/PostProcessing/Uber|FinalPass - Pass '' has no vertex shader" (also seen on native
  Windows Unity 2019.2 builds, sometimes with post-FX missing); "Steamworks is not initialized" in DungeonManager.Awake;
  missing offline_*.json (first-run, game-side). Shots 08-10 of 001854 still show the main menu: the timed clicks drifted
  (Steam restart + boot time vary), so the bot match was never reached in that run.

1. Rosetta 2 instead of FEX (STARTED 2026-11-04 04:3x). Hypothesis: the CPU-bound load hitch and any in-match CPU cost
   come from FEX JIT translating Mono-JIT code; Rosetta (AOT + hardware TSO) is faster. Change: config.vdf CompatToolMapping
   1022310 -> notproton-fex-rosetta-41073 (same CrossOver 41073 build); FEX prefix moved aside (aa64 prefix can't be used by
   x86_64 Wine) to steamapps/compatdata-lab-backups/1022310-pfx-fex-20261104 (restore = swap pfx back + mapping back;
   config.vdf.before in lab/1022310/backup-20261104-rosetta/). Launch option stays CX_GRAPHICS_BACKEND=dxmt.
   Measure: length of the Bootup-test-1->menu hitch (HUD lines with frames >100 ms), frames >100 ms count, fps_avg/p99
   excluding frame 1, process CPU%. Fresh prefix = fresh offline profile (copy LocalLow saves from the backup pfx after run 1).
2. Rosetta + CX_GRAPHICS_BACKEND=d3dmetal (only valid on Rosetta). Compare the same metrics + check post-FX (bloom/
   colour grading) in shots vs Steam store screenshots. Do after 1, one variable at a time.
3. State-driven ingame clicks instead of fixed after_s. Hypothesis: clicks miss because boot time varies (Steam restart,
   prefix rebuild). Change (runner, tests first): make after_s count from the first metal-HUD frame / first tracked game
   window, or wait for a Player.log marker ("WUO Bootup test 2" = menu ready). Measure: all 7 clicks land, shot shows a match.
4. Fix the lab metric: drop frame 1 (and frames before first tracked window) from fps_min; report hitch count (>100 ms)
   and longest hitch with its wall time. Otherwise fps_min will read 0.4 forever and look like a bug.
5. Post-processing check: compare a shot of the 3D menu/match with the Steam store screenshots (bloom, colour grading).
   If post-FX are missing only under Wine: test Unity -force-d3d11-no-singlethreaded, then DXMT shader logging for the
   Uber pass (DXMT_LOG_LEVEL / dump), then d3dmetal (2) to see if the shader is accepted.
6. Steamworks init: check Wine log for steam_api64 SteamAPI_Init / lsteamclient; try ONLINE mode once (needs nothing from the
   user, the Steam login is already there) to see if PlayFab/Steam auth works. If stats fail only under Wine: lsteamclient issue.
7. Unity boot.config/launch tweaks for the load hitch (gfx-enable-gfx-jobs=1, -force-gfx-jobs native, job-worker-count) only
   if 1-2 leave the hitch > Windows-like load time.
8. FEX tuning if Rosetta loses: FEX_TSOENABLED/FEX_MULTIBLOCK/FEX_SMCCHECKS per-app config; DXMT_SHADER_CACHE_PATH test.

## 2026-11-03 15:15 supervisor finding (read first)
- All earlier 1022310 screenshots were the empty Lab Screen: the coexist guard did not recognise the Wine game process
  (executableURL /var/folders/.../winetemp-*/wuo.exe), so the window stayed full-screen on the user's main display.
  Fixed in tools/coexist/labguard.js; result files now carry game_windows_seen. Run 20261103-151126: window moved, shot shows the game.
- The "52 fps gameplay" was the in-game "Online or Offline" dialog (DXMT D3D11 FL_11_1, ~50 fps, GPU 1.5 ms), not a match.
  The game asks this at every start (offline mode added by a 2023 update: bots + challenges only).
- Next: with the user away, click OFFLINE (window-relative 789,708 of the 1920x1080 window; Lab Screen origin -1920,-1080 =>
  global -1131,-372) via `game-lab.py click`, then measure the main menu and a bot match. Not a EULA/sign-in: never NEEDS-USER.


## 2026-11-03 16:36 run 20261103-163646 (dxmt, no env change)
- Baseline 300 s: wine_started=true, no early exit, fps_avg 55.5, fps_min 3.5, frame_ms_p99 40.8, gpu 1.33 ms.
- Screenshot 05 shows the "Online or Offline" dialog (not a match). Offline button is at about (820,738) in the 2000x1125 view.
- Click refused: user was at the Mac (idle 0 s), so OFFLINE is not clicked. Next: rerun when the user is away, click OFFLINE, then measure the menu.
- Min FPS dips are not yet tied to a time; check frame timeline before treating them as a bug.

## 2026-11-03 ingame-clicks (generic)
- `game-lab.py run` now reads lab/<appid>/ingame-clicks ("after_s relX relY", window-relative to the Lab Screen origin) and clicks each line once, only with nobody at the Mac and a tracked game window. Recorded as `ingame_clicks` in the result.
- 1022310 has `90 789 708` (OFFLINE). Not yet run live: it needs the user away. Check the result's `ingame_clicks` and the screenshots after 90 s.

## 2026-11-03 18:09-18:42 supervisor runs (ingame clicks made to work)
- Root cause of "click never happens": game-lab user_present() read ioreg HIDIdleTime, which Steam's virtual controller /
  VirtualHIDControl reset every ~0.2 s (idle 0 all day). Now CGEventSource real-input idle (own clicks excluded).
- First real click (18:09) reached wuo.exe but labguard restored focus in 0.4 s and the pointer warped back in 80 ms: no press.
  Fix: daemon "game" click mode (activate window app, slow press) + lab/coexist/focus-hold (labguard lets the game keep focus <= 5 s).
- 18:23: OFFLINE pressed -> 2nd dialog "WARNING: user progress in offline mode will NOT be synchronised", OFFLINE at same spot.
  ingame-clicks line 2: `105 789 708`.
- 18:36 run 20261103-183653 (360 s): both clicks at 94/110 s, game loads to the 3D main menu (shot -06): ~60 fps, GPU 7.9 ms,
  Metal 1.8 GB, fps_avg 56.6 (includes dialogs + loading). Main menu has BEGIN at about (960,943) in the 1920x1080 window.
- Next: add BEGIN and the tutorial/skirmish-vs-AI path clicks (read each new shot first), then measure a bot match.

## 2026-11-03 19:48-20:02 runs 194810, 195533, 200246 (dxmt, no env change, ingame-clicks extended)
- 194810: BEGIN click (135 s) opens the "Tutorials" popup (The Basics / Cards and Glory / Guided Match / Skip All). Shot 06.
- 195533: "Skip All" (150 s) closes the popup; back on the main menu (shot 06). Each click reports clicked=true.
- 200246: BEGIN retry (60 s) did not advance: still on the main menu (shot 06). Likely the first click lands on a
  popup or the menu needs a later press; check with a shot at 60 s before adding more clicks.
- All three: wine_started, no early exit, stage gameplay, failure_classes empty, fps_avg 55-57, frame_ms_p99 38-45,
  gpu 5-7 ms. fps_min 0.3-0.4 in every run (same as before: probably load/menu hitches, not yet timed).
- Not yet: bot match (Guided Match or Skirmish vs AI). Needs a shot after each click to confirm the next screen.

## 2026-11-03 20:17 run 201706 (dxmt, no env change, 540 s, ingame-clicks: 60 s BEGIN dropped, Guided Match at 150 s)
- All 4 clicks fired (94, 233, 249, 268 s). Guided Match (1020,760) was clicked but the game ends on the main menu (shot 09), not a match.
- Measured: stage gameplay (runner label, really the main menu), fps_avg 56.9, fps_min 0.4, frame_ms_p99 38.8, Metal 1.8 GB, GPU 8.3 ms.
- Not a bot match yet. Next: shot after the 268 s click to see whether the Guided Match popup/menu appeared, then a follow-up click.

## 2026-11-03 20:46 run 204603 (dxmt, no env change, 420 s; Guided Match click at 175 s spacing)
- Click 4 fired at 298 s (deferred by user presence); game reached the real lobby (shot 07): Customise Fighters, Challenges, BOT MATCH (1748,855), Tutorials. fps 55-60, GPU 8.3 ms, Metal 1.81 GB.
- Added `330 1748 855` (BOT MATCH) to ingame-clicks. Next: run 600 s, read shots after the click, then confirm/start a match and measure.

## 2026-11-03 21:04 run 210458 (dxmt, no env change, 600 s)
- All 5 clicks fired (BOT MATCH at 363 s). Shot 09/10: "Choose a warband for the bot" picker, 60 fps, GPU 8 ms, fps_avg 57.4, p99 35 ms, no failures.
- Added `400 960 861` (RANDOM). Next: run 720 s, read shots after 400 s: match start/deck/board, measure real gameplay.

## 2026-11-03 22:02 run 220251 (dxmt, no env change, 840 s)
- Clicks fired late (user present deferred 11x): 187/206/223/239/333/488 s; ends on main menu (shot 14), no bot match reached. fps_avg 57.4, p99 35 ms, GPU 6.9 ms, no failures. Menu renders correctly at ~59 fps.
- Click timing slips whenever the user is at the Mac; fixed after_s values are unreliable. Next: run when user is away, or use gclick with shots in one run.
- Note: don't launch `run` twice (two overlapping runs killed each other's can-run); background only once, poll run.out.

- 2026-11-03 22:26 run: menus walked to bot-match handicap dialog; 58.0 fps avg, p99 33.6 ms, min 0.4; 60 fps/16.7 ms in lobby. Added No Handicap click @480s to ingame-clicks; next: verify in-match frames.

- 2026-11-03 23:25-23:46 attempt (dxmt, no env change): do NOT start `run` with nohup/& from the agent shell (it dies with the call, leaving an orphan game; next run says "Wine already running"). Use the Bash tool's run_in_background, and don't call `stop` mid-run. Run 233034 (900 s): game_windows_seen 0, no clicks, shots show user's desktop, fps_avg 57.0, p99 32 ms (menu/dialog only). Restored the timed ingame-clicks file (no-click experiment gave nothing). Match gameplay still unmeasured.

## 2026-11-04 00:18 run 20261104-001854 (dxmt, no env change, 600 s, full ingame-clicks path)
- Result: stage gameplay, no early exit, all 7 ingame_clicks clicked (127-490 s). avg 57.6 fps, min 0.4, p99 30.6 ms, gpu avg 7.0 ms. shader_cache_reset ok, nothing removed.
- Baseline. Min 0.4 fps stall still unexplained; likely a first-load hitch. Not yet measured as gameplay (no real match play).
- Next attempt: DXMT_SHADER_CACHE_PATH launch option (needs Steam quit for localconfig edit; the runner resets the cache each run, so compare stall time only).

## 2026-11-04 03:16 run 031600 (dxmt, no env change, ingame-clicks moved aside, manual gclick walk)
- User was at the Mac (Hydra Launcher on screen); shots showed the user's desktop, game window not tracked; run was killed by the agent's background timeout (~600 s) before finishing. No usable measurement. Don't wait on `run` inside a foreground/background Bash with timeout < run length; use run_in_background with timeout >= seconds+120 and read the result file instead of polling.
- ingame-clicks restored.

## 2026-11-04 18:39 attempt: reverted to FEX (prefix swapped back, mapping auto-fixed to notproton-fex-41073)
Two runs (184519 + retry 190100): no-launch, wine_started=False, 0 game windows, desktop-only shots; NotProton log shows
"launching ... wine ... wuo.exe" then killed at ~300s "healthy". Rosetta prefix kept at compatdata-lab-backups/1022310-pfx-rosetta-20261104b.
Next: check why FEX launch no longer shows a window (stale Steam state / prefix drift since 11-03 working run?), look at notproton-wine log of the run.

## 2026-11-04 19:30-19:45 ROOT CAUSE of the 18:45/19:01/19:21 no-launch runs
- steamapps/common/1022310 was EMPTY (0 B; game files gone, appmanifest StateFlags 1026) -> wine "launched" wuo.exe that did not exist. Also Steam (steam_osx -silent) was wedged (no webhelper, no logs after 18:40); killed and restarted it.
- Run 194109 = not-installed; runner triggered a Steam re-download (redownload:true). Next attempt: confirm install finished (StateFlags 4, wuo.exe present), then `run 1022310 600` on FEX + dxmt (mapping notproton-fex-41073). Before any run check `ls steamapps/common/1022310/wuo.exe`.

## 2026-11-04 20:25 run 202530 (FEX + dxmt, game reinstalled, 600 s)
- Game reinstalled OK (wuo.exe present); launched, 1 game window, no failures. fps_avg 58.4, min 0.4 (load hitch), p99 32.6 ms, GPU 1.5 ms. 6 clicks, last at 489 s; 6 deferred (user present). Menus/bot-match setup only; real match gameplay still unmeasured.

## 2026-11-04 ~20:45 run (FEX + dxmt, 600 s) - NO RESULT
- Started `run 1022310 600` with run_in_background and timeout 600000 (= run length): harness killed it before the result was written. Use timeout >= 900000 (max 7200000) when run_in_background, never equal to run length. No new measurement; last good: 202530 (58.4 fps, menus only; 6 clicks deferred because user present).
