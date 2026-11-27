# Crime Scene Cleaner (1040200): approaches, ranked

Written 2026-11-04 (deep dive). Normal lab attempts work down this list and append to it.

## Deep dive #3 (2026-11-04 14:00): sync layer first. Work down this list before #2's B-F.

Findings (checked this session):
- **NotProton runs this game with `WINEMSYNC=0`** (compatdata/1040200/notproton-run.log: `sync: WINEMSYNC=0 from default`,
  both 09:52 and 10:08 launches). Every Wine event/mutex/semaphore wait then goes through a wineserver round trip.
  Unity here uses `GfxDevice: threaded=1; jobified=1` (Player-prev.log), i.e. main thread + render thread + job workers
  that hand off every frame. The 09:32 profile (no thread pegged, ~210% CPU, ~15 ms/frame not explained by the 12 ms GPU,
  same on FEX and Rosetta) fits sync round-trip latency better than translator cost. msync was never A/B tested in any
  owned CPU-bound game (GAME-COMPAT.md "msync vs esync (2026-10-29, static only)"); Gamify notes report esync spending
  36-57% CPU in NtWaitForMultipleObjects on macOS. CodeWeavers: MSync helps some apps, breaks a few.
- The 13:30 review was partly wrong: shot-20261104-095157-13 does show gameplay (Shady Neighborhood courtyard, HUD x86_64,
  36.95 fps, GPU 11.99 ms, interval 27.06 ms, DXMT v0.80-279). The `d3d11: failed to create device and context
  (80004005)` in Player.log is from the automatic **10:08 retry** (started ~1 min after the 09:52 session was killed,
  exited after 46 s); the 09:52 run (Player-prev.log) created the device fine (Apple M1 Max, FL 11.1).
- A user app, Hydra Launcher (CrossOver Preview bottle "Everything", pids 80338/80407, running since 02:10), uses about
  1.4 cores the whole time, so every fps number today was measured with that load. Not touched (user's app).
- ingame-clicks: the 34 s Continue click fires before the slower Rosetta start reaches the menu; moved to 75 s + 130 s
  (backup ingame-clicks.bak-20261104).

Ranked:
M1. **MSync on**: DONE 2026-11-04 13:51, **+28-39% fps, KEEP**. Result (result-20261104-135032.json: stage gameplay,
   no failure classes, fps_avg 50.8 incl. menu, p99 34.1 ms, GPU 11.0 ms). Same courtyard view as shot-095157-13:
   shot-135032-04 47.36 fps / interval 21.11 ms / GPU 10.54 ms; shot-09 50.70 / 19.72 / 10.36; shot-15 51.44 / 19.44 / 9.97
   (was 36.95 / 27.06 / 11.99). notproton-run.log: `sync: WINEMSYNC=1 from environment`, `msync: up and running`. 0
   "node memory pool" lines in the wine log; App memory 6.76 -> 7.27 GB over ~10 min (watch on a longer run). Main thread
   ~68% CPU, process ~256%. The HUD graph still shows a regular red spike every ~3-5 frames (frame pacing, see M6).
   The 14:05 Metal trace window was menu only (59.3 fps vsync), not gameplay. Original M1 plan: launch option `WINEMSYNC=1` added in front of `CX_GRAPHICS_BACKEND=dxmt`
   (localconfig.vdf; game-lab set_launch_option, backup lab/localconfig.vdf.bak). Verify notproton-run.log says
   `sync: WINEMSYNC=1 from environment`. Measure in the courtyard: fps, frame interval, GPU ms (HUD) vs 36.95 / 27.06 / 11.99,
   plus `top -l 2 -stats pid,cpu,command | grep wineserver` (wineserver CPU should drop). Pass: interval falls toward
   max(CPU, GPU), about 16-20 ms. Watch for msync failure signs: hangs on load, "node memory pool exhausted" in the wine log,
   RAM growth over 15 min (knowledge: crossover27-arm64-opengl-misc.md wine-0007 leak). If it helps, add `WINEMSYNC=1` to
   the per-game compat db entry, and consider whether NotProton's default should change (needs more games; separate task).
M2. **Sampling profile with msync off vs on** (`sample <CrimeCleaner pid> 10 -mayDie` during gameplay): count stacks in
   NtWaitForSingleObject/NtWaitForMultipleObjects/server_select vs DXMT CpuFence/encode waits vs Unity code. This
   decides between the sync layer (M1) and DXMT frame latency (#2 C) as the cause of the 15 ms.
M3. **osync** (EscApp wine 0003 patch, in-process os_sync_wait_on_address; 9-23x faster than wineserver sync in
   tests/sync on this Mac, knowledge/escapp-wine-patches.md). Only if M1 helps but frame time is still above GPU time:
   port the patch onto the CX 27 runner copy (library change: tests/run-all.sh first).
M4. **10:08 retry d3d11 failure (80004005)**: a reliability bug. Reproduce by launching twice within ~60 s; check whether
   the old session's Metal device/wineserver was still alive. Fix in game-lab (wait for full prefix shutdown before the
   retry) if confirmed.
M6. **Remaining 9-10 ms of CPU per frame + periodic spikes** (NEXT). `sample` cannot see into Rosetta-translated code
   (every frame of every thread is `<unknown binary>`, /tmp sample 13:56), so profile on the FEX prefix instead (native
   arm64 Wine/DXMT frames visible) or count wineserver requests (`WINEDEBUG=+server` 5 s, which requests dominate).
   msync still registers waits with wineserver (marzent/wine-msync README); if wineserver CPU stays high, try M3 (osync).
   Also try `WINEMSYNC=1` on the FEX prefix: FEX was 36.1 vs Rosetta 36.95 without msync, so translator choice may matter
   once sync is cheaper.
M5. Then #2 B (D3DMetal on the Rosetta prefix) and #2 C (DXMT kSwapchainLatency=2 rebuild), measured with the best sync mode.

## Deep dive #2 (2026-11-04 09:21): new list, top first. Work down this one before the older list below.

Findings:
- **Regression behind the 08:48 and 09:04 no-launches:** Steam's CompatToolMapping for 1040200 had switched to
  `notproton-fex-rosetta-41073`, which wants an 8664 prefix. The prefix was built by the FEX tool (system32 ntdll =
  0xaa64). NotProton then stopped at "prefix arch check": `prefix ntdll is aa64 and this compatibility tool wants 8664`
  (compatdata/1040200/notproton-run.log), exit 1, and possibly showed a "rebuild the prefix" alert. The 08:48 config.vdf.bak has no 1040200 mapping
  at all, so something re-added it as Rosetta between 08:48 and 09:05 (compat_log 09:05:00 "Mapping AppID 1040200 to
  tool notproton-fex-rosetta-41073"). Who did it is unknown; neither lab session's log runs `install --rosetta`.
  FIXED in game-lab.py: `ensure_compat()` (run() points the mapping at the flavor that built the prefix, keyed on the
  prefix's ntdll arch, not state.json, because Warhammer 1022310 is deliberately on Rosetta), `prefix_machine()`,
  `prefix_arch_refused()`, and a new no-launch cause `prefix-arch-mismatch`. Test: tests/game-lab-compat-guard-test.sh.
- **Why fps is 36 when the GPU needs only 12 ms (corrected 09:50):** trace present intervals
  (table ca-client-present-request; `tools/mst-drawable-wait.py` covers drawable waits):
  - 08:25 trace (mst-20261104-082513): **59.9 fps**, interval p50 16.7 ms, plus 2079 nextDrawable waits with p50 14.5 ms.
    This window was a light, vsync-capped segment (menu or intro) on the 60 Hz virtual "Lab Screen", where waiting is
    normal. It does NOT show presentation limiting gameplay.
  - 09:32 gameplay trace (mst-20261104-093253, result-20261104-093253.json: 36.1 fps avg, p99 50 ms, GPU 12.3 ms):
    **34.7 fps**, interval p50 28.3 ms, p90 32.3, p99 48.7, and **zero drawable waits**. Intervals are not locked to
    33.3 ms, so this is not vsync quantization either. With GPU 12 ms per frame, about 16 ms of each frame is CPU or
    cross-thread sync. During gameplay `ps -M` shows the main thread at about 50%, the next thread at about 20%, several workers
    at about 11%, and the process at about 210%. No single thread is pegged, so threads are waiting on each other. Under FEX all x64 code,
    including DXMT's PE-side d3d11.dll and Unity's render thread, runs translated.
  - D3DMetal is NOT available on the FEX tool: NotProton's run script drops `CX_GRAPHICS_BACKEND=d3dmetal` on
    aarch64 Wine. D3DMetal (native arm64 D3D11 front end) needs the Rosetta tool and an 8664 prefix.

Ranked:
A. **Rosetta tool + fresh 8664 prefix, DXMT unchanged**: DONE 2026-11-04 09:52. Result: **no gain**. The HUD in gameplay
   (Shady Neighborhood courtyard, shot-20261104-095157-13) showed x86_64, 36.95 fps, GPU 11.99 ms and frame interval 27.06 ms,
   against FEX at 36.1 fps / 28.3 ms. The main menu ran at 59.6 fps. So the CPU translator is not the bottleneck. The run's
   result-20261104-095157.json is MISLABELED `no-launch` / wine_started=false (fps_avg 54.5 is mostly menu) because
   game-lab's wine_running() did not know the Rosetta server `bin/wineserver-x86`, so no Metal trace was taken either.
   That is fixed now (WINE_RE, scoped to notproton/runners so the user's CrossOver Preview is not counted; test
   tests/game-lab-wine-rosetta-test.sh). The replayed "Continue" click (ingame-clicks, 34 s) fires before the slower
   Rosetta start reaches the menu, so a gclick at (166,239) after the menu shows is needed.
   Current state: the Rosetta prefix is LIVE in compatdata/1040200, mapped to notproton-fex-rosetta-41073, and the FEX prefix is kept in
   `compatdata/1040200.fex-prefix-20261104`. To revert: quit Steam, `mv compatdata/1040200 compatdata/1040200.rosetta`,
   `mv compatdata/1040200.fex-prefix-20261104 compatdata/1040200`, set state.json tool back to FEX. ensure_compat() fixes the mapping.
B. **D3DMetal on the Rosetta prefix** (NEXT, one launch-option change): launch option `CX_GRAPHICS_BACKEND=d3dmetal` instead of dxmt (set_launch_option
   replaces the env value). AppleGamingWiki: GPTK v2 "runs smoothly, no bugs" (M1 Max, 1080p High). D3DMetal's D3D11
   front end is native arm64, so it has less translated CPU work per draw. Check the fluid/blood decals in the screenshots.
C. **DXMT frame-latency serialization (root-cause candidate; local DXMT rebuild)**. Frame 27 ms is about GPU 12 ms plus
   about 15 ms CPU, and it is the same on FEX and Rosetta, so CPU and GPU are not overlapping. DXMT (src/d3d11/d3d11_swapchain.cpp) hard-codes
   `kSwapchainLatency = 1`. For a FRAME_LATENCY_WAITABLE swapchain (Unity 2021 D3D11 flip model), Present(N) runs
   `SyncFrame()` on the game's render thread, and that waits on `frame_latency_fence_` until GPU frame N-1 has *completed*. DXMT adds an
   encode-thread stage between the render thread and the GPU, so latency 1 leaves the GPU idle while the next frame is recorded.
   The device queue also waits in PresentBoundary for N - max_latency_ (default 3, or the game's
   IDXGIDevice1::SetMaximumFrameLatency). Change: build DXMT v0.80-279-g8f06be3 locally with `kSwapchainLatency = 2`
   (and a `d3d11.swapchainLatency` config knob), plus a second build with `-DDXMT_DEBUG` so the HUD shows the
   Commit/Sync/Encode lines (HUDState prints nothing in release builds). Install into a COPY of the runner's lib/dxmt,
   keep a backup, and run tests/run-all.sh first. Measure: HUD "Sync" present-latency ms and fps in the same courtyard
   scene. Pass: frame interval about max(CPU, GPU) at 16-20 ms. Upstream check first: search 3Shain/dxmt issues/commits
   for "kSwapchainLatency" / "frame latency waitable".
C2. **Thread-wait profile** (confirms C without a rebuild): `sample <game pid> 10 -mayDie` during gameplay. Look at
   whether the busiest thread (about 50%) sits in WaitForSingleObject / `CpuFence::wait` (DXMT) versus a Unity job wait.
D. **Lab Screen at 120 Hz**: the user's PG32UCDP runs at 120 Hz and the lab's virtual display runs at 60 Hz. Once frames
   reach 16.7 ms, a 60 Hz cap hides further gains. Also try `DXMT_CONFIG=d3d11.preferredMaxFrameRate=120` (DXMT presents with
   `presentAfterMinimumDuration(SyncInterval/refresh)`, d3d11_swapchain.cpp Present1).
E. **Per-frame DXMT stats**: build elseform/dxmt anomaly-2026.10.10 (`DXMT_STATS_LOG=<dir>` CSV with interval, waits, encode
   and GPU) into a separate runner copy. Library change: run tests/run-all.sh first.
F. **Game bug in Player.log** (game side, not Wine): `NullReferenceException at SettingsButton.ChangeArrow <-
   SoundOptionsView.ResetOptions <- GameManager.PlayIntroAnim` once per scene load, plus 4 `Debug:LogError`. No
   visible effect yet. Do not fix it in Wine.

## Root cause of the Nov 4 "no-launch" (fixed, #1)
The game was not on disk. `steamapps/common/1040200` was an empty folder, but Steam's manifest said "Fully Installed".
- content_log 06:47:17 `finished update, 0 mounted depots` (Oct 29 install: `1 mounted depots ... 1040201`).
- compat_log 06:47:13: no `Registering tool notproton-*` lines (every earlier start had them).
- bootstrap_log 06:47:11: Steam was launched as `Steam.AppBundle/.../steam_osx -no-cef-sandbox`, not via
  `/Applications/Steam.app` (whose Info.plist LSEnvironment sets `DYLD_INSERT_LIBRARIES=notproton.dylib`).
  `lsof` on that Steam showed no notproton.dylib, so no compat tools. Windows games then resolve to 0 depots and
  `steam://rungameid` does nothing. Warhammer Underworlds (1022310) lost depot 1022311 the same way.
- Who started it: runner.py's new (Nov 4) fallback ran the bare client binary when `open -a Steam` failed with -600.
  The -600 came from an orphaned `gameoverlayui` (its Steam, pid 49831, had died) holding the /Applications/Steam.app
  identity in LaunchServices. That orphan also broke game-lab's `quit app "Steam"`.
- Not the cause: `winebth` ZwLoadDriver c00000e5 (benign, present in every working game's log).

## Ranked list

1. **Steam must run with NotProton injected; never launch an empty install** (DONE 2026-11-04)
   - Change: killed the orphan overlay, quit Steam via `steam://exit`, started `/Applications/Steam.app`. Manifest set
     to StateFlags 1026, so Steam redownloaded depot 1040201 (24 GB). game-lab.py: `steam_orphans_kill`,
     `steam_injected`, `steam_ensure` (run() restarts a non-injected Steam), bootstrapper-only `steam_start`, preflight
     verdict `not-installed` -> no launch + re-download; runner.py calls `game-lab.py steam-start`.
     Test: tests/game-lab-steam-inject-test.sh.
   - Measure: `game-lab.py steam-check` exit 0. content_log `1 mounted depots` for 1040200. preflight has a game_exe.
     `game-lab.py run 1040200` gives wine_started=true and fps_samples>0.

1b. **Get past the first-run "Pick your language" screen, then measure real gameplay** (NEXT)
   - The first measured run sat on that screen for the whole 300 s. Lab stage said "gameplay", but it was a menu.
   - Change: `game-lab.py click`/live-clicks: English (642,384), then "Start game" (960,651) at 1920x1080. Then the main menu,
     then load the tutorial or first job. The language choice is saved, so later runs skip this screen.
   - Measure: fps_avg/min/p99 in a level, plus a screenshot of a crime scene with blood decals.

1c. **Composited -> direct presentation**
   - The HUD shows "Composited" and "Game Mode Off" at 1920x1080. A composited window adds a compositor pass and latency
     on macOS, while direct-to-display fullscreen enables Game Mode.
   - Change: true fullscreen (Unity `-screen-fullscreen 1 -window-mode exclusive`, or the game's own fullscreen option),
     and check `DXMT`/winemac fullscreen handling. Do not touch the in-game graphics quality settings.
   - Measure: HUD shows "Direct" and Game Mode On. fps_avg and p99 vs the composited baseline.

2. **Baseline backend A/B: DXMT vs D3DMetal (GPTK 4.0b3)**
   - Hypothesis: Unity D3D11 game. The KB says `CX_GRAPHICS_BACKEND=dxmt` avoids the Unity D3D11 failure, but
     D3DMetal may be faster on Unity's deferred/HDRP-style passes. AppleGamingWiki rates GPTK v2 "Perfect" (M1 Max,
     1080p High, 2024-09-23).
   - Change: run once with the DXMT launch option and once with it removed (d3dmetal). Same scene and the same 300 s run.
   - Measure: fps_avg, fps_min, frame_ms_p99, gpu_ms_avg. Check the screenshots for visual bugs (missing decals, black
     blood/fluids: this game is about cleaning fluid decals, so check them closely).

3. **Read Unity's Player.log after the first real launch**
   - Path: `<prefix>/drive_c/users/*/AppData/LocalLow/<company>/Crime Scene Cleaner/Player.log`.
   - Hypothesis: the Oct 29 runs (wine started, no frames measured) were stuck at shader warmup or a missing D3D11
     feature. Player.log names the gfx device, feature level, and any `d3d11: failed` errors.
   - Measure: lines like `Direct3D: Version: ... Renderer:` / `Failed to create` / `Crash!!!`. Hand the log to `fanout.py map`.

4. **Unity command-line switches (launch options, reversible)**
   - `-force-d3d11-no-singlethreaded` (multithreaded render thread on DXMT), `-screen-fullscreen 0 -window-mode borderless`
     (macdrv fullscreen hitches), `-force-gfx-jobs native` (only if Player.log shows gfx jobs off).
   - Measure: fps_avg and frame_ms_p99 delta vs #2's best backend, one switch at a time.

5. **FEX vs Rosetta runner** (notproton-fex-41073 vs notproton-fex-rosetta-41073)
   - Hypothesis: the game is IL2CPP (GameAssembly.dll, native x64 code). If Unity's main thread is CPU-bound, Rosetta's
     AOT translation may beat FEX's JIT. Warhammer uses the Rosetta runner already.
   - Measure: fps_avg/min in the same scene. Also note CPU% of the main thread (`ps -M`).

6. **Shader-compile stutter**
   - Hypothesis: first-run p99 spikes come from DXMT/D3DMetal shader compiles. A second run with a warm cache shows it.
   - Measure: frame_ms_p99 run 1 vs run 2 (the lab already resets caches only on version change).

7. **If a rendering bug shows up**: capture one frame (`MTL_CAPTURE_ENABLED=1`, DXMT `DXMT_CAPTURE_FRAME`) and diff it
   against the expected decal/fluid passes. Then fix in DXMT (local rebuild, `~/src`) with a regression test.

## Results log
- 2026-11-04 07:35: Steam restarted via the bootstrapper. compat_log shows `Registering tool notproton-fex-41073`, and
  lsof shows notproton.dylib loaded. 07:40:11 `1040200 update started : download 0/24094421920`. 1022310 depot
  1022311 is back.
- 2026-11-04 07:48 `game-lab.py run 1040200` (result-20261104-074806.json): wine_started, no failures. fps_avg 49.8,
  fps_min 0.2 (load hitch), frame_ms_p99 36.98, gpu_ms_avg 17.72. Screenshot 03: language-select screen renders
  correctly; HUD shows DXMT D3D11 FL_11_1 v0.80-279-g8f06be3, about 42 fps, 15 ms GPU, "Composited", Game Mode Off.

## 2026-11-04 13:30 review (no launch this turn)
- Latest Player.log (mtime 10:09, from the 09:52 launch): `d3d11: failed to create device and context (80004005)`, then `Failed to initialize graphics`. The game never reached gameplay in that run.
- Wine log 095157 has no d3d11/dxgi/dxmt lines at all, so it is unknown whether DXMT was loaded.
- The 095157 note claiming "gameplay 36.95 fps" is not backed: shot-100807-03.png shows the Hydra Launcher, not the game. Treat 54.5 fps as menu-only, and the 36.95 figure as unverified.
- Next hypothesis to test: verify the D3D11 path (DXMT DLLs present in the prefix and loaded, or a D3DMetal run) before tuning FPS.
