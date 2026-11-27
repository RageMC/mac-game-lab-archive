# Dragon's Dogma 2 (2054970): approaches (deep dive 2026-11-06 12:45-, Opus)
**2026-11-13: DRAGON'S DOGMA 2 FULLY TESTED AND FINISHED (user). Best: ~27 fps title / 30.8 gameplay (from 12) on the Mullion route. FSR 3 frame-gen gameplay test dropped. Uninstalled by the lab; save kept in Steam userdata (cloud) + backup notproton/backups/dd2-save-*.**

## CLOSE-OUT 2026-11-11: lab research on DD2 is closed (NOT at "perfect")
Lessons: knowledge/dd2-lessons.md (GENERIC / DD2-ONLY tags). Default launch setup: Mullion D3D12 route (CX_GRAPHICS_BACKEND=dxmt, tool notproton-mullion-rosetta-41073), local AI off, New Game on an empty slot only.

| Run | Scene | fps avg | Notes |
|--|--|--|--|
| 2026-11-06 | title vista / menu | 15 to 22.7 | first runs, shader compile 5+ min |
| 2026-11-06 | main menu | 12.6-15.6 | GPU 48-63 ms, GPU-bound |
| 2026-11-09 to 11-11 | menu/title sweeps | 20-25 (base) | inside a ~2 fps noise floor |
| 2026-11-10 | in-game creator (prisoner lineup, 1080p) | 27.2 | GPU 36.8 ms, the first real 3D measurement |
| 2026-11-11 | benchmark flow end (diag, frame 4896) | 24.1 base | GPU 34.3 ms; sweep base |

Benchmark target: 47-49 fps (ComputerBase 1080p max, FSR Q, RT off). Current gameplay is about 27 fps, so about 57% of target. Menu runs at 57-59 fps are menu-only and unexplained.

Closed with these open items (user decides):
- FSR 3 frame generation: never measured (13:36 and 14:00 runs got no Options screen).
- KosmicKrisp route: hard blocker (no int64 atomics), no run.
- Per-shader native Metal: analysis says not worth it (top identifiable pass 6.1% of GPU time).
- Unconfirmed sweep "wins" (METAL3_EVENT_WAIT=0, METAL4=0, WINEMSYNC=1 at 32.8 vs 20.3 menu fps): confirm sweeps queued 2026-11-11 01:12, outcome not recorded.

Research is stopped: DD2 removed as focus game (lab/FOCUS), no DD2 sweeps queued, its research topics and findings archived.
Older lists: APPROACHES-20261106-0520.md (D3DMetal + d3d12 proxy lane, 04:00 dive), APPROACHES-20261106-0400.md,
APPROACHES-20261105-1410.md.

## Root cause (proven 2026-11-06)
- DD2 needs real 64-bit atomics on descriptor-heap resources (OPTIONS11 AtomicInt64OnDescriptorHeapResourceSupported;
  same check fails on Windows for RX 5700 / RTX 2060 / old Win10 runtimes). M1 (Apple7) Metal has no 64-bit atomics at
  all ("Unsupported i64 atomic operation for given target", AGXMetalG13X). D3DMetal 4.0b3 honestly reports FALSE.
- Spoofing the cap (d3d12 proxy over D3DMetal) only moves the failure: the game builds the 64-bit-atomic pipelines and
  aborts ~60-90 s in (UD2 in its protected section). The layer must EMULATE the atomics, not lie about them.
- Mullion (github.com/dttdrv/mullion, open D3D12->Metal DXMT fork) does exactly that on Apple7: lock-based 64-bit
  atomics incl. min/max (PR #11 "dxil: 64-bit atomic min and max go through the locks on GPUs without them",
  merged 2026-10-19; d3d12_visibility_dxil test passes on M1 Pro). Probe on this M1 Max through our runner root:
  FL 12_2 device, OPTIONS11 AtomicInt64OnDescriptorHeapResourceSupported=TRUE, OPTIONS9 AtomicInt64OnTyped=TRUE.

## Lane now in use: Mullion v0.5-alpha.2 (a83f669, 2026-11-03)
- Runner root: notproton/runners/crossover-27.0.0.41073-mullion/CrossOver = symlinks to crossover-27.0.0.41073-fex
  except lib/dxmt (Mullion x86_64/aarch64 files; i386 linked to stock DXMT). Same idea as Mullion's own
  `install.sh --crossover`. Info file: runners/crossover-27.0.0.41073-mullion/MULLION-RUNNER.txt.
- Steam tool: notproton-mullion-rosetta-41073 (line added to notproton/tools, backup backups/notproton-tools.pre-mullion-20261106;
  NotProton writes the tool dir at Steam start). NotProton only wraps launches for tools named notproton* that it
  lists: an unlisted tool "mullion-rosetta-41073" failed with AppError_46 "OS Error 260" (source: NotProton
  dylib/feats/compat.c np_compat_runs_tool + remove_unlisted_tools).
- bridge/wine/27.0.0.41073-mullion -> 27.0.0.41073-fex (same patched ntdll; silences "no patched ntdll" warning).
- Pin: lab/2054970/TOOL (game-lab.py pinned_tool(): ensure_compat targets it, compat_apply leaves tool and launch
  options alone; test tests/game-lab-tool-pin-test.sh).
- Launch options: `CX_GRAPHICS_BACKEND=dxmt %command%`. d3d12 proxy removed from the game dir
  (lab/2054970/d3d12-proxy-gamedir-20261106-1300.dll.bak). FSR4 hook is NOT put into Mullion's winemetal.so
  (~/mvk-perf-install.sh skips *-mullion runners).
- Mullion shader cache: $TMPDIR/../C/mullion/DD2.exe/shaders_400.db (122 MB after run 2; the lab's
  shader_cache_reset never touches it).

## Results
| Run | Lane | Result |
|---|---|---|
| 20261106-130328 | Mullion, tool not listed by NotProton | no-launch: Steam AppError_46 "OS Error 260" (fixed: notproton-* name + tools line) |
| 20261106-132322 (480 s) | Mullion v0.5a2 | NO GPU dialog, NO crash for the full 480 s, renders the title vista; stays on the game's "Compiling shaders..." screen; 15 fps avg (HUD frame interval 66 ms, GPU 9.1 ms = CPU/compile bound). Log: 183x `PopulateWMTTextureInfo: E_INVALIDARG`, ~190x `GetResourceAllocationInfo: texture of dimension 3 (2D), BC1/BC4/BC7 512x512 ... is refused` |
| 20261106-133337 (900 s) | same, warm cache | reaches title "START GAME" (~5 min of shader compile first); 22.7 fps avg; ended at 372 s by the USER's session (cursor hidden), not a crash |
| 20261106-134357 (900 s) | same | title -> START GAME clicked -> main menu (Load from Last Saved Data / Change Save Slot / New Game / Options); menu 12.6-15.6 fps at 1080p, GPU 48-63 ms (GPU-bound); ended at 728 s by the user's session again (macOS log: launcher SIGTERM "sent by pkill"), not a crash |

## Ranked approaches (next)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| 1 (DONE: PASSED) | Warm Mullion cache gets past first-run compile | 900 s runs | title + main menu reached, stable for 12 min |
| 1b (NEXT) | Gameplay works and is measurable without touching the user's save | Main menu: "Change Save Slot" -> pick an EMPTY slot (never slot 1 = user's data001Slot.bin, 2026-10-18) -> New Game -> character creator -> prologue; game-lab now backs up userdata/*/2054970/remote to lab/2054970/save-backups/ each run and never auto-clicks New Game/Continue while user saves exist (manual `game-lab.py click`/gkey needed). Backup also in save-backup-20261106-1400/ | in-game fps, crashes, visual bugs (screenshots) |
| 2 (RULED OUT 2026-11-06 19:50) | Refused BC1/BC4/BC7 textures break streaming | Read Mullion d3d12_texture.cpp PopulateWMTTextureInfo + vkd3d-proton resource.c d3d12_resource_validate_texture_alignment: the game asks 4 KB (small) alignment for textures whose top-mip slice is >64 KB (512x512 BC7 = 256 KB). D3D12 forbids that; vkd3d-proton refuses it the same way, and the Microsoft small-resources sample re-asks at 64 KB after the failure. All refusals are 4 KB probes (layout 0, flags 0); harmless log noise. | - |
| 3 | Compile time: DD2 compiles ~33k PSOs; Mullion converts DXIL->AIR then Metal compiles | MULLION_DIAG=profile + MULLION_DIAG_PATH; check that compile runs on all cores; Metal 3 vs 4 A/B (`MULLION_D3D12_METAL4=0`) | time to menu |
| 4 | Gameplay perf/stability with lock-emulated 64-bit atomics (visibility buffer): lock cost is high under contention (PR #11: 16k threads/word = 67 ms) | measure in-game fps; if VB resolve dominates, test in-game settings the game permits (lab may not change Enshrouded's; DD2 settings are ours) and Mullion's MetalFX upscale (`d3d11.metalSpatialUpscale`), DLSS->MetalFX (`MULLION_ENABLE_NVEXT=1`) | fps >= 30 |
| 5 (DONE 2026-11-06: main runs with archive-off patch) | Track Mullion main (daily merges): newer builds may be faster/fix the refusals | rebuild runner lib/dxmt from a newer release; keep v0.5a2 copy | A/B fps, warnings |
| 6 | D3DMetal + proxy lane (old list) kept only as fallback | see APPROACHES-20261106-0520.md | - |
- 2026-11-06 13:40 user session: killed the running DD2 test (Mullion/Rosetta lane) because Wine hid the user's mouse cursor while they were at the Mac. This exit was manual, NOT a game crash; rerun it.
- 2026-11-06 13:56 user session: stopped the DD2 rerun again (cursor hidden while user at the Mac). Manual stop, NOT a crash. Until the cursor fix lands, lab/coexist/OFF is set: games launch only after 20 min of no real input.
- 13:57 user: games must keep launching while the user uses the Mac; coexist/OFF removed, AWAY set. Cursor fix is the solution.

## Deep dive 2026-11-06 summary (12:45-14:20)
- Wrong turn corrected: the two status-143 exits were the user's session (pkill, cursor hidden while they used the Mac).
- Kernel log once: IOGPUCommandDescriptor::prepare remainingBytes -425984 at 7.1 GB required (wired-memory edge); watch
  for GPU errors in gameplay (approach 4).
- Cursor hidden while the user is at the Mac is a separate coexist issue the user's session is fixing; DD2 runs are
  short on the user's time until that lands.

## Deep dive 2026-11-06 evening (19:49-)
- Previous dive ended at 14:00 on the usage limit (runner exit 143), not a game problem; nothing ran 14:00-19:49.
- Approach 2 ruled out (see table). Sources: github.com/dttdrv/mullion src/d3d12/d3d12_texture.cpp, github.com/HansKristian-Work/vkd3d-proton libs/vkd3d/resource.c.
- Built Mullion main 78509d7 (2026-11-05; 47 commits past v0.5a2: pipeline archive #154, descriptor-heap memory #169, command-allocator memory #168, ICB sizing #170, overlapping ExecuteCommandLists #163, stitched passes #164) locally: ~/src/mullion-main, build64 (llvm-mingw from ~/src/scratch-arm64ec, LLVM ~/scratch-d9mt/src/toolchains/llvm-x86_64, wine_install_path ~/dxmt230/dxmt-src/toolchains/wine). x86_64 files installed into the Mullion runner; v0.5a2 backup ~/claude-queue/backups/mullion-v0.5a2-x86_64-20261106 (restore = copy both dirs back). AIRCONV_VERSION 101 means the shader cache rebuilds once.
- Run 20261106-195711 (1500 s, Mullion main 78509d7 stock): no crash, no GPU dialog, but stuck on "Compiling shaders..." the whole run (progress bar frozen from ~5 min; shaders_400.db stopped growing at 20:00; DD2 ~50% of one core; HUD GPU time fell to 0 ms). `sample` of DD2.exe: 6 threads in _MTLDevice_newRenderPipelineState -> AGX createRenderPipeline -> MTLCompiler -> MultiLevelBinaryCache::getElement -> -[_MTLBinaryArchive getBinaryDataForKey:] -> dispatch_sync waiting for the archive queue forever (44/44 samples); no thread owns that queue and no mullion-archive-thread is alive. Cause = Mullion PR #154 (per-program MTLBinaryArchive, pipelines_400.metallib). Result json said stage "gameplay": wrong, it never left the compile screen (lab stage detector misreads this screen).
- Local patch (lab/2054970/mullion-local-archive-off.patch): archive off unless MULLION_PIPELINE_ARCHIVE=1. Rebuilt, installed 20:23; run 20261106-202329 started (1500 s).
- Flight dump at start (~/Library/Logs/Mullion/DD2.exe.flight): one caught c0000005 write to 0x100 at 0x1f892db on thread 300 during startup; the game continues (caught), not the hang.
- Run 20261106-202329 (1500 s, Mullion main + archive-off patch): NO hang. Shader cache rebuilt (187 -> 281 MB, 20:24-20:32),
  title -> START GAME replayed -> main menu at ~9 min -> "Change Save Slot" -> save-slot screen. Full 1500 s, no crash,
  failure_classes []. fps_avg 25.8, gpu_ms_avg 18.7, p99 83 ms. Title/menu 1080p: 15-21 fps, GPU 32-50 ms (GPU-bound);
  save-slot screen 33-37 fps, GPU 15 ms. HUD says "Composited" (not direct), Game Mode flips On/Off with focus.
  wineserver-x86 used ~63% CPU during compile (NotProton default WINEMSYNC=0).
  result json stage "gameplay" is WRONG for both runs (menus only): lab stage detector bug, queued as a task.
- Input: gclick works (DD2 menus need hover-click then a second click to activate); gkey (enter, f) did NOT reach
  the game. Empty slot -> "No saved data found. This will overwrite the current slot and start a new game. Proceed?"
  Clicked nothing (user present from 20:41, clicks deferred); left at the dialog. Replay file ingame-clicks keeps only
  START GAME (backup ingame-clicks.bak-20261106-2040).
- The user HAS a live save: slot 1 "Player" Lv 26 + pawn "Alex" Lv 25, Hard, Vermund, 7:57:18 played, 2026-11-06 15:53:55.
  Never load or overwrite it. Backups: save-backups/20261106-195711, save-backups/20261106-202329.
- Save-slot facts (Capcom update 9.2.2026: 1 -> 3 slots per Arisen; game8: "When you start a new game, the save data
  is assigned to an available save slot"; overwrite only offered when all slots are full):
  https://www.dragonsdogma.com/2/en-us/topics/update/ , https://game8.co/games/Dragons-Dogma-2/archives/448553

## Ranked approaches (2026-11-06 20:50, supersedes the table above)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| A (NEXT) | Gameplay renders and runs on Mullion main + archive-off | Away-only run (user idle). Title -> main menu -> click "New Game" (961 905, hover then click again). New Game goes to an EMPTY slot (2 of 3 empty). If ANY dialog mentions overwriting and names Player/Lv 26/Vermund, click No. Character creator -> accept defaults -> prologue. Back up saves first (game-lab does). | in-game fps/GPU ms, crashes, visual bugs (shots), Mullion flight dumps |
| B | Menu/gameplay GPU-bound (GPU 32-50 ms at 1080p) | In-game graphics: preset Low, then render resolution / upscaler (DD2 has FSR/DLSS options; MULLION_ENABLE_NVEXT=1 maps DLSS->MetalFX), fullscreen instead of windowed to leave "Composited" | GPU ms / fps on the same menu + prologue |
| C | Shader compile + stutter limited by wineserver sync (wineserver 63% CPU) | Launch options `WINEMSYNC=1 CX_GRAPHICS_BACKEND=dxmt %command%` (pinned tool keeps options; edit localconfig LaunchOptions or game-lab compat) | time to main menu with warm cache (now ~9 min incl. compile; v0.5a2 warm ~5 min) |
| D | Pipeline archive hang root cause (would give back archive's launch-time savings) | MULLION_PIPELINE_ARCHIVE=1 + MULLION_LOG_LEVEL=trace + MULLION_LOG_PATH; winedbg `info thread`/`bt` on the hung compile threads; check whether a thread holding the archive queue was terminated (no mullion-archive-thread was alive) | hang reproduced/explained; patch Mullion instead of disabling |
| E | Lock-emulated 64-bit atomics cost in gameplay | MULLION_DIAG=profile + MULLION_DIAG_PATH, tools/mullion-diag report | share of frame time in visibility-buffer passes |
| F | Track Mullion main daily | rebuild from ~/src/mullion-main (git pull, re-apply mullion-local-archive-off.patch, meson install -C build64, copy x86_64 files) | A/B fps |

## Run 20261106-232311 (Mullion main + archive-off, 1500 s requested) - 2026-11-06 23:3x
- Exited at 398 s: GPU page fault (kIOGPUCommandBufferCallbackErrorPageFault, MTL4 cmd buffer 31224) -> DXGI_ERROR_DEVICE_REMOVED in Present1. fps_avg 28.5, p99 115 ms. failure_classes [gpu-hang].
- Sequence: START GAME replay click at 270 s and again at 335 s (second click hit a later screen; two clicks too many once cache is warm - menu arrives faster); fault ~60 s after. Flight record: ~/Library/Logs/Mullion/DD2.exe.flight (dump "removed device" at line 45899). Earlier c0000005 @0x1f892db write 0x100 repeats (caught, benign).
- Warnings before the fault: GetResourceAllocationInfo refused for dimension-3 (3D) textures 512x512x1 formats 71/98/99 (d3d12_texture.cpp:230) -> likely bad/missing resource then GPU fault. Candidate cause: 3D textures with depth 1 refused in Mullion PopulateWMTTextureInfo.
- User was at the Mac (idle 6 s min), so no gameplay clicks were attempted. Approach A (New Game) still not reached.
- Next: replay only ONE START GAME click (drop duplicate line in ingame-clicks, timing-based), inspect shot at fault time, look at d3d12_texture.cpp:230 for dimension 3 depth 1 handling; retry A when user away.

## Run 2026-11-06 23:41 (1200 s, Mullion main + archive-off, ONE START click) - 2026-11-07
- Full 1200 s, no crash, no fault, failure_classes []. Main menu reached and held ~20 min; fps_avg 19.3, GPU 35.7 ms (menu, 1080p, GPU-bound).
- So the 23:23 page fault (398 s) was NOT reproduced: it followed the duplicate START click (second click landed on a later screen). Treat as input-timing, not a Mullion defect, unless it recurs.
- New Game (approach A) still not reached: user was at the Mac, gclick refused. Next: away-only run, click New Game (961 905 twice: hover then click), empty slot only; never click Yes on an overwrite dialog naming Player/Lv 26.

## Run 20261107-010947 (1500 s, Mullion main + archive-off) - 2026-11-07 (approach A DONE)
- First gameplay: title -> Change Save Slot -> empty slot 2 (clicked twice) -> "No saved data found... overwrite the current slot" (current = empty slot 2; user's slot 1 backed up in save-backups/20261107-010947) -> Yes -> Normal mode Yes -> loading -> intro cutscene renders (28-38 fps, GPU 13-29 ms). No crash.
- Click path (gclick 2054970): New Game 961 905 x2; slot picker "Empty" slot2 961 420 x2; Yes 960 621; Normal Yes 960 621. Need hover then click each.
- Next: B (in-game fps in open world past the cutscene/character creator; graphics preset/upscaler), check that user's slot 1 file is unchanged.

## Run 20261107-014238 (1500 s, Mullion main + archive-off) - 2026-11-07
- Full 1500 s, no crash, failure_classes []. fps_avg 21.8, GPU 30.7 ms, p99 93 ms. Reached main menu (12-33 fps, GPU 17-65 ms); Change Save Slot picker opened (slot 1 Player Lv26 untouched, slots 2/3 empty). Only 1 clean click window left, so New Game / character creator / open world not reached this run.
- Next: B. Start run, replay path to New Game (clicks already in ingame-clicks), walk character creator with defaults, measure open-world fps; then in-game graphics preset/upscaler (Options at menu). Never click Yes on a dialog naming Player/Lv 26.
- 2026-11-07 02:20 user paused everything; any run/task in flight was stopped by the pause, NOT a crash.

- User definition of 'runs perfectly' (2026-11-07): performance similar to what a PC GPU in the same class as the M1 Max GPU (comparable AMD or NVIDIA cards; research which ones and cite sources) gets in that game at the same settings, with no bugs. Fair comparison only (user, 2026-11-07): use the SAME settings the benchmark used for those cards (resolution, preset, upscaler, options) and match their fps at those settings. Lowering settings below the benchmark's to gain fps does NOT count. The lab may change a game's graphics settings only to match a benchmark's settings or to compare like with like, never in the user's own games. For DD2: find benchmark fps for the M1 Max-class AMD/NVIDIA cards (cite) and set that as the target in this file; tune in-game graphics settings toward it once in gameplay.

## Run 20261107-030340 (420 s, Mullion main + archive-off, pinned tool) - 2026-11-07 03:04
- Result: exited at 47 s, no frames (stage launcher-or-menu-no-frames). Only screenshot is the bare desktop, so the game window never appeared.
- A leftover session from my earlier 02:53 background run (wineserver pid 8047, DD2.exe) was still alive and blocked the gate; killed it with `game-lab.py stop 2054970` before this run.
- Not yet diagnosed: no new notproton-wine log was written for this run (newest is 02:08). Check whether the 47 s exit came from the stop step or from the launch.
- Also: the 02:53 background run was killed (status 143) when its tool shell ended. Use a foreground `run` (<= 600 s) or `nohup` with `setsid`, not `&` inside a short tool call.
- Web benchmark targets (user definition, 2026-11-07): CheckFPS estimates only (not measured): RTX 3060 ~52 fps 1080p Ultra / ~40 fps 1440p Ultra; RX 6700 XT ~59 fps 1080p Ultra / ~47 fps 1440p Ultra. Sources: https://checkfps.io/en/fps-calculator/dragons-dogma-2/rtx-3060 , https://checkfps.io/en/fps-calculator/dragons-dogma-2/rx-6700-xt , https://pcgamecheck.com/can-i-run/dragon-s-dogma-2/amd-radeon-rx-6700-xt . Needs a measured source (ComputerBase https://www.computerbase.de/2024-03/dragons-dogma-2-benchmark-test/ , GamersNexus https://gamersnexus.net/game-benchmarks-graphics-guides/dragons-dogma-2-mess-gpu-cpu-benchmarks-bottlenecks-crashes) at matching settings before tuning toward it.
CHANGED: none to the game; stopped the leftover session from the 02:53 run and reran the same Mullion + archive-off config (420 s).

## Deep dive 2026-11-07 03:10- (Opus)
- 03:04 run's 47 s exit: Steam started the game process at 03:04:50 and removed it at 03:05:13 (console_log); no Mullion
  flight dump was written (newest 02:54), and Steam itself had restarted at 03:03:47 (after the leftover 02:53 session was
  killed). Not reproduced/diagnosed yet: watch whether it recurs (A6).
- Measured target (ComputerBase, https://www.computerbase.de/artikel/gaming/dragons-dogma-2-benchmark-test.87472/seite-2):
  1920x1080, max graphics details, DLSS/FSR Quality, no ray tracing, 20 s open-world run near Melve (outpost waypoint
  "Außenposten der Grenzwache"), daytime. Avg fps: RTX 3060 47.3, RTX 4060 48.3, RX 7600 46.9, RX 6700 XT 49.2.
  M1 Max target = ~47-49 fps avg at those exact settings. (CheckFPS numbers above are estimates; use these instead.)
- Root cause of the #154 archive hang (likely): Mullion PR #175 (open, 2026-11-06, https://github.com/dttdrv/mullion/pull/175):
  Metal's copy of a loaded MTLBinaryArchive grows with the square of its pipelines (4,000 pipelines: 6 s load, 13.9 GB;
  God of War Ragnarok sat >30 min in Metal's loader), and Metal refuses to re-serialize an archive once a new pipeline
  reuses a vertex function it already holds. DD2 makes ~33k PSOs, so one archive is the worst case. PR #175 keeps
  shards of 32 pipelines, each written once, and widens num_binary_archives_for_lookup to uint16 (winemetal.so ABI change).

## Ranked approaches (2026-11-07 03:30, supersedes the 20:50 table)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| A1 (NOW) | Sharded archive (PR #175) removes the hang AND lets warm launches skip Metal pipeline compiles (less launch time, less in-game PSO stutter) | Mullion main 78509d7 + PR #175 ab5dad1 + local switch patch (lab/2054970/mullion-local-archive-switch-pr175.patch: archive ON unless MULLION_PIPELINE_ARCHIVE=0). x86_64 d3d12/d3d12core/dxgi/d3d11/d3d10core/winemetal.dll + x86_64-unix/winemetal.so into the Mullion runner; backup ~/claude-queue/backups/mullion-main78509d7-archiveoff-x86_64-20261107 (restore = copy both dirs back). Old single pipelines_400.metallib moved aside. ingame-clicks = ONE START at 270 s | run 1: no hang, pipelines_400_N.metallib shards appear, title reached; run 2: time to title (screens) vs ~260 s, p99 frame time vs 83-115 ms |
| A2 | Gameplay fps at the ComputerBase settings | In-game: 1080p, max preset, FSR Quality (or DLSS Quality via MULLION_ENABLE_NVEXT=1 if offered), RT off; walk New Game on empty slot 2 -> creator defaults -> first open-world area, daytime | avg fps vs 47-49 target |
| A3 | Where GPU time goes (lock-emulated i64 atomics in visibility buffer?) | MULLION_DIAG=profile + MULLION_DIAG_PATH in gameplay; tools/mullion-diag report | top passes by GPU ms |
| A4 | Metal 4 path costs/faults on Apple7 | MULLION_D3D12_METAL4=0 A/B (23:23 page fault was an MTL4 command buffer) | fps, faults |
| A5 | wineserver sync limits compile/stutter (63% CPU) | WINEMSYNC=1 in launch options (Steam must be quit; batch with A4 env changes) | time to title, p99 |
| A6 | Early no-frames exit (03:04, 23 s game process) | if it recurs: WINEDEBUG=+seh,+loaddll,+process to a log, check Steam restart timing | reproduce or close |
| A7 | "Composited" presentation costs fps | in-game Fullscreen/Borderless vs Windowed; HUD shows Direct? | fps delta at same settings |

## Results 2026-11-07 03:38-04:30 (deep dive, Opus)
- Run 20261107-033812 (A1: main + PR #175 shards + archive ON, 1200 s): hang REPRODUCED. 40 shards written in ~2 min, then
  "Compiling shaders..." froze; `sample`: 6 threads in -[_MTLBinaryArchive getBinaryDataForKey:] -> _dispatch_sync_f_slow;
  the thread labelled "DispatchQueue: MTLBinaryArchive (serial)" sat in ntdll.so NtWaitForAlertByThreadId (a PE-side
  wait). Exit at 604 s was MY winedbg attach (DD2 terminated on attach), not a crash. PR #175 does not fix DD2's hang.
- Root cause (PROVEN 2026-11-07 04:15): local patch mullion-local-unixcall-fault-log.patch makes Release winemetal.dll log
  every unix call that returns non-zero (Release ignored the status). Run 20261107-041305 (diag, archive ON, 600 s): at
  04:15 unix call 0x71 = _MTLBinaryArchive_serialize returned c0000005 on the archive writer thread, followed by
  0x1c/0x1b/0x08/0x01 (NSObject_description, lengthOfBytes, getCString, release on the bogus error handle, all c0000005);
  shards froze at 498 that same minute and compile hung again. Mechanism: -[MTLBinaryArchive serializeToURL:] faults
  (access violation inside Metal under Rosetta, macOS 27.2); Wine's handle_syscall_fault (dlls/ntdll/unix/signal_x86_64.c)
  returns the exception code from the syscall and drops the unix frames, so Metal's dispatch_sync on the archive's serial
  queue is never unlocked; every later pipeline lookup waits on that queue forever. 498 earlier serializes succeeded:
  it is content- or state-specific. PR #175's author tested macOS 27.3; we are on 27.2 (26B5091g).
- Installed now: main 78509d7 + archive-off + fault log (/tmp/mullion-unixcall-faults.log lists any faulting unix call;
  check it after every run). Built with an arm64 winebuild (see NEEDS-USER Rosetta note).
- Side effect: since ~03:55 new Rosetta translations hang (state U) after my lldb attach; cached ones (wine, wineserver)
  run. Never attach lldb/debugserver or winedbg to DD2 again (winedbg attach also kills it). NEEDS-USER.md has the reboot step.

## Ranked approaches (2026-11-07 04:30, supersedes 03:30 table)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| A2 (NEXT) | Gameplay fps at ComputerBase settings | In-game 1080p, max preset, FSR Quality, RT off; New Game on empty slot 2 (clicks in APPROACHES/ingame-clicks header) -> creator defaults -> first open area, daytime. ingame-clicks has ONE START click | avg fps vs 47-49 target; /tmp/mullion-unixcall-faults.log empty |
| A1c | Find WHAT serialize touches when it faults, then avoid it | Launch options `WINEDEBUG=+seh MULLION_PIPELINE_ARCHIVE=1` (Steam quit; game-lab set_launch_option) -> "returning to user mode" / "code=c0000005 addr=... ip=..." lines in the run log; map ip to Metal/AGX symbol (`atos -o` the dylib from vmmap) | fault ip/symbol |
| A1d | Archive without the poisoned queue | In winemetal_unix.c _MTLBinaryArchive_serialize: serialize a COPY (new archive + addFunctions of this shard's descriptors) so a fault cannot lock the archive pipelines look up; or write shards only at device end (closing) | no hang with archive on; time to title on 2nd launch |
| A1e | macOS 27.3 fixes the Metal fault (PR #175 measured on 27.3) | user's call: OS update (NEEDS-USER) | retest A1 |
| A3 | GPU time breakdown | MULLION_DIAG=profile + MULLION_DIAG_PATH | top passes |
| A4 | Metal 4 vs 3 | MULLION_D3D12_METAL4=0 | fps, faults |
| A5 | wineserver sync | WINEMSYNC=1 | time to title, p99 |
| A7 | Composited presentation | in-game fullscreen/borderless | fps delta |
- 2026-11-07 08:11 A2 run 20261107-081129 stopped: macOS 'Developer Tools Access' asked for an admin password (take control of another process). Not entered by the lab. Likely from a debugger attach. User action: dismiss or allow it, then rerun A2.

## Deep dive 2026-11-07 11:42-12:25 (Opus)
### Root cause of run 20261107-081129 (12.1 fps, "gpu-hang") = local model stole the GPU, not Mullion
- HUD: menu 25-89 ms/frame until 08:23, then 280-550 ms/frame from 08:24; 08:37 Metal killed a command buffer with
  kIOGPUCommandBufferCallbackErrorImpactingInteractivity (0x0e) -> DXGI_ERROR_DEVICE_REMOVED.
- ~/.ollama/logs/server.log: agent-fast loaded 08:17:53, MLX runner 08:24:02, 4-min generations 08:24-08:29+. Caller:
  ~/.local/bin/la (local Ollama, no game check; tools/digest.sh falls back to it, Claude runs call it directly).
- FIXED: la now execs la-cloud while wineserver(-x86|-arm64)/wine-preloader runs (backup la.bak-20261107-gameguard;
  test tests/la-game-guard-test.sh, in tests.list). RULES.md wine check regex fixed too (old one missed wineserver-x86).
- 081129's numbers are invalid. Do not count it as a Mullion GPU hang.

### Run 20261107-114604 (profiling, 1500 s, menu only): clean
- Launch options MULLION_DIAG=profile MULLION_DIAG_PATH=/tmp/dd2diag MULLION_TRACE_GPU=1 (restored to
  `CX_GRAPHICS_BACKEND=dxmt %command%` after). No faults, no device removal, /tmp/mullion-unixcall-faults.log empty.
  fps_avg 16.1 / GPU 44.6 ms on the main menu with the profiler on (it writes 2.5 GB, costs fps).
- mullion-diag over the last 1804 frames (report: mullion-diag-report-20261107-114604.txt):
  - 57 ms/frame; held by GPU 74%, Mullion CPU 17%, app 0.1%. ~2770 draws+dispatches, 155 passes per frame.
  - ONE compute pipeline `054f6c09c3ad...` = 18% of all GPU time: ~125 dispatches, ~14.7 ms per frame (2 passes/frame).
    Prime suspect: DD2's 64-bit atomics, which Mullion emulates with spin locks on M1 (Apple7 has no 64-bit atomics;
    dxil_converter.cpp `native_extreme` uses Metal's 64-bit min/max only where the GPU has it, `locked` otherwise).
    UNPROVEN until the shader is dumped (B1).
  - "Clear" passes show 65% of GPU time with single passes of 1-8 s: timestamp artifact (empty encoders spanning waits),
    not real work; gpu_clock per frame is ~36 ms.
  - Mullion CPU: MTL4CommandBuffer_waitUntilCompleted 94580 calls (82% of bridge time; completion thread, check it is
    not on the present path), encodeCommands 2.0 M calls, ~35 command buffers committed per frame.
- Mullion log: 21x "CommandAllocator: Reset while 1 of its submitted lists have not completed" at 58-60 s (load).
  Likely a benign accounting race (app fence via shared event signals before the completion thread does pending--),
  but ReleaseRuns() would recycle arena memory a still-running list reads: candidate for the 23:23 GPU page fault.
- 1156x "GetResourceAllocationInfo ... is refused" (BC1/BC4/BC7 512-1024 px with 4 KB alignment): correct D3D12
  behaviour (estimate > 64 KB), the game retries at 64 KB. Noise only.

## Ranked approaches (2026-11-07 12:25, supersedes 04:30 table; A1c/A1d/A1e archive items kept below)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| B1 (NEXT) | Hot compute pipeline 054f6c09 (14.7 ms/frame) is lock-emulated 64-bit atomics | Launch options `MULLION_TRACE_SHADER=heavy MULLION_TRACE_DIR=/tmp/dd2trace CX_GRAPHICS_BACKEND=dxmt %command%` (quit Steam first; game-lab set_launch_option), 600 s menu run; find 054f6c09 in /tmp/dd2trace/shaders/, check its DXIL for AtomicBinOp/AtomicCompareExchange on i64 and which op | shader op list; yes/no 64-bit atomic |
| B2 | If B1 = 64-bit max/min with unused result (packed depth/id): cheaper exact emulation on Apple7 | airconv patch: for UMax/UMin with unused result on a raw buffer, atomically LOAD the high word first and skip the lock when it is already greater than ours (a max-only word only grows, so ours cannot win; do not write the high word outside the lock); only ties/possible wins take the lock. Valid only when every op on that word in the shader is the same UMax (or UMin, mirrored). Rebuild, mullion-local-atomic64-fastpath.patch | that pipeline's GPU ms (mullion-diag), menu fps, no visual change (screenshot diff) |
| B3 | Lock table contention | Look at lock table size/hash in dxil_converter.cpp `atomic_locks` + device lock table; double it / hash by word address bits above the cache line | same as B2 |
| A2 | Gameplay fps at ComputerBase settings (1080p max, FSR Q, RT off) | New Game on empty slot 2 via live clicks (see header), then first open area | avg fps vs 47-49 target |
| B4 | Allocator reset race recycles memory in use | Mullion patch: in CommandAllocatorImpl::Reset, when pending>0 wait (bounded, 50 ms) for pending==0 before ReleaseRuns; log how long | ERR count -> 0; no page fault in 3 long runs |
| B5 | Present path waits on GPU per frame (57 ms frame vs 36 ms gpu_clock) | From the report: check whether the presenting thread's waits are MTLSharedEvent_waitUntilSignaledValue / frame latency; try DXGI max frame latency 3 (MULLION env if any) | frame ms vs gpu_clock gap |
| A4 | Metal 4 vs 3 | MULLION_D3D12_METAL4=0 | fps, faults |
| A5 | wineserver sync | WINEMSYNC=1 | time to title, p99 |
| A1d | Archive without the poisoned queue | serialize a COPY in winemetal_unix.c | no hang with archive on |
| A1e | macOS 27.3 fixes the serialize fault | user OS update (NEEDS-USER) | retest |
- Upstream (checked 12:00): no Mullion commits after 78509d7; open PRs to A/B: #155 (specialize pipelines differing only in
  targets), #167 (indirect draw with known count), #173 (tessellation via Metal tessellator). https://github.com/dttdrv/mullion/pulls
- 2026-11-07 13:19 user paused the GAME LAB (lab/PAUSE) to focus on speed-up work; runner/swarm stay on. Not a crash.

## 2026-11-08 05:35 supervisor: lab restarted + env-forwarding warning
- Lab restarted (lab/PAUSE removed, held tasks back in tasks/). Reason: user rule 2026-11-07 14:36; speedup-sweeps and knowledge-wiki are done and dry-tested.
- NotProton passes launch-option env to the game ONLY for CX_GRAPHICS*/D3DM_*/DXMT_*/DXVK_*/FEX_*/MTL_*/ROSETTA_*/Steam* + WINEMSYNC/WINEDLLOVERRIDES/WINEDEBUG/WINEDLLPATH (run script line ~1878). MULLION_* in a Steam launch option is silently dropped: any earlier MULLION_* A/B done through launch options did not test anything. Use `launchctl setenv` (tools/sweep.py now does this itself and restores after each variant). D3DM_VENDOR_ID/DEVICE_ID do get through launch options.

## 2026-11-08 08:20 B1 RESULT (run via launchctl setenv MULLION_TRACE_SHADER=heavy, 600 s menu, avg 15.7 fps)
- Shader 054f6c09 (mainCS, 810 lines DXIL; dump lab/2054970/054f6c09-dxil.dis) has exactly ONE i64 atomic: `dx.op.atomicBinOp.i64 op=7 (UMax)` on RWStructuredBuffer<uint64>, value = (hi32<<32)|lo32 packed, RESULT UNUSED. => visibility-buffer depth/id max. B2 precondition met (single op type on that word).
- NEXT: B2 airconv fast path in Mullion: for UMax with unused result, atomic-load the word first, skip the lock if existing >= ours. Need source location of the i64 lock emulation in mullion (dxil_converter.cpp atomic_locks).
- launchctl MULLION_TRACE_* env unset after the run.
CHANGED: this attempt only traced shaders (MULLION_TRACE_SHADER=heavy via launchctl); no behaviour change.

## 2026-11-08 08:50 B2 DONE: UMax-unused i64 fast path installed (runner backup: backups/mullion-runner-pre-fastpath-20261108)
- Patch lab/2054970/mullion-local-atomic64-fastpath-full.diff (src/airconv/dxil_converter.cpp, vs 78509d7 + other local patches): for 64-bit UMax with unused result on a device word, read the HIGH half first (atomic OR 0 on Apple7); if it is already > our high half the lane takes no lock (high half of a max-only word only grows, torn read is safe). Ties/wins take the lock as before. Caveat: assumes the word is only ever UMax'd within a frame (clears are barrier-ordered); a word that other shaders reset mid-frame could skip a legitimate max.
- Run 600 s menu/save screen, no early exit: avg 27.1 fps (B1 baseline 15.7 same screen; earlier menu runs ranged 15.8-25.7, so noisy; not yet a proven gain). Need: mullion-diag GPU ms of pipeline 054f6c09 vs 14.7 ms, and a visual diff in gameplay.
- NEXT: A2 gameplay at ComputerBase settings; MULLION_DIAG=profile (via launchctl setenv) to confirm 054f6c09 ms.
CHANGED: Mullion airconv UMax-unused i64 high-half pre-check (no lock when already greater), rebuilt x86_64 dlls + winemetal.so into the mullion runner.

## 2026-11-08 09:05 run (menu/save screen, 420 s): avg 19.1 fps, min 0.3 (noisy, menu only; click deferred "user present" for most of run)
- MULLION_DIAG=profile via launchctl: profile did NOT write: "mullion-diag: open record: Read-only file system", empty dir. It needs an output dir env (likely MULLION_DIAG_DIR=/tmp/dd2diag; check mullion README/src for the exact name) set alongside.
- Fast-path pipeline compile time for 054f6c09 logged 1.43 ms (compile, not GPU time).
- NEXT: rerun with launchctl setenv MULLION_DIAG=profile + MULLION_DIAG_DIR=/tmp/dd2diag (mkdir first) to get GPU ms of 054f6c09 vs 14.7 ms; then A2 gameplay when user away.
CHANGED: only MULLION_DIAG=profile env (no output written); no behaviour change.

## 2026-11-08 09:55 note (user session)
- Until now the local model (agent-fast, 24 GB, Metal) could stay loaded on the GPU during game runs (keep_alive up to 30 min). Earlier fps numbers may be slightly low/noisy because of it. From now on game-lab.py run unloads it before launch and keeps it unloaded. Compare new runs against this.

## 2026-11-08 09:50 attempt (MULLION_DIAG=profile + MULLION_DIAG_PATH=/tmp/dd2diag via launchctl): NO MEASUREMENT
- Correct var name is MULLION_DIAG_PATH (not _DIR), per mullion-main/tools/mullion-diag.
- Run 400 s: first try at 09:14 left no result json; second hit "no-launch: retrying once" (user present at Mac, idle 166 s) and the call was killed by the 10 min tool limit. /tmp/dd2diag empty. launchctl vars unset afterwards.
- LESSON: run `game-lab.py run` with `nohup ... &` and poll with sleep loops <10 min per call, never a foreground call with run time near the tool limit. Mistake: a 5 s test run I started also ended no-launch (pollutes result history: result-20261108-092437.json).
- NEXT: rerun with nohup when user is away: launchctl setenv MULLION_DIAG=profile MULLION_DIAG_PATH=/tmp/dd2diag; read /tmp/dd2diag/mullion-<pid>.diag for 054f6c09 GPU ms vs 14.7 ms; then A2 gameplay.
CHANGED: nothing vs the 09:05 attempt except correct MULLION_DIAG_PATH name (run did not complete).

## 2026-11-08 10:11 attempt (MULLION_DIAG=profile + MULLION_DIAG_PATH=/tmp/dd2diag, 400 s): NO LAUNCH x2
- run 095856: no-launch; retry 101118: no-launch. Both: Steam never logged a launch for 2054970 (last Steam log entries for the game are 08:59-09:07; console_log ends 09:14 with steam://exit). cause_unknown.
- Retry log shows the launch command was issued (waitforexitandrun) and immediately ended by "termination signal" + "exit 143", no game process seen. /tmp/dd2diag stayed empty.
- Env vars unset again after the runs (launchctl unsetenv); nothing left set.
- NEXT: check Steam client health (steam_osx pid 99368 is running; steam://exit at 09:14 may have been a stop), restart Steam cleanly via the lab's own launcher path, then one rerun with MULLION_DIAG on. Do not change the game's graphics settings.
CHANGED: MULLION_DIAG=profile + MULLION_DIAG_PATH set for the two runs (no measurement); no launch reached Wine, so no behaviour change vs 09:05.

## 2026-11-08 10:42 run (user session; local AI fully OFF: Ollama app+server quit, llama-cpu stopped; 600 s)
- Avg 27.4 fps, min 0.3, 17444 samples, no early exit (result-20261108-104219.json). Same screen class as 08:28 (27.1) / 09:05 (19.1).
- No-launch cause 09:14-10:30 FIXED: steam://exit left steam_osx running but logged off; Steam SIGTERMed every launch at once. game-lab.py steam_ensure() now restarts Steam when it is not running or logged off (connection_log "Log session ended"), steam_start() retries once.
- Old `ollama stop` CLI call in run() removed (it relaunched the Ollama app mid-run).
- NEXT (unchanged): MULLION_DIAG=profile + MULLION_DIAG_PATH=/tmp/dd2diag run for 054f6c09 GPU ms; then A2 gameplay.
CHANGED: Steam restart + local AI off; no game/graphics change.

- 2026-11-08 11:51 auto-sweep queued from research: DXVK_SHADER_CACHE_PATH=/dev/shm/localjit_cache (auto-20261108-1151.json; results in SWEEP-*.md)

- 2026-11-08 12:56 auto-sweep queued from research: MVK_CONFIG_ENABLE_EXPERIMENTAL_RAY_TRACING=1; MULLION_GPU_FAMILY=Apple7; MULLION_FLIGHT=exit; MULLION_D3D12_DUMP_FRAMES=1 (auto-20261108-1256.json; results in SWEEP-*.md)

## 2026-11-08 13:20 run review (no new run this attempt)
- Sweep 11:04 base variant aborted-safe: the OCR guard (tools/sweep.py FORBID `lv. 26`) saw the user's save summary on the load screen. The guard works; the flow reached "Load from Last Saved Data". Fix needed in the flow: reach New Game on an empty lab slot. Not done: Change Save Slot can overwrite Player's save, so the slot must be checked first.
- Run 11:05 ended at 301 s with status 143 (SIGTERM) after "termination signal received, killing wine prefix"; no game exception. Requested 1500 s. The source of the signal is unidentified (candidates: runner timeout/coexist stop). Log it, do not assume a game bug.
- Runner: the run log shows the Mullion build crossover-27.0.0.41073-mullion via notproton-mullion-rosetta-41073 (DXMT). result.json's "crossover-...-fex" label is wrong for that run.
- Unrelated fatal in the same log: the installer's CodecCheck (UniversalApiContract TypeLoadException) at startup. Same as the older NO-LAUNCH note; check it before calling the run clean.
- Metal HUD in the 11:10 run: 28-33 fps menu, 17 ms GPU-side ceiling, periodic drops to 15 fps.

- 2026-11-08 13:25 auto-sweep queued from research: MVK_CONFIG_DEFERRED_PIPELINES=1; MVK_CONFIG_PARALLEL_STAGE_COMPILE=1 (auto-20261108-1325.json; results in SWEEP-*.md)

## Deep dive 2026-11-08 13:20- (Opus): the GPU cost is the 64-bit atomic emulation, not frame pacing
- NEW DATA (never analysed before): the 11:05 run left a 300 MB Mullion profile (/tmp/dd2diag/mullion-47910.diag; the
  launchctl MULLION_DIAG=profile + MULLION_DIAG_PATH=/tmp/dd2diag vars were still set). Report:
  lab/2054970/mullion-diag-report-20261108-110516.txt, heavy frame: mullion-diag-frame6575.txt.
- Heavy 3D frames (~3900 draws, the title/load-screen world view, the closest thing to gameplay measured so far):
  60-90 ms a frame (~13-16 fps), GPU-bound. Frame 6575: GPU 53.6 ms, of which pipeline 054f6c09 = 26.2 ms (49%),
  one pass of 156 dispatches = 24.4 ms. Without it the frame would be ~27 ms (~37 fps). The 47-49 fps target
  needs ~21 ms: 054f6c09 is THE bottleneck, everything else together is ~27 ms.
- B2 fast path (high-half pre-check) gain is small: 054f6c09 per pass 9.83 ms (11-07 profile) -> 8.70 ms (11:05),
  per draw 0.157 -> 0.152 ms. The 15.7 -> 27 fps menu "gain" was mostly the local AI being off + screen noise.
- 054f6c09 identified (DXIL resource names): RE Engine meshlet VISIBILITY-BUFFER SOFTWARE RASTERIZER
  (StructuredBuffer<BindlessMeshInstance>, StructuredBuffer<CulledMeshletInfo>, RWVisibilityStructuredBuffer
  RWStructuredBuffer<uint64>). Each thread scan-converts a small triangle: outer loop over rows, inner loop over
  pixels, one InterlockedMax(uint64 depth<<32|id) per pixel, result unused (same pattern as UE5 Nanite).
- Mullion's emulation (src/airconv/dxil_converter.cpp `locked`): per-word spin lock taken from a hashed lock table of
  bit_ceil(total_lanes) = 4096 locks on M1 Max (d3d12_device.cpp), 3 device-scope fences per update. A 1080p
  visibility buffer is ~2M words: every lock covers ~500 pixels, so lanes rasterizing DIFFERENT pixels wait for each
  other (false sharing), and a SIMD group defers every lane whose lock equals its first lane's to a later round.
- Ruled out: frame-latency serialization (Mullion kSwapchainLatency=1): DD2 never waits on the latency object (0
  "latency" wait spans in the diag; its waits are fence waits). MTL4CommandBuffer_waitUntilCompleted (82% "bridge
  time" in the 11-07 report) is the completion thread waiting, forced by profile mode (d3d12_command_queue.cpp:875),
  not render-thread time.
- Upstream (checked 13:35): no Mullion commits after 78509d7; new open PRs #176 (GS layer), #177 (AS matrices): none
  touch atomics. Prior art: philipturner/ue5-nanite-macos AtomicsWorkaround (32-bit packed lock+counter+depth CAS,
  ~150 races/dispatch on M1 Max) https://github.com/philipturner/ue5-nanite-macos/blob/main/AtomicsWorkaround ;
  RE Engine strand hair also uses a hybrid HW+SW rasterizer https://wccftech.com/re-engine-path-tracing-ser-restir-gi-dlss-rr/amp/

## Ranked approaches (2026-11-08 13:40, supersedes the 12:25 table; B1/B2 done)
Metric for C1-C4 (scene-independent, same screens): 054f6c09 GPU ms per dispatch and per heavy frame
(`mullion-diag report <dir> --frame N` on a ~3900-draw frame), plus heavy-frame fps. Baseline 11:05 run: 24.4 ms /
156 dispatches = 0.157 ms/dispatch; heavy frames 60-90 ms.
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| C1 (NOW) | False sharing on a 4096-lock table serializes lanes of different pixels | mullion-local-atomic64-locktable.diff: lock table = total_lanes*64 = 262144 locks (1 MB), `MULLION_ATOMIC64_LOCKS=<n>` overrides (launchctl setenv; 4096 = old). Only d3d12core.dll changes, no shader-cache rebuild (mask is read at run time). Backup backups/mullion-runner-pre-locktable-20261108 | ms/dispatch vs 0.157; then sweep MULLION_ATOMIC64_LOCKS 4096 / 262144 / 4194304 |
| C2 | Lanes of one SIMD group on the SAME word (shared triangle edges) still serialize | airconv: for UMax-unused, simd_max-reduce lanes with equal key first (loop over unique keys with simd_broadcast_first + ballot), only the winning lane enters `locked`; also extend the pre-check to (hi > ours) OR (hi == ours AND lo >= ours) reading hi then lo (safe: the word only grows) | ms/dispatch; d3d12_visibility / d3d12_atomic64_pixels tests still pass |
| C3 | 3 device-scope fences per locked update are expensive on Apple7 | read/write the two halves with relaxed device atomics and keep one acquire (after taking the lock) + one release (before freeing) | ms/dispatch; atomic64 tests pass |
| C4 | Lock-free exact UMax for split words (no lock at all) | per word: atomic_max on hi (32-bit, native); a lane whose hi strictly won or tied writes lo with a CAS loop that re-checks hi after each try and retries while hi == ours and lo < ours; exactness argument + test in d3d12_atomic64_pixels before use | ms/dispatch; tests |
| C5 | Offline benchmark so C1-C4 do not need game runs | build Mullion tests (meson -Denable_tests=true in a NEW build dir, e.g. build64t) and time d3d12_visibility (Nanite-like 1024^2, 16 writes/pixel) under the mullion runner's wine | test time per variant |
| A2 | Gameplay fps at ComputerBase settings (1080p max, FSR Q, RT off, open world near Melve) | still needs walking the prologue on an empty slot (slot 2 has NO lab save yet; 11-07 New Game never autosaved). Needs verified keyboard/controller input into DD2 (tools/post-key.sh) | avg fps vs 47-49 |
| A4/A5 | Metal 4 vs 3; WINEMSYNC=1 | MULLION_D3D12_METAL4=0 (launchctl); WINEMSYNC=1 (launch option, +20-35% in Crime Scene Cleaner) | heavy-frame ms |
| B4 | Allocator reset race | see 12:25 table | ERR count |

## 2026-11-08 13:29 run C1 (lock table 262144, MULLION_DIAG=profile, 900 s): modest gain, kept
- result-20261108-132918.json: avg 18.3 fps (profile mode on: it forces waitUntilCompleted, so fps reads low), stage
  menu (load screen with world view), no exit/crash, failure_classes []. Log: "atomic64 lock table: 262144 locks".
- Profile (last 300 MB slice; report lab/2054970/mullion-diag-report-locktable.txt): 2151 heavy frames, median 4410
  draws, frame 60.5 ms (11:05 heavy frames: 67.3 ms at 5099 draws; not the same scene, rough), GPU 41.1 ms median.
  054f6c09 = 35% of GPU time, 0.139 ms/dispatch (11:05: 0.152, 11-07: 0.157) => about -9% per dispatch.
- Verdict: false sharing on the lock table is real but small; the lock path itself (rounds, CAS, 3 fences) or the
  rasterizer's own ALU is the cost. Patch kept (exact, not slower).
- NEXT (ranked): C6 upper bound first, so effort goes where the gain is: test-only airconv switch (env read in
  airconv, AIRCONV cache bump, e.g. MULLION_TEST_ATOMIC64_RACY=1) that turns the locked 64-bit UMax into a plain racy
  read-max-write: 054f6c09 ms/dispatch then = rasterizer cost without locking. If big gap -> C2/C3/C4; if small ->
  the rasterizer is ALU/memory bound and the work is elsewhere (render passes 33%, compute 59%).
  Then C5 (offline d3d12_visibility benchmark), C2, C3, C4.
- Profile runs: set `launchctl setenv MULLION_DIAG profile; launchctl setenv MULLION_DIAG_PATH /tmp/dd2diag` only for
  measurement runs and unset after (it was left set since ~10:5x and slowed every run; ~1.6 GB per 15 min). Reports on
  >1 GB records time out: slice the tail and drop passes whose command buffer/calibration is cut off (script kept at
  lab/2054970/diag-slice-filter.py).
CHANGED: Mullion atomic64 lock table 4096 -> 262144 locks (d3d12core.dll, MULLION_ATOMIC64_LOCKS override), one 900 s profiled run: 054f6c09 0.152 -> 0.139 ms/dispatch.

- 2026-11-08 15:53 auto-sweep queued from research: STACKED test of WINEWFUSYNC=1 (auto-20261108-1553.json; results in SWEEP-*.md)

- 2026-11-08 17:37 auto-sweep queued from research: STACKED test of DXVK_HUD=compiler; DXVK_ASYNC=1; MULLION_SHADER_CACHE=0 (auto-20261108-1737.json; results in SWEEP-*.md)

- 2026-11-08 19:57 auto-sweep queued from research: STACKED test of WINEESYNC=1 (auto-20261108-1957.json; results in SWEEP-*.md)

- 2026-11-08 20:27 auto-sweep queued from research: STACKED test of WINEDLLOVERRIDES=dxgi=d3d12; WINEMSYNC_QLIMIT=100 (auto-20261108-2027.json; results in SWEEP-*.md)

## 2026-11-08 22:10 STACKED sweep (title screen, no clicks, local AI off, 120 s window each)
- base 17.8 fps (GPU 41.5 ms) | stack-all-9 17.5 | half-a (MULLION_GPU_FAMILY=Apple7, MVK deferred+parallel compile, WINEWFUSYNC, DXVK_ASYNC) 18.6 (GPU 39.4 ms) | half-b (WINEESYNC, MSYNC, MSYNC_QLIMIT, METAL4=0) failed to start (false Wine check, fixed), rerun queued.
- VERDICT so far: these env settings are within noise (+-1 fps); DD2 here is GPU-bound (~40 ms GPU/frame). Env tweaks will not reach 47-49 fps: the gains must come from GPU-side work (shader/pipeline cost in Mullion: 054f6c09 etc., B3-B5, MetalSharp-Wine comparison).
- Sweep fixes (user session): no-click title flow (sweep-flow-menu.json; DD2 title shows 'Lv. 26' so click flows abort), wait/kill only this game's Wine between variants, anchored Wine check.

- 2026-11-08 22:12 auto-sweep queued from research: STACKED test of MULLION_D3D12_METAL3_EVENT_WAIT=1; CX_GRAPHICS_BACKEND=MULLION (auto-20261108-2212.json; results in SWEEP-*.md)

- 2026-11-08 23:30 review (no game run this pass): latest sweeps SWEEP-20261108-2210 (base 18.2 fps, stack-half-b 17.1) and the 22:10 stack set confirm env-var tweaks are within noise on the title scene. Next real gains need GPU-side work (Mullion shader/pipeline cost, 054f6c09 path). No new env stack queued from this pass.

## Deep dive 2026-11-08 23:40 - 2026-11-09 (Opus): the cost is Mullion's "dispatch in parts", not the locks
- NEW TOOL (approach C5 done): offline benchmark lab/2054970/bench/run-bench.sh + Mullion test d3d12_vbraster.cpp
  (local, ~/src/mullion-main/tests/d3d12; test build dir build64t, dxcompiler/dxil.dll copied from a legit Steam install
  into the lab bottle mullion-scratch/drive_c/ddbench). Shape of 054f6c09: 1920x1080 RWStructuredBuffer<uint64>,
  64-thread groups, 7x7 tiles overlapping 2 px, overdraw 4, InterlockedMax(depth<<32|id) result unused; checks every word.
  Runs the DD2 Mullion runner's wine, ~10 s a variant, refuses while a game's Wine runs.
- FINDING 1: B2 "fast path" (2026-11-08 08:50) was put in the GROUPSHARED atomics path (dxil_converter.cpp `wide`
  loop), not the buffer path dx.op.atomicBinOp uses (`case AtomicBinOp` -> `locked(`). It never applied to 054f6c09;
  the 0.157 -> 0.152 ms change was noise. Now added properly (MULLION_ATOMIC64_UMAX, below).
- FINDING 2 (root cause of the 054f6c09 cost): d3d12_pipeline_compute.cpp: any compute pipeline with lock-emulated
  64-bit atomics sets groups_work_together, and every Dispatch is split into parts of GroupsAtOnce = total_lanes (4096
  on M1 Max) / threads per group = 64 groups, each part its own dispatch with a barrier (Metal only promises forward
  progress inside one threadgroup; Mullion keeps lock holders from waiting behind non-resident spinners). DD2's
  "156 dispatches per pass" are these parts. M1 Max can keep far more threads resident, so the GPU idles.
  Env MULLION_D3D12_THREADS_AT_ONCE=<threads> sets the part size (d3d12_device.hpp GroupsAtOnce).
- Bench (bench/parts-sweep-20261108.txt; local AI was on the GPU during these, relative numbers):
  part size 4096 (default) 215.8 ms/dispatch | 16384 54.3 | 65536 28.7 | 1048576 17.1 (12.6x faster), 0 wrong words.
  Lock form (lock / check / hibit / racy) and lock table size (4096 / 262144 / 4194304) change nothing once parts are
  big (all ~17.0-17.2 ms): C1-C4 are moot, the part barriers were the cost.
- Safety: upstream stress tests d3d12_atomic64_pixels, d3d12_atomic64, d3d12_visibility all pass at
  THREADS_AT_ONCE=1048576 (bench/stress-20261108.txt), no device removal / no hang.
- airconv patch (installed in runner x86_64-unix/winemetal.so; backup backups/mullion-runner-pre-umax-20261108;
  diff lab/2054970/mullion-local-all-20261109.diff): MULLION_ATOMIC64_UMAX=lock|check(default)|hibit|racy for 64-bit
  UMax-unused on buffers in shaders whose only i64 atomics are such maxes; the env is part of the shader-cache key.
  "hibit" = per-word lock in bit 31 of the high half (exact for non-negative float depth, flags device-removed if a
  value has bit 31); "racy" = test only. Kept for later: not needed while parts are the cost.

## Ranked approaches (2026-11-09 00:10, supersedes the 2026-11-08 13:40 table)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| D1 (DONE: +36%) | Big parts remove the 054f6c09 bottleneck in-game | `launchctl setenv MULLION_D3D12_THREADS_AT_ONCE 1048576` (sweep sweeps/parts-20261109.json: base vs parts-1m, title scene) | title fps / GPU ms vs base; faults; device removal |
| D2 | Safe default instead of an env var | if D1 wins with no hang in 3 long runs: patch GroupsAtOnce: for lock pipelines use resident capacity (maxThreadsPerThreadgroup/threads x cores, the `kept` formula) instead of total_lanes; keep the env override | same + 3x 900 s runs without device removal |
| D3 | Part size curve in-game | sweep 65536 / 262144 / 1048576 / 16777216 | fps, faults |
| A2 | Gameplay fps at ComputerBase settings (1080p max, FSR Q, RT off) | still needs New Game on an empty slot + verified input (tools/post-key.sh) | avg fps vs 47-49 |
| B4 | Allocator reset race | see 12:25 table | ERR count |
| C2-C4 | lock form | MOOT per bench (see above) unless D1 fails in-game | - |

## 2026-11-09 00:00-00:45 results (Opus deep dive, title scene, no clicks, local AI off, 120 s window)
- SWEEP-20261109-0000 (env A/B on the old build): base 18.4 fps / GPU 40.17 ms / p99 80.6 -> parts-1m
  (MULLION_D3D12_THREADS_AT_ONCE=1048576) 25.0 fps / GPU 21.51 ms / p99 52.3. 0 faults. Whole-run avg (game-lab
  result-20261109-000807.json) 30.3 fps.
- Made default: runner now has Mullion v102 (lock pipelines in parts of 1048576 threads, MULLION_D3D12_LOCK_THREADS_AT_ONCE
  overrides, 0 = upstream 4096; UMax "check" pre-check on the buffer path; AIRCONV_VERSION 102 so the cache rebuilt).
  Backup: ~/claude-queue/backups/mullion-runner-pre-v102-20261109 (copy both dirs back into lib/dxmt to undo).
- SWEEP-20261109-0028: v102-default 24.2 fps / GPU 21.02 ms / p99 50.5 (cold shader cache, whole run 26.9) |
  v102-hibit 25.2 / 21.34 / 50.2 (whole run 29.7). No lock give-ups, no device removal in any run.
  hibit = no in-game gain: KEEP default "check", hibit stays opt-in.
- NEW BOTTLENECK: frame ~40 ms with GPU ~21 ms -> CPU/submission-bound now (DD2 is CPU-heavy on PC too).
- RISK (web): Metal documents no forward-progress guarantee between threadgroups and Apple GPUs failed the
  occupancy-bound progress model in tests (Sorensen et al., OOPSLA 2021, https://arxiv.org/pdf/2109.06132;
  https://developer.apple.com/forums/thread/831017). Big parts let spinning groups share cores with lock holders;
  Mullion's bounded spin turns a stall into DEVICE_REMOVED (loud, logged "gave up waiting for its lock"). Passed all
  stress tests + 3 DD2 runs; needs long runs (D2) before calling it safe.

## Ranked approaches (2026-11-09 00:50, supersedes 00:10 table)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| E1 (NEXT) | Where the CPU half of the 40 ms frame goes now | one 600 s profile run: `launchctl setenv MULLION_DIAG profile; launchctl setenv MULLION_DIAG_PATH /tmp/dd2diag` (unset after!), then tools/mullion-diag report on a heavy frame: app vs Mullion CPU (encode, waits) vs GPU | ms split per frame |
| E2 | Wine sync now matters (it was noise while GPU-bound) | sweep queued: sweeps/cpu-20261109.json (base vs WINEMSYNC=1 stack) | title fps, p99 |
| E3 | Rosetta cost on DD2's CPU-heavy x86 code | compare the FEX lane (notproton mullion fex tool, if buildable) vs Rosetta; check `ROSETTA_*`/AOT cache state | fps, CPU ms |
| D2 | Big parts are safe long-term | 3 runs of 1500 s incl. gameplay; grep Mullion log for "gave up waiting" / DEVICE_REMOVED | 0 device removals |
| A2 | Gameplay fps at ComputerBase settings (1080p max, FSR Q, RT off) | New Game on an empty slot + verified input (tools/post-key.sh) | avg fps vs 47-49 |
| B4 | Allocator reset race | see 12:25 table | ERR count |
| (opt-in) | hibit | MULLION_ATOMIC64_UMAX=hibit: bench 6.3 -> 4.3 ms, no in-game gain while CPU-bound; retry once CPU is fixed | GPU ms |
CHANGED: Mullion lock-atomic pipelines dispatched in parts of 1048576 threads instead of 4096 (+ UMax pre-check on the buffer path, AIRCONV 102) in the DD2 runner: title 18.4 -> 25.0 fps, GPU 40.2 -> 21.5 ms/frame, 0 faults in 3 runs.

- 2026-11-09 02:50 auto-sweep queued from research: STACKED test of MULLION_D3D12_METAL4=1 (auto-20261109-0250.json; results in SWEEP-*.md)

- 2026-11-09 04:57 (Haiku unattended run, 300 s, no env changes): menu stage only, fps_avg 28.2, fps_min 0.3, p99 66.9 ms, no crash. Run log says Steam restarted "without NotProton injection" and compat_source reports notproton-fex-rosetta-41073 / d3dmetal with Mullion pinned: the lane used needs checking before trusting this number.

## 2026-11-09 05:07 run E1 (MULLION_DIAG=profile, 480 s, menu only, no env changes except diag)
- Result: fps_avg 22.0, fps_min 0.3, p99 83.4 ms, stage menu. Profiling overhead on, so NOT comparable to the 28 fps unprofiled runs.
- Lane check: run used notproton-mullion-rosetta-41073 (pinned in TOOL; mullion-diag file written to /tmp/dd2diag). The compat_source "fex-rosetta / skipped: tool pinned" text is the plan, not the applied tool. The 04:57 run is therefore also a Mullion run.
- Not done: E1 CPU split. tools/mullion-diag does not exist; /tmp/dd2diag/mullion-61681.diag is 1.2 GB and unparsed. Needs a parser or a `la`/fanout map pass on a slice, not a raw read.
- Diag env vars unset after the run (launchctl).
CHANGED: profiling run only (MULLION_DIAG=profile, MULLION_DIAG_PATH=/tmp/dd2diag, 480 s); no game, graphics or backend change.

## 2026-11-09 unattended attempt (Haiku): no game run, queue checked
- Did not launch: sweeps/cpu-20261109.json (WINEMSYNC=1 A/B, E2) is queued and has no SWEEP-*.md yet; a second game run now would collide with it and the menu-only measurement would not separate the two.
- Not yet tried anywhere in this file: GPU vendor/device spoof (VideoPCIVendorID=0x10de, VideoPCIDeviceID=0x2204, 8192 MB) from SWARM.md top rank. Needs a check whether Mullion/DXGI reads the prefix registry for the adapter at all before a run; add a Mullion env knob only if the source shows one (grep found only MULLION_GPU_FAMILY, already swept).
- Next: read SWEEP-cpu-20261109 when it lands; then E1 CPU split (needs a parser for /tmp/dd2diag, not raw reads).

## 2026-11-09 06:00 (headless DD2 attempt, Haiku)
- Last run (052934, 600 s): Mullion lane (notproton-mullion-rosetta-41073), fps avg 30.8, fps min 0.3 (load/menu spikes), p99 66.7 ms, GPU 16.9 ms, 0 faults. NOTE: result JSON `compat_source` says fex-rosetta/d3dmetal and "tool pinned: mullion"; the run log only shows mullion. The JSON field is stale. Treat this run as the Mullion lane.
- Real knobs in ~/src/mullion-main (verified by grep, not from the digest): `MULLION_ATOMIC64_UMAX` = lock | check (default) | hibit (src/airconv/dxil_converter.cpp:2394). `hibit` skips the lock table but is exact only if no stored value has bit 31 of the high half set: a correctness risk, so it is measurement only, not a keep candidate without a bug check. `MULLION_ATOMIC64_LOCKS` sets the lock-table size (src/d3d12/d3d12_device.cpp:396). `MULLION_D3D12_METAL4=0` is read at src/d3d12/d3d12_device.hpp:811.
- `MULLION_D3D12_METAL4=1` already tested (SWEEP-20261109-0251): 23.9 vs base 24.0 fps. No gain.
- Queued: sweeps/umax-20261109.json (default vs hibit, 1200 s each, same flow). Runs when the user is away via the local worker. Compare matching scene stages only.
- Untested and still open: MULLION_ATOMIC64_LOCKS size sweep; in-game Fullscreen vs Windowed (`composited` presentation); WINEMSYNC=1.

## 2026-11-09 06:25 (Haiku, self-review task: GPU identity env test) - no new game run
- tried D3DM_VENDOR_ID=4318 D3DM_DEVICE_ID=10118 (RTX 4070 IDs): result same "Unsupported graphics card" dialog, no start, no fps (already run 2026-11-06 ~21:21 per APPROACHES-20261106-0400.md line 11: "Vendor/device ID does not matter"), source APPROACHES-20261106-0400.md (the 21:21 run has no result-*.json; result-20261106-195711.json and -202329.json are other runs).
- Verdict: CLOSED, not a candidate. The wiki and d3d12-proxy notes that call it the "cheapest untested try" are stale; the wiki page should be corrected to Superseded.
- Not re-run: the same test was already done, and a second run would collide with queued sweeps umax-20261109 and cpu-20261109 (WINEMSYNC=1).
- Note: the self-review premise "no fps verdict yet" is also stale: result-20261109-061208.json fps_avg 24.2 (stage menu, exited 299 s), result-20261109-052934.json fps_avg 30.8 (Mullion lane).

## 2026-11-09 attempt (runner task: stack untried env fixes)
- Read: LOCAL-DIGEST, SWARM digest, 12 results 2026-11-09 (11 menu-stage, 1 gameplay 30.8 fps avg; early exits at ~299 s), overlay check not runnable (tool permission denied, not run).
- Queued sweep sweeps/stack-20261109-1.json (.queue): base / stack-all (WINEMSYNC=1 + D3D12_FORCE_FEATURE_LEVEL=12_2) / half-a (WINEMSYNC) / half-b (feature level). Not yet run; result goes to SWEEP-*.md.
- Not run this attempt: GPU vendor/device spoof (VideoPCIVendorID 0x10de / DeviceID 0x2204, registry, not env: needs a single run, not a sweep); residency-sets patch (non-env, needs a run).
- Caveat: the earlier 19.6 fps v102 sweep and the 27 fps menu numbers are different scenes; no gameplay baseline yet.

## 2026-11-09 attempt (runner task: stack untried fixes) - no new game run
- Gate: `game-lab.py can-run` = ok. No Wine game running, no lab/PAUSE, no PAUSE.
- Not launched: sweeps/stack-20261109-1.json.queue (base / stack-all / half-a / half-b) and sweeps/umax-20261109.json are still queued for the local worker. A manual `run` now would collide with them and mix measurements.
- Next step: the queued stack sweep is the stacked test (WINEMSYNC=1 + D3D12_FORCE_FEATURE_LEVEL=12_2). Read its SWEEP-*.md when it lands. Keep the stack if it beats base, bisect if it is worse.
- Still untried and not in any sweep: MULLION_ATOMIC64_LOCKS size sweep, Fullscreen vs Windowed, Steam shader pre-caching, REFramework Visibility Buffer toggle (in-game, needs a click run).
- CHANGED: none (queued sweeps unchanged; no launch, no code edit).

## 2026-11-09 MetalSharp-Wine research (ranked, not yet tested)
Sources: https://github.com/metalsharp/MetalSharp/blob/main/configs/mtsp-rules-fex.toml , https://github.com/metalsharp/MetalSharp/blob/main/docs/games-supported.md , https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v6.0
1. Routing: their DD2 rule is pipeline=dxmt on Mullion, same as ours. No gain expected from routing alone.
2. METALSHARP_CONFINE_CURSOR (0 or 1) on fullscreen: candidate for the cursor-hiding problem. Try in the A/B only as a separate sweep.
3. Their MoltenVK 1.4.3 pipeline cache and binary-archive caching: affects shader compile time, not steady fps; our route is Mullion, not VKD3D.
4. FEX_X87REDUCEDPRECISION / FEX_TSOENABLED: FEX (arm64) build only, not our Rosetta path.
5. Their x86_64 build is Wine 11.17 under Rosetta, the same class as our CrossOver-27 runner; the arm64 FEX build needs macOS 26.4+ (we run 27.2).
Evidence: DD2 is "verified" only (no fps). Nothing to copy until an A/B shows a gain.
Status: v6.0 arm64 tarball downloaded to /tmp/ms-dl, SHA256 verified OK. Not installed (game live).

- 2026-11-09 07:11 auto-sweep queued from research: STACKED test of ROSETTA_ADVERTISE_AVX=1 (auto-20261109-0711.json; results in SWEEP-*.md)

- 2026-11-09 08:56 auto-sweep queued: STACKED test of MULLION_USE_DEFAULT_METAL_CACHE=1; MULLION_METALFX_SPATIAL_SWAPCHAIN=1 (auto-20261109-085626.json; results in SWEEP-*.md)

- 2026-11-09 09:25 auto-sweep queued: STACKED test of DXMT_METALFX_SPATIAL_SWAPCHAIN=1 (auto-20261109-092524.json; results in SWEEP-*.md)
- also stopped: DD2 left running from a sweep (2h46m), 2 lab probe bottles, Ghidra, llama-cpu (bootout; re-bootstrap on resume).
- 2026-11-09 15:56 user RESUMED everything.

- 2026-11-09 16:14 runner (haiku): did not launch; a sweep run (stack-all-1, 16:03) was live at 16:04, waited for it to end. Sweep result: base avg 20.1 fps min 3.3; stack-all-1 (ROSETTA_ADVERTISE_AVX etc. stacked) avg 19.6 min 1.1, so the stack is not better. Next: bisect the stack (half A/B) via sweep, not a new manual run.

## 2026-11-09 16:20 (Haiku runner, measurement only, no env changes)
- run 300 s, result-20261109-162024.json: title/menu, no clicks, no early exit. fps_avg 57.7 but fps_min 0.4, frame p99 66.7 ms, GPU avg 10.4 ms (the average is suspect: includes load/hitch samples).
- Screenshot shot-20261109-162024-05.png (in-game overlay): FPS 16.8, GPU 38.96 ms, frame 59.5 ms at the title menu. This contradicts the 57.7 average; treat the average as unreliable until the sampler is checked.
- Game stopped after the run; no wine processes left.
- Not perfect: still CPU/submission-bound menu at ~17-30 fps. No gameplay measured (needs New Game + input, A2 above).
CHANGED: none (measurement only; env and Mullion unchanged from v102 default).

## 2026-11-09 16:40 stack split (sweep stack-20261109-5, real run)
- base 20.1 avg fps (min 3.3), WINEMSYNC=1 + D3DM_SUPPORT_DXR=1 stack 19.6, half-a (WINEMSYNC=1) 18.6, half-b (D3DM_SUPPORT_DXR=1) 19.6. All within noise: no gain from either env var. Scene = prologue end, not the 47-49 fps benchmark scene (see SWEEP-20261109-1634.md).
- Dry-run file SWEEP-DRY-20261109-1634.md is replay data, ignore it.
CHANGED: none vs the base env (only the two env-var halves were measured; no backend, DLL or patch change).

## 2026-11-09 17:00 stack sweep stack-20261109-5 (WINEMSYNC=1 + D3DM_SUPPORT_DXR=1, bisect)
- SWEEP-20261109-1656.md, Metal-HUD, 120 s window at the scene, CX_GRAPHICS_BACKEND=dxmt, 0 faults in all arms.
- base 20.8 fps avg (min 2.5, GPU 33.3 ms); half-b DXR 20.4; stack-all 18.8; half-a WINEMSYNC 18.8.
- Result: neither env item beats base. Both REJECTED for this scene. Do not stack them.
- Caveat from the sweep: the scene is the benchmark flow's end, not the open-world run. The 57-69 fps runs (result-20261109-162024/163440) were not explained here; still open.
- CHANGED: none this run (measurement only, no new variant beyond the queued stack).

## 2026-11-09 17:30 runner (haiku): queued MULLION_ATOMIC64_LOCKS size sweep
- Matrix lab/2054970/sweeps/atomic64-locks-20261109.json: base vs 4096 vs 65536 locks (via launchctl setenv, because MULLION_* in Steam launch options is dropped). Dry run ok (SWEEP-DRY-20261109-1729.md).
- Queued with .queue; the local worker runs it when the Mac is away. No game launched by this run.
- CHANGED: none to game files or runner. Only the sweep matrix (new) and this note.
- 2026-11-09 17:38 run 300s: backend d3dmetal, tool notproton-fex-rosetta-41073 (compat-db dx12-rosetta), menu only: fps_avg 71.1, fps_min 0.4, verdict ok. Not gameplay. Mullion/dxmt digest number (25.7) is a different backend.

## 2026-11-09 (lab run review, no new game launch)
- Sweep SWEEP-20261109-1656 (stack-20261109-5) already ran; its .queue file is gone. Verdict: no gain. base 20.8 fps, half-b (D3DM_SUPPORT_DXR=1) 20.4, half-a (WINEMSYNC=1) 18.8, stack-all 18.8.
- WINEMSYNC: the live DD2 process already has WINEMSYNC=1 (knowledge/notproton-overlay.json, DD2 live process note). So the "base" variant also has msync; half-a and stack-all differ only by noise. Noise floor is about 2 fps, so 1-2 fps differences (e.g. METAL4 24.0 vs 23.9) are not signal. Repeats are needed before ranking.
- D3DM_SUPPORT_DXR=1 is a D3DMetal variable; base_launch is CX_GRAPHICS_BACKEND=dxmt, so it does nothing here. Item rejected for the DXMT backend.
- Base fell from 24.0 (sweep 20261109-0251) to 20.8 (1656) with no recorded change. Unexplained; compare run-env-*.txt snapshots before trusting cross-sweep numbers.
- 33.33 GPU ms equals 1/30 s, which looks like a pacing interval, not measured GPU time. Do not use it as a GPU-bound signal until verified.
- Next attempt (not yet run): a non-env stack via game-lab.py run, plus a repeat of base for a noise estimate. Candidates to check: D3DM_ENABLE_METALFX=1 (in the live env, never tested as a variable), CPU-side levers from cpu-20261109.json (not present yet).

## 2026-11-09 17:44 runner (haiku): no launch; queued atomic64 sweep
- Queued lab/2054970/sweeps/atomic64-locks-20261109.json (base, 4096, 65536 locks). Dry run ok. stack-20261109-2 is queued too; the local worker runs them one at a time when the Mac is away.
- No game launched this run (a sweep is already queued and would collide). Still open: 57-69 fps runs unexplained; no open-world gameplay measurement; no benchmark comparison yet.
- CHANGED: queue file only (atomic64-locks-20261109.json.queue). No game, runner, or settings changes.

## 2026-11-09 run 20261109-174549 (lab task, headless)
- Env: MULLION_D3D12_METAL4=0 MULLION_PIPELINE_ARCHIVE=0, 300 s. Stage: main menu (not gameplay). fps_avg 33.5, fps_min 0.4, p99 66.8 ms. Prior run 20261109-173229 (same menu) fps_avg 71.1. Not an improvement; Metal4-off looks worse on the menu, to be confirmed by a repeat.

## 2026-11-09 runner (lab task, no launch): two sweeps already queued
- No game launched. sweeps/atomic64-locks-20261109.json.queue and sweeps/stack-20261109-2.json.queue are both waiting; a run now would collide with them. can-run was ok, no Wine processes running, no PAUSE files.
- Web check: CodeWeavers' D3DMetal 2.0 post (2024-09-25) lists Dragon's Dogma 2 as compatible on Apple silicon, with no fps numbers. No Mac fps benchmark for DD2 found yet. Sources: https://codeweavers.com/blog/mjohnson/2024/9/25/but-wait-theres-more-preview-wine-917-d3dmetal-20-now-available , https://www.carette.xyz/posts/deep_dive_into_crossover/
- CHANGED: none (note only).

## 2026-11-09 17:55 runner (haiku): no launch this run
- Two queued sweeps still waiting (stack-20261109-2.json.queue and any atomic64 queue); a launch now would collide with them. can-run was ok, no Wine processes, no PAUSE files.
- Open: 57-71 fps menu runs unexplained (base 24 vs 20.8 unexplained); DXMT not yet a full-stack gameplay measurement; no benchmark comparison yet.
- CHANGED: none (note only). Next: let the queued sweeps finish, then compare run-env snapshots before a new stack.
2026-11-09 18:06 measurement run 300s: menu only (load screen), fps_avg 51.7 fps_min 0.4 p99 66.7 ms; 6 in-game clicks deferred (user present); pinned tool blocks env stacks (notproton-mullion-rosetta-41073). No gameplay yet.
- 2026-11-09 18:18 baseline re-run (no new fix, same stack as 11-09): menu avg 57.8 fps over 300 s (run result-*.json); menu only, not gameplay. Earlier 20-27 fps figures were from other settings/runs; treat 57.8 as unconfirmed until repeated.
## 2026-11-09 18:2x runner (haiku): no launch, queue waiting
- can-run ok, no Wine game process, no PAUSE files. Pending: sweeps/stack-20261109-2.json.queue (0 B) and sweeps/umax-20261109.json.queue (0 B). A `run` now would collide with them, so none launched.
- Still open: 51-58 fps menu runs vs 20.8 sweep base (unexplained); no gameplay measurement; no benchmark comparison yet.
- Next once the queue drains: compare run-env snapshots, then one gameplay run via gclick/gkey, then a benchmark-matched comparison.
- CHANGED: none (note only).

## 2026-11-09 18:22 runner (haiku): no launch, sweeps queued
- can-run ok, no Wine game process, no PAUSE files.
- Pending sweep queues: sweeps/stack-20261109-2.json.queue and sweeps/umax-20261109.json.queue. A direct run now would collide with them (one GPU, fps not comparable).
- No change made. Next: let the queued sweeps finish, then one gameplay run (gclick/gkey) and a benchmark-matched comparison.
- CHANGED: none (note only).

## 2026-11-09 18:23 runner (haiku): no launch, sweep queues waiting
- can-run ok, no Wine game process running. Pending queues: sweeps/atomic64-locks-20261109.json, stack-20261109-2.json, umax-20261109.json (.queue, 0 B). A direct run now would collide with them and make fps non-comparable.
- No change made. Next: let the queued sweeps drain, then one gameplay run (gclick/gkey) and a benchmark-matched comparison.
- CHANGED: none (note only).

## 2026-11-09 18:30 runner (haiku): launch deferred, sweeps still queued
- can-run ok, no Wine process running. Two sweep queues still pending: sweeps/stack-20261109-2.json.queue and sweeps/umax-20261109.json.queue.
- Latest sweep outputs (16:34-17:19) only measured the START GAME menu (fps_min 0.2-0.5, OCR confirms menu), so none is a gameplay measurement. The stack-all fps_avg 58.5 is not comparable: min 0.5 means the average mixes in menu frames.
- Not launched: a direct run would collide with the queued sweeps (one GPU, fps not comparable).
- Next: after the queues drain, one gameplay run with gkey/gclick past the menu (see ingame-keys/ingame-clicks), then a benchmark-matched comparison.
- CHANGED: none (note only).

## 2026-11-09 19:xx runner (sonnet-tier lab task): no launch, queues still pending
- can-run ok, no Wine game process, no PAUSE files. Pending queues: sweeps/atomic64-locks-20261109, stack-20261109-2, umax-20261109 (.queue). local-worker starts sweeps only when no lab-named task is in running/, so they drain after this task exits. A direct run now would collide with them.
- Web check, no new fix found: CodeWeavers D3DMetal 2.0 post lists DD2 as supported on Apple silicon, no fps numbers (https://codeweavers.com/blog/mjohnson/2024/9/25/but-wait-theres-more-preview-wine-917-d3dmetal-20-now-available). No DD2 Mac fps benchmark found (https://www.applegamingwiki.com/wiki/Dragon%27s_Dogma:_Dark_Arisen is an older game). "Unsupported graphics card" / AtomicInt64OnDescriptorHeapResourceSupported: no confirmed Wine/Proton workaround (https://steamcommunity.com/app/2054970/discussions/0/4289187252719307834, https://www.protondb.com/users/217390895).
- Open: 51-58 fps menu runs vs 20.8 sweep base still unexplained; no gameplay measurement; no benchmark comparison yet.
- CHANGED: none (note only).

## 2026-11-09 ~18:30 lab run (haiku, 20261109-1829): no launch, queues still pending
- can-run ok, no Wine game process. Three sweep .queue files still waiting (atomic64-locks, stack-20261109-2, umax-20261109).
- A direct run now would collide with them: one GPU, fps not comparable, and the sweeps measure only the start menu.
- No gameplay measurement and no benchmark-matched comparison yet. Remaining blocker: "Unsupported graphics card" / AtomicInt64OnDescriptorHeapResourceSupported (game-side check).
- Next: after the queues drain, one gameplay run with gkey/gclick past the menu, then compare against a benchmark at matching settings.
- CHANGED: none (note only).

## 2026-11-09 18:30 runner (haiku task lab-2054970): no launch
- can-run = ok, but three sweeps are queued and not yet run (stack-20261109-2, atomic64-locks-20261109, umax-20261109). A manual `run` now would mix measurements with them. Waited for the queue instead.
- Open: scene is ~20 fps avg vs the 47-49 fps benchmark scene; cause not isolated. Untried: Fullscreen vs Windowed, Steam shader pre-caching, REFramework Visibility Buffer (needs a click run).
- CHANGED: none (no launch, no code or config edit).

- 2026-11-09 18:35 auto-sweep queued: STACKED test of DXMT_METALFX=1; DXMT_SHADER_CACHE=1 (auto-20261109-183533.json; results in SWEEP-*.md)

- 2026-11-09 18:49: menu-only run (no env change). Research: CrossOver 25 lists DD2 as supported on Apple Silicon; no Mac fps numbers found. PC refs (not Mac): RX 7600 ~77.5 fps High 1080p (Notebookcheck), ~56 Ultra 1080p (CheckFPS est.). Sources: https://www.notebookcheck.com/Dragon-s-Dogma-2-im-Test-Laptop-und-Desktop-Benchmarks.817563.0.html ; https://checkfps.io/en/fps-calculator/dragons-dogma-2/rx-7600 ; https://betanews.com/2025/03/11/crossover-25-makes-gaming-on-macos-and-linux-even-better-could-it-help-gamers-ditch-windows-11/
## 2026-11-09 18:57 runner (haiku task lab-2054970): menu run
- `game-lab.py run 2054970 300` (no env change, no sweep queued by me). Result: fps_avg 59.1, stage = menu (Load/New Game), not gameplay. Compat: dx12-rosetta, d3dmetal, tool notproton-mullion-rosetta-41073. Game stopped after run.
- The "Unsupported graphics card" blocker is not re-checked by this run. Still open: gameplay fps vs 47-49 fps benchmark scene (earlier ~20 fps).
- Four sweep .queue files (atomic64-locks, auto-20261109-183533, stack-20261109-2, umax-20261109) were still waiting since 17:40-18:35 and were not drained; this run overlapped their window.
- CHANGED: none (measurement run only).

## 2026-11-09 19:05 runner (sonnet task lab-2054970): no launch, yielding to sweeps
- can-run ok, no game running. Four sweeps still queued (atomic64-locks, auto-20261109-183533, stack-20261109-2, umax-20261109); they only start when no lab task is in running/, and lab tasks keep re-queuing, so they never drain. This task exits immediately to give the worker a window. Next lab task should wait/skip until SWEEP-*.md exist, then do one gameplay run (gkey/gclick past menu) at benchmark settings.
- CHANGED: none (note only).

- 2026-11-09 19:07 auto-sweep queued: STACKED test of MULLION_D3D12_GPU_ERRORS=1; D3DM_MTL4=0; ROSETTA_ADVERTISE_AVX=1) (auto-20261109-190722.json; results in SWEEP-*.md)
## 2026-11-09 19:12 runner (sonnet task lab-2054970): no launch, yielding to 5 queued sweeps
- can-run ok, no Wine game. Queued: atomic64-locks, auto-20261109-183533, auto-20261109-190722, stack-20261109-2, umax-20261109 (last SWEEP result 17:25). Sweeps only start when no lab task is in running/; lab tasks re-queue every few minutes and keep blocking them. Exiting without LAB_CONTINUE so the worker gets a window. Needs code fix: runner should hold lab re-queue while *.json.queue exist.
- CHANGED: none (note only).

## 2026-11-09 19:30 runner (sonnet task lab-2054970): no launch; runner fix so the 5 queued sweeps can run
- Root cause of the 2 h starvation: runner re-queued the lab task every pass and sweeps only start when no lab task is running/lane-G busy. Fix: runner.py no longer re-queues the lab test task while lab/*/sweeps/*.json.queue exist (backup runner.py.bak-sweephold, test runner-lab-requeue-holds-for-sweeps). Sweeps (atomic64-locks, auto-183533, auto-190722, stack-2, umax) run next; read SWEEP-*.md afterwards, then one gameplay run.
- CHANGED: none for the game (runner scheduling only).

## Deep dive 2026-11-09 19:40 (Opus): root cause of the "CPU-bound" frame = 14 CPU<->GPU syncs per frame in Mullion
- Fast vs slow results explained: fps_avg ~51-71 runs end on the save-slot menu (OCR "Select Saved Data to Load", a
  2D menu), ~25-33 runs end on the 3D title ("START GAME"). Different screens, not different builds. Compare only the
  same stage (sweeps rank_stage title/scene).
- E1 DONE: parsed /tmp/dd2diag/mullion-61681.diag (1.2 GB, 05:07 v102 run) with ~/src/mullion-main/tools/mullion-diag
  (it exists in the Mullion tree, not in claude-queue/tools) + own scripts (lab/2054970/bench/dd2{spans,unix,gpu,first}.py).
  Report: lab/2054970/E1-diag-report-20261109.txt. Title frames 8000-8500 (profiled, 61.7 ms/frame):
  - presenting thread waits on a fence 58.5 ms/frame; submit threads 656/620 spend 42 + 37 ms/frame in ExecuteCommandLists.
  - MTL4CommandBuffer_waitUntilCompleted 56 calls/frame (78.8 ms summed) vs 38.6 command buffers/frame; encode CPU only
    ~12.5 ms/frame (encodeCommands). GPU busy (union of command buffer GPU spans) only 38.2 ms of 61.7 = 62%.
  - 14 command buffers per frame end with Mullion's "indirect resolver"; the next one starts with an INDIRECT lock-atomic
    pipeline (054f6c09 + 6 others, x2 per frame). Cause in source: d3d12_command_queue.cpp, Execute: an indirect
    ComputeParts pass calls settle() = end the command buffer and CPU-wait for the GPU to finish, so the CPU can read the
    ExecuteIndirect group count and split the dispatch into parts. 14 full drains per frame: GPU idles while the CPU
    waits, CPU idles while the GPU drains. That is the "frame = CPU + GPU" pattern (40 = ~19 + ~21 ms), NOT app CPU cost.
  - The report's "gpu 81.9%" verdict and GPU-by-pass tables are wrong: Clear passes carry bogus timestamps
    (399,088,473 ms). Use cmdbuf GPU spans (dd2gpu.py) until mullion-diag drops such passes.
- FIX F1 (Mullion v103-lab, installed in the DD2 Mullion runner): the indirect resolver writes a lock pipeline's parts
  straight into the indirect command buffer (MSL compute_command set_stage_in_region + concurrent_dispatch_threadgroups +
  set_barrier, up to MULLION_D3D12_GPU_PARTS=8 slabs of <= groups_at_once groups along the longest axis), so no CPU
  wait. Only where parts are already large (groups_at_once x threads >= MULLION_D3D12_GPU_PARTS_MIN_THREADS, default
  262144); smaller budgets keep the old CPU split (forced GPU split with tiny parts hung the atomic64_parts test: GPU
  watchdog "Impacting Interactivity"). MULLION_D3D12_GPU_PARTS=0 = old behaviour.
  Files: d3d12_command_list.cpp (ExecuteIndirect), d3d12_command_allocator.{hpp,cpp}, d3d12_command_signature.cpp
  (resolver MSL); diff lab/2054970/mullion-local-gpuparts-20261109.diff, whole tree mullion-local-all-20261109-v103.diff.
  Backup of the runner before: ~/claude-queue/backups/mullion-runner-pre-gpuparts-20261109 (copy x86_64-windows/*.dll
  back into .../crossover-27.0.0.41073-mullion/CrossOver/lib/dxmt/x86_64-windows to undo).
  Tests (lab bottle mullion-scratch, run-bench.sh): d3d12_atomic64_parts (patched to skip its CPU-encoder part probe for
  GPU-split indirect modes) passes default / LOCK_THREADS_AT_ONCE=1048576 / forced GPU split (MIN_THREADS=0, PARTS=64);
  d3d12_atomic64, _pixels, _forms, d3d12_visibility pass.
- In-game A/B: sweeps/gpuparts-20261109.json (on / off / on-2, title scene, 120 s window). Result below.

## Ranked approaches (2026-11-09 19:50, supersedes the 00:50 table)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| F1 (RUNNING) | Removing the 14 CPU settles/frame lets CPU and GPU overlap: title frame -> ~max(CPU, GPU) ~= 21-25 ms | Mullion v103-lab GPU parts (default on); A/B vs MULLION_D3D12_GPU_PARTS=0 | sweep gpuparts-20261109: title fps, GPU ms, p99, faults |
| F2 | What still serializes after F1 | re-profile 480 s (launchctl setenv MULLION_DIAG profile; MULLION_DIAG_PATH /tmp/dd2diag2; unset after), run bench/dd2first.py + dd2gpu.py: count cmdbufs ending in "indirect resolver", GPU busy %, waitUntilCompleted/frame | GPU busy % -> >90% means GPU-bound again |
| F3 | Other settle() sources (ResolveQueryData to custom heaps, tile mappings) | grep the F2 profile for cmdbufs ending before ResolveTimestamps / tile-mapping passes; same GPU-side idea if present | settles/frame |
| F4 | GPU work itself (once GPU-bound again): top pipelines by cmdbuf GPU time | fix mullion-diag pass times (drop passes longer than their command buffer), then rank pipelines; retry MULLION_ATOMIC64_UMAX=hibit (bench 6.3 -> 4.3 ms) | GPU ms/frame |
| D2 | Big parts + GPU parts safe long-term | 3 runs of 1500 s incl. gameplay; grep Mullion log for "gave up waiting" / DEVICE_REMOVED / Impacting Interactivity | 0 device removals |
| A2 | Gameplay fps at ComputerBase settings (1080p max, FSR Q, RT off) | New Game on an empty slot + verified input | avg fps vs 47-49 |
| (low) | queued env sweeps (atomic64-locks, stack-2, umax, auto-*) | all prior env A/Bs were within the ~2 fps noise; run them only after F1/F2 | - |

- 2026-11-09 20:33 auto-sweep queued: STACKED test of DXMT_METALFX=1) (auto-20261109-203349.json; results in SWEEP-*.md)

## Deep dive 2026-11-10 01:00 (Opus): F1 works but fps is bound elsewhere; A2 was blocked by our own guard
- Housekeeping: the F2 profile run (20:56) had been left running 4 h (game-lab.py died with the deep session; the reaper
  skipped it because the deep task file stayed in running/). It stalled at 21:38 (HUD stopped). Killed. MULLION_DIAG=profile
  was still set session-wide (launchctl) -> unset. Fix: runner.py reap_stale_lab_wine: a lab/deep task file only protects a
  game < 60 min old; older needs a live `game-lab.py run <id>` (backup runner.good.py).
- F2 analysis (bench/dd2multi.py, dd2grow.py, /tmp/dd2unix2.py on /tmp/dd2diag2/mullion-19002.diag, 68484 frames):
  - F1 works: command buffers ending in the indirect resolver 14/frame (E1) -> 0.00 in every window; q1 cmdbufs/frame
    30 -> 11-16; GPU busy (cmdbuf union) 62% -> 69-84%.
  - GPU ms/frame rose 20 -> 39 over the 42 min run: different pipelines appear late (ec60359e, b03488cc, 7f507f87...),
    pipeline 7432aeb8 stays 1.69 ms -> scene/workload change, NOT thermal throttling or a leak.
  - Profile mode itself forces waitUntilCompleted on every command buffer (d3d12_command_queue.cpp:875
    `profile_ || inflight.settles`), so the profile's wait counts (20.6/frame) are an artifact; wall times under profile
    are not comparable to unprofiled runs.
  - Pass GPU time sums to 14.7 ms/frame vs 21.1 ms cmdbuf busy: ~30% of GPU busy is between passes (130-195 encoders
    per frame). Profiled only; candidate for F4.
- Mullion already encodes ExecuteCommandLists on its own queue threads (Hold(work)); 656/620 are queue threads, so
  "Mullion encode on the game thread" is ruled out.
- G1 DONE (SWEEP-20261110-0114, title, 120 s, A/B/A/B): DD2 config.ini UseComputeQueuePairing Enable 25.4 / 25.7 fps,
  Disable 25.4 / 25.3 (GPU 21.9-22.1 ms). No effect. Hypothesis was: Mullion Wait() holds a queue thread until the
  other queue's Signal is committed. Reverted to Enable.
- Unprofiled title frame (HUD, notproton-wine-20261110-012233.log): present median 38.4 ms, GPU 21.9 ms, histogram
  centred 36-42 ms (not VSync quantized). ~16.5 ms of each frame is not GPU work and none of F1/G1/env A/Bs moved it:
  the frame chain is CPU(game, Rosetta) + GPU in series. The title scene cannot show gameplay cost -> A2 is the priority.
- WHY A2 NEVER RAN: tools/sweep.py FORBID (player | lv 26 | overwrit) matches DD2's slot list (it always shows the user's
  slot 1 "Player Lv. 26") and the "No saved data found. This will overwrite the current slot" dialog, so every New Game
  flow aborted by design. Fixed: per-step safe_if (click allowed only when its proof is on screen: an "Empty" box for
  the pick, "No saved data found" for Yes), click_text (click the OCR box itself, never a fixed point), unless, wait (not
  abort) when no click is due, retry when gclick did not make the click. New flow sweep-flow-newgame.json, matrix
  sweeps/newgame-20261110.json. User save hashes before: save-hashes-before-a2-20261110.txt.
- Second bug found on the way: game-lab.py idle_seconds() excused only the LATEST synthetic click window; a new click
  request overwrote it and the previous lab click then read as "user present" -> the next click was deferred 2 min
  (this run: "live: user present" x10; explains the old "every click needs two presses" notes). Fixed.
- New engine knobs in DD2's own config.ini (game-permitted, reversible; bench/ddcfg.sh KEY VALUE): ParallelBuildProcessorCount=8,
  RenderWorkerThreadPriorityAboveNormal=Disable, UsingIndepentRenderWorker=Enable, ParallelBuildCommandList=Enable,
  ForceMeshShader=Disable. The game keeps edited values when it rewrites the file (checked 01:24).

## Ranked approaches (2026-11-10 02:05, supersedes the 2026-11-09 19:50 table)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| A2 (RUNNING) | Gameplay fps is the target; title tuning stopped predicting anything | sweep.py 2054970 sweeps/newgame-20261110.json (New Game on Empty slot -> creator), then gclick through the creator (preset prisoner) to the prologue; read Options (record current preset vs ComputerBase 1080p max, FSR Q, RT off) | prologue/open-world fps, GPU ms; user save hashes unchanged |
| G3 | The ~16.5 ms non-GPU part is the game's CPU frame under Rosetta (main thread ~77%): engine thread knobs change it | config.ini A/B: RenderWorkerThreadPriorityAboveNormal=Enable; ParallelBuildProcessorCount 8 vs 6 vs 10 (M1 Max 8P+2E) | title AND gameplay fps, p99 |
| G4 | Rosetta CPU cost: AVX advertising / TSO | ROSETTA_ADVERTISE_AVX on vs off at the gameplay scene (it is on now; never A/B'd in gameplay) | gameplay fps |
| F4 | ~30% of GPU busy sits between passes (130-195 encoders/frame) | count barriers/encoders per frame by type in a short profile; try merging consecutive compute encoders (Mullion stitch-passes PR #164 covers some) | pass-gap ms/frame |
| D2 | Long runs are stable | 3 x 1500 s unprofiled incl. gameplay; check HUD continuity (the profiled F2 run stalled at 42 min) | 0 stalls, 0 device removals |
| (low) | queued env sweeps (atomic64-locks, umax, auto-*) | all earlier A/Bs were inside the 2 fps noise | - |

- 2026-11-10 02:07 auto-sweep queued: STACKED test of MULLION_AIRCONV_SKIP=custom-border (auto-20261110-020750.json; results in SWEEP-*.md)

## 2026-11-10 research-findings stack (GAME-RESEARCH items 1-12)
- Applicable and tested: item 7 (MULLION_D3D12_METAL4=1) as matrix sweeps/stack-20261110-applicable.json (queued; base vs explicit on). Result: pending the SWEEP-*.md.
- Not applicable to the dxmt+Mullion lane (no code path, not tested): 1, 8, 9, 10, 11, 12 (METALSHARP_*, MVK_*). 1 and 8 conflict with each other.
- Dropped for fairness: 5, 6 (MetalFX/DLSS changes the image and resolution; not the benchmark settings).
- Diagnostics only, not an fps candidate: 2, 3, 4 (MULLION_DIAG, MULLION_FLIGHT, workflow).

- 2026-11-10 combined stack: stack-20261110-applicable.json replaced by stack-20261110-combo.json (base, stack-all [METAL4=0 + WINEMSYNC=1], half-A METAL4=0, half-B WINEMSYNC=1). Old one had METAL4=1 (= default), so it tested nothing; its queue marker renamed .superseded. Items 1 and 2 are the only env items that survive the lane rules. Result pending the sweep run.

## 2026-11-10 03:59 MetalSharp-Wine v6.0 arm64 A/B (not run: sweeps pending)
- Tarball SHA256 OK; extracted to a fresh dir (/tmp/ms-run-1794301167, 3.7 GB): bin/ lib/ libexec/ share/ present. Runtime only, no MetalSharp.app used.
- A/B NOT run. Nine sweep .queue files are pending (oldest 2026-11-09 17:40: stack-20261109-2, umax-20261109, atomic64-locks-20261109, auto-20261109-*, auto-20261110-020750, stack-20261110-combo, newgame-20261110). Rule: never run while any is pending. can-run = ok, no Wine running.
- Next: when the queue drains, run 3x each runner via game-lab.py run (same scene, local AI off), record avg/min fps and GPU ms, keep the faster, update knowledge/notproton-overlay.json and the update-survival recipe.
- Note: the zip checksum in SHA256SUMS fails only because the zip was not downloaded (arm64 tarball is OK).

- 2026-11-10 05:55 auto-sweep queued: STACKED test of ROSETTA_ADVERTISE_AVX=off (auto-20261110-055508.json; results in SWEEP-*.md)

- 2026-11-10 09:29 auto-sweep queued: STACKED test of DXMT_ENABLE_NVEXT=0 (auto-20261110-092909.json; results in SWEEP-*.md)

- 2026-11-10 09:58 auto-sweep queued: STACKED test of ROSETTA_ADVERTISE_AVX=0 (auto-20261110-095821.json; results in SWEEP-*.md)

- 2026-11-10 10:07 sweep-close: MULLION_D3D12_THREADS_AT_ONCE=1048576 looked better (25.0 vs base 18.4 fps); confirm sweep queued (confirm-mullion-d3d12-threads-at-once-1048576.json, order x/base/x/base)

- 2026-11-10 10:07 sweep-close: ROSETTA_ADVERTISE_AVX=off looked better (23.2 vs base 20.8 fps); confirm sweep queued (confirm-rosetta-advertise-avx-off.json, order x/base/x/base)

## 2026-11-10 run check (headless lab task)
- can-run = ok, no Wine process running, no pending sweep .queue markers.
- Latest sweeps (0825, 0851, 0930, 0958) are all inside the ~1-2 fps noise of base (~23-24 fps avg, 120 s window, prologue-type scene, not the 47-49 fps benchmark target). Env-only stacks (METAL4=0 + METAL3_EVENT_WAIT=0, WINEMSYNC=1, DXMT_ENABLE_NVEXT=0, MULLION_ATOMIC64_UMAX=hibit) do not move fps.
- No new game launch this run: nothing new to test that the sweep queue does not already cover, and an unplanned run would collide with the sweep lane.
- Open: confirm sweeps for MULLION_D3D12_THREADS_AT_ONCE=1048576 and ROSETTA_ADVERTISE_AVX=off (queued by sweep-close 10:07) have no SWEEP result yet in this dir; check them first next run.

## Deep dive 2026-11-10 12:37- (Opus): gameplay path unblocked; first 3D in-game scene is GPU-bound
- Why A2 never measured (four bugs in our own automation, all fixed in tools/sweep.py, selftest + tests.list lines):
  1. Flow waited forever when a `times: 2` step's FIRST press already moved the screen on (run 07:29 sat 10 min at
     'newgame' over the slot list). Fix: Flow._landed(): the next step's screen showing = the press landed, advance.
  2. A dead sweep (pid 87394, 09:58) left lab/2054970/.sweep.lock; every sweep refused for 3 h ("another sweep holds the
     lab slot"). Fix: the lock only counts while its pid is alive (_pid_alive).
  3. Presses that did not land were never retried (slot list swallowed 2 presses at 13:10; 2 more by hand worked:
     1st press highlights the Empty box, 2nd confirms). Fix: Flow._rearm(): a step whose screen still shows 40 s after
     its presses gets up to 2 more rounds, armed BEFORE the FORBID guard so the safe_if proof still gates the re-press.
  4. Missing screen: DD2 shows a Game Mode picker (Casual / Normal / Hard) between the overwrite Yes and "Normal mode?";
     run 1 passed it only because its 2nd Yes press happened to land on the Normal card. Added step 'mode'
     (click_text ^normal$). Also 'tip' -> 'lineup' (a step keyed only by "unless") now counts as landed.
  Plus: tests/run-all.sh decided "lab game running" once at suite start, so suites started at 12:39/12:45 ran
  key-post-test.sh (keyprobe window + posted keys) DURING the 12:47 DD2 run: focus stolen, HID idle reset, clicks
  deferred as "user present". Now checked before each input-posting test (backup run-all.sh.bak-livecheck-20261110).
  scene_timeout 900 -> 1300 s in sweeps/newgame-20261110.json (the creator loads ~5 min after "Normal mode?").
- User saves untouched: md5 of win64_save/* identical to 01:16 (save-hashes-before-a2-20261110-1250.txt).
- FIRST IN-GAME 3D MEASUREMENT (creator prisoner lineup, 1080p, current in-game preset, HUD): 27.2 fps, GPU 36.8 ms,
  frame interval 36.7 ms = GPU-bound (shots 13:03, 13:40). Title/menus: 33 fps, GPU 14.6-15.3 ms, interval 30 ms
  (CPU/pacing-bound). So in a real scene the GPU work itself is the wall; env/CPU-side tuning cannot reach 47-49 fps.
- Upstream: Mullion main has 30 commits since our tree (2026-11-05 -> 11-10); none is a performance change for this
  case (PR #167 is a Metal 4 validation workaround, count-buffer indirect draws unchanged; src: github.com/dttdrv/mullion/pull/167).

## Ranked approaches (2026-11-10 13:50, supersedes the 02:05 table)
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| A2 (RUNNING) | Gameplay fps at the benchmark's settings | sweeps/newgame-20261110.json with the fixed flow; then read Options and set ComputerBase's settings (1080p, max preset, FSR Q, RT off) if they differ | prologue fps, GPU ms vs 47-49 |
| H2 (QUEUED next) | In a GPU-bound scene the 64-bit atomic emulation is the GPU cost (or is not) | sweeps/atomics-gameplay-20261110.json: base / MULLION_ATOMIC64_UMAX=racy (TEST ONLY, no lock = upper bound) / base-2 / hibit, 180 s each in the creator scene | GPU ms: racy << base -> atomics are the cost -> make hibit the default or write a cheaper exact scheme; racy ~= base -> go to H3 |
| H3 | Specific pipelines dominate GPU time in gameplay | one 480 s MULLION_DIAG=profile run ending in the creator/prologue; rank pipelines by GPU ms with bench/dd2gpu.py (cmdbuf spans; pass times are bogus for Clear passes) | top 5 pipelines, % of frame |
| H4 | DXIL->AIR codegen of the top pipelines is slow (bindless indirection, wave ops, i64 emulation outside atomics) | dump AIR/MSL of the top pipelines (Mullion shader dump), compare instruction count vs the DXIL; fix the converter for the worst pattern | GPU ms of that pipeline |
| F4 | ~30% of GPU busy between passes (130-195 encoders/frame) | count encoders/barriers per frame; merge consecutive compute encoders | pass-gap ms/frame |
| (low) | env-only A/Bs | every one so far inside the ~2 fps noise | - |

- 2026-11-10 14:03 auto-sweep queued: STACKED test of MULLION_AIRCONV_SKIP=cbuffer-bounds; MVK_CONFIG_FAST_MATH_ENABLED=1; MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=0; MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=1; MVK_CONFIG_SHOULD_MAXIMIZE_CONCURRENT_COMPILATION=1 (auto-20261110-140323.json; results in SWEEP-*.md)

- 2026-11-10 16:33 auto-sweep queued: STACKED test of DXMT_ENABLE_NVEXT=1) (auto-20261110-163319.json; results in SWEEP-*.md)

- 2026-11-10 18:00 M1 (mods, REFramework v1.5.9.1 dinput8): WITH loader: loads (re2_framework_log.txt) but hangs at "IntegrityCheckBypass: Scanning DD2", black window, 0 frames/300 s. WITHOUT (restored, same launch opts ROSETTA_ADVERTISE_AVX=0 CX_GRAPHICS_BACKEND, no in-game setting changes): 29.8 fps avg, min 0.2, p99 67.4 ms, GPU 17.8 ms. Loader removed afterwards. Next: add openvr_api.dll+openxr_loader.dll (REF#1045), nightly build. (src: https://github.com/praydog/REFramework/issues/1045)

- 2026-11-10 18:20 auto-sweep queued: STACKED test of FEX_SERVERSOCKETPATH=/tmp/wine-chroot.FEXServer.Socket (auto-20261110-182005.json; results in SWEEP-*.md)

## 2026-11-10 20:00 Mullion ac4b287 build (system lane, no run)
- Lab patches re-applied on upstream ac4b287 (AIRCONV_VERSION 103), x86_64 built into NEW runner crossover-27.0.0.41073-mullion-ac4b287 + tool notproton-mullion-ac4b287-rosetta-41073; DD2 stays pinned on the old tool. A/B task: tasks/20261110-2000-lab-2054970-mullion-ac4b287-ab.md (switch lab/2054970/TOOL; sweep.py cannot switch the tool). Details: knowledge/mullion-main-ac4b287-nov10.md.
CHANGED: no game behaviour (new runner dir + tool entry only).
- 2026-11-10 21:25 queued sweeps/stack-20261110-combo.json (never ran; SWEEP-20261110-2045 failed at 'lineup' stage, creator-walk flow stalls: check flow if it fails again). Mullion ac4b287 A/B stays queued as a separate task.

## 2026-11-10 21:30 headless check
- can-run ok, no game running. stack-20261110-combo.json.queue (21:22) is waiting for the worker lane; Mullion ac4b287 A/B task also queued. No launch now to avoid colliding with the sweep. Next: read SWEEP result for combo; if creator-walk flow stalls at lineup again, debug Flow (F Close unless list).
CHANGED: nothing (waiting on queued sweep).

- 2026-11-10 22:45 A/B Mullion 78509d7 vs ac4b287: no meaningful gain.
A/B Mullion 78509d7 (A, tool notproton-mullion-rosetta-41073) vs ac4b287 (B, tool notproton-mullion-ac4b287-rosetta-41073), menu scene (sweep-flow-menu, 120 s window, Metal HUD), 2026-11-10 21:27-22:42:
| run | tool | fps avg | min | p99 ms | GPU ms | faults |
|--|--|--|--|--|--|--|
| A1 | A | 24.3 | 0.2 | 56.9 | 21.62 | 0 |
| B0 (warmup, 2nd try; 1st try timed out in 'Compiling shaders' at 600 s) | B | 24.9 | 1.1 | 57.8 | 22.14 | 0 |
| B1 | B | 25.0 | 2.8 | 53.4 | 21.7 | 0 |
| A2 (1st try stuck in shader compile; 2nd try timed) | A | 25.2 | 3.8 | 52.0 | 22.38 | 0 |
| B2 | B | 25.1 | 4.4 | 50.4 | 21.21 | 0 |
| B+MULLION_PIPELINE_ARCHIVE=1 | B | FAILED: stalled in 'Compiling shaders' ~4 min, sweep aborted it (no scene reached) | | | | |
Result: A ~24.8 (24.3-25.2) vs B ~25.05 (25.0-25.1): +1%, inside noise (<5% rule) -> NOT adopted; TOOL restored to notproton-mullion-rosetta-41073. B is not worse (no faults, p99/GPU ms marginally lower). Each tool switch triggers a game 'Compiling shaders' pass (first try times out at 600 s; give scene_timeout >=1500). Archive=1 still stalls in shader compile (unchanged from the old hang; not retried longer). Matrices: lab/2054970/sweeps/ab-ac4b287-{menu,warm,archive}.json. Rollback: not needed.

- 2026-11-10 22:54 auto-sweep queued: STACKED test of MVK_CONFIG_USE_METAL_PRIVATE_API=1 (auto-20261110-225449.json; results in SWEEP-*.md)

- 2026-11-10 23:22 local-worker auto-queued priority matrix sweeps/atomics-gameplay-20261110.json (written but never queued or run).

- 2026-11-11 01:12 sweep-close: MULLION_D3D12_METAL3_EVENT_WAIT=0 looked better (32.8 vs base 20.3 fps); confirm sweep queued (confirm-mullion-d3d12-metal3-event-wait-0.json, order x/base/x/base)

- 2026-11-11 01:12 sweep-close: MULLION_D3D12_METAL4=0 looked better (32.8 vs base 20.3 fps); confirm sweep queued (confirm-mullion-d3d12-metal4-0.json, order x/base/x/base)

- 2026-11-11 01:12 sweep-close: WINEMSYNC=1 looked better (32.8 vs base 20.3 fps); confirm sweep queued (confirm-winemsync-1.json, order x/base/x/base)

- 2026-11-11 05:29 auto-sweep queued: STACKED test of MVK_CONFIG_USE_METAL_ARGUMENT_BUFFERS=1; MVK_CONFIG_FAST_MATH_ENABLED=2 (auto-20261111-052912.json; results in SWEEP-*.md)

- 2026-11-11 06:59 auto-sweep queued: STACKED test of DXMT_SHADER_CACHE=0; DXVK_STATE_CACHE=1; DXVK_FRAME_RATE=N; DXVK_CONFIG_FILE=/path/to/dxvk.conf (auto-20261111-065943.json; results in SWEEP-*.md)

## 2026-11-11 semaphore leak (task: stop lab leaking POSIX semaphores)
- Steps 1/3 (leak measurement per run, overlay-off A/B) NOT done: a lab DD2 run was in progress, so no Wine/Steam changes were made. `semclean probe 2000` read 2000 free (probe caps at N) before that run.
- Step 2 done: game-lab.py stop_game now sends TERM, polls up to 25 s (game) / 20 s (wine servers) and only then SIGKILLs (backup tools/game-lab.py.bak-semgraceful). sweep.py/steam_quit still SIGKILL steam_osx after TERM; sweep.py:362 only on failed Steam start.
- New tools/steam-overlay.py off|on <appid> [--dry]: sets OverlayAppEnable in localconfig.vdf (refuses while Steam runs, .bak-overlay backup). Dry-run on DD2 only. NEXT: before the next DD2 sweep, quit Steam, run `steam-overlay.py off 2054970`, probe semaphores before/after a run and compare fps base vs overlay-off; keep in notproton-overlay.json only if fps not worse.

- 2026-11-11 16:00 generic DD2 task: can-run ok, no game running; latest sweeps (diagstack 24.1 base vs 23.8 diag; auto-0728 24.2 base, no env gain) add nothing new. No launch: tasks 20261111-1000..1003 (KosmicKrisp, FSR3, native shaders, closeout) own the next runs.
CHANGED: nothing.
- 2026-11-11 10:03 generic DD2 task: can-run ok; no launch, tasks 20261111-1000..1003 (KosmicKrisp, FSR3, native shaders, closeout) are still queued and own the next runs.
CHANGED: nothing.
- 2026-11-11 10:04 generic DD2 task: can-run ok; no launch, tasks 20261111-1000..1003 still queued and own the next runs.
CHANGED: nothing.
- 2026-11-11 10:05 generic DD2 task: can-run ok; no launch, tasks 20261111-1000..1003 still queued and own the next runs.
CHANGED: nothing.

- 2026-11-11 10:30 auto-sweep queued: STACKED test of MULLION_D3D12_GPU_ERRORS=1 MULLION_D3D12_ISOLATE=1 (auto-20261111-103047.json; results in SWEEP-*.md)
- 2026-11-11 11:26 generic DD2 task: can-run ok; no launch, tasks 20261111-1000..1003 still own the next runs.
CHANGED: nothing.

- 2026-11-11 17:00 FSR3 frame-gen task (S1 lane, no launch): game-lab.py run is refused outside lane G (G held by KosmicKrisp task 1000) and auto-20261111-103047.json.queue is still pending. config.ini has no frame-gen/upscaler keys (only [Render]/[RenderConfig]), so the toggle needs in-game Options clicks. Queued tasks/20261111-1700-lab-dd2-fsr3-framegen-run.md for lane G. No setting changed, nothing to restore.

## 2026-11-11 KosmicKrisp route (DX12 -> vkd3d-proton -> KK): HARD BLOCKER, no run made
- vkd3d-proton device.c:9521-9522 sets OPTIONS11 AtomicInt64OnDescriptorHeapResourceSupported = vulkan_1_2_features.shaderBufferInt64Atomics && ...; (9489 group-shared uses shaderSharedInt64Atomics; typed needs the descriptor-heap one).
- KosmicKrisp (local ~/kk-vima/mesa, Mesa 26.3-devel; kk_physical_device.c:80) has `KHR_shader_atomic_int64 = false`; no shaderBufferInt64Atomics anywhere in src/kosmickrisp. Apple7/M1 Metal has no 64-bit atomics (see Root cause above).
- So vkd3d-proton reports the cap FALSE -> DD2 shows the same "Unsupported graphics card" as honest D3DMetal; spoofing it aborts the game ~60-90 s in (proven). KK would need lock-based int64 atomic emulation (what Mullion has) added to Mesa's KK driver - not available upstream.
- Other KK facts (not the blocker): mutable_descriptor_type and robustness2 nullDescriptor present; depthBounds=false (family<10), fillModeNonSolid=false; Enshrouded KK 27.6 vs MoltenVK 60.4 fps (MoltenVK #2841), compute ~2.1x slower.
- Stopped per task step 1. No game run, no save/config touched. Sources: github.com/HansKristian-Work/vkd3d-proton libs/vkd3d/device.c; LunarG/Mesa KK source (local copy); knowledge/kosmickrisp-*.md.

## 2026-11-11 final push 3/3: per-shader GPU cost at the baseline scene -> STOP (native Metal replacement not worth it)
- Source: existing profile /tmp/dd2diag/mullion-18171.diag (diagstack stack-all run, SWEEP-20261111-0935; scene = benchmark flow end, 39.1 ms/frame over 4900 frames; sweep base was 24.1 fps / GPU 34.3 ms). No new game run (local AI untouched, no config/save touched). Steady frame 4896 saved as lab/2054970/dd2-diag-frame4896-20261111.txt (gpu_clock 32.6 ms, 4652 draws, 173 encoders).
- Frame time split (mullion-diag): gpu 76.8%, application (CPU) 19.3%, mullion 2.8%, queued 1.1%.
- Metal only times whole passes/encoders, so GPU ms is per pass (a pass shared by many pipelines is one number); true per-shader ms does not exist in this profiler. Top 10 passes in frame 4896 (ms, % of 33.2 ms GPU):
  1. 4.89 14.7% one Render pass with ~100 pipelines (3108c47e.., d4643a8d.. main geometry/G-buffer, ~0.04 ms/pipeline average)
  2. 2.04 6.1% b03488cc (6 passes, 12 draws, 3072 vertices)
  3. 1.72 5.2% Render pass, ~100 pipelines (ec60359e.. group)
  4. 1.68 5.0% Render pass, 87 draws, 12 pipelines (9d38bb2f..)
  5. 1.67 5.0% Compute 7432aeb8, 9c525ff6 + 7 (12 dispatches)
  6. 1.66 5.0% Compute 21db3809, 34723e0c + 6 (36 dispatches)
  7. 1.33 4.0% Render pass, ~100 pipelines (ec60359e.. variant)
  8. 1.23 3.7% 37 passes with no pipeline (clears/blits)
  9. 1.03 3.1% Compute pass: indirect resolver + 054f6c09 + 12 others (27 dispatches)
 10. 0.93 2.8% Compute pass: same set incl. 054f6c09 (27 dispatches)
- Shader 054f6c09 (visibility-buffer rasterizer, the old bottleneck): its two shared passes total 1.96 ms = 5.9% of the GPU frame at most (whole run: 3.65 s + 3.03 s over 3155 heavy frames = 2.1 ms/frame). It was 14.7-26 ms before Mullion v102 (parts of 1048576). No longer the wall. b03488cc is the largest identifiable single-hash pass at 2.0 ms (6.1%), consistent across the run (6255 ms / 3132 frames).
- Stop rule: the top identifiable shaders (054f6c09 + b03488cc + next compute group) are ~4-6 ms = 12-18% of the frame, under the 30% threshold; the rest is a long tail (top 10 passes sum 56%, but each is groups of up to ~100 pipelines at ~0.04 ms). Replacing 1-3 shaders cannot save a meaningful share even if free; no Mullion replace-by-hash hook built, no Metal written.
- ~19% of the frame is CPU/application (MTL4CommandBuffer_waitUntilCompleted 44% of bridge CPU time; SM50Initialize/newRenderPipelineState during PSO compile): pacing/PSO compile, not shader cost.
- A real gain would come from the many-pipeline passes (items 1, 3, 7 = 7.9 ms, 24%): converter-wide codegen (H4: bindless indirection, wave ops) or fewer/larger passes (F4: 173 encoders/frame), not hand-written shaders.
CHANGED: nothing (analysis only; no env/config/game/Mullion change).

## 2026-11-11 13:50 FSR3 frame generation test (task 1136) — NOT MEASURED
- Backups: lab/2054970/fg-backups/ (config.ini, win64_save/). Nothing was changed; config.ini and all four save files verified identical afterwards. 'Player Lv 26' untouched.
- Blocked by the harness, not by the game: the game lane was shared with the local worker's unattended sweep (auto-20261111-103047, base 13:06, stack-all-1 13:16) and my own `run` calls overlapped it ("Wine already running; not launching", stray DD2 launches, game killed at sweep end). Three runs lost; fg-run.out was overwritten by concurrent runs.
- Final run at 13:30: DD2 launched, gkey f x2 accepted, but `game-lab.py shot` then returned an identical stale image (AION 2 trailer frame, same bytes as after the game was stopped), so the title/Options screens could not be seen. Navigating Options blind (no OCR proof) is not allowed. Whether the FSR3 FG toggle exists/is greyed out remains unknown.
- Retry needs: no queued/auto sweep (check lab/2054970/sweeps for .queue and the worker's auto-* sweeps), one `run` only, working `shot` (check shot-daemon / screen-recording permission).

- 2026-11-11 14:01 auto-sweep queued: STACKED test of D3DM_SUPPORT_DXR=0 (auto-20261111-140136.json; results in SWEEP-*.md)

## 2026-11-11 NotProton v1.2.4 Game Mode A/B — NOT RUN (release notes read; test deferred)
- Release notes (v1.2.4, 2026-11-06): only line on it is "Proper macOS Game Mode support for Windows games." Nothing says whether it is on by default (v1.2.1 notes: "Game Mode is done but did not make this release"). Other items: Steam Overlay tweaks, launch from macOS Games app, custom executable (Compatibility page), DXMT frame-rate limit option (new; leave unset in the A/B), plugin-system dev preview. (src: https://github.com/NotProtonNot/NotProton/releases/tag/v1.2.4)
- Code hint: dylib/feats/compat_run.sh has a "# Invokes macOS Game Mode" block that stages a loader in the game bundle; so it is a launch-time macOS Game Mode flag (CPU/GPU priority, Bluetooth latency), not a Wine/DXMT/Metal change. Default state not confirmed. (src: https://github.com/NotProtonNot/NotProton/blob/main/dylib/feats/compat_run.sh)
- Expected effect on our metric: small at most (our DD2 limit is GPU-side shader/pipeline cost, see analysis above). Game Mode also needs the app to be fullscreen/frontmost on macOS to engage.
- Not tested: game lane busy (lab-526870 Satisfactory running) and the lane rule allows one game task. Runner NOT replaced. Plan for a later slot: install v1.2.4 to a scratch location only (NotProton.zip, sha256 196ea6e0…d053), same DD2 save/settings/runner (mullion-rosetta), 3 runs each v1.2.3-or-installed vs 1.2.4 order A/B/A/B, record whether Game Mode is active (check Activity Monitor / `launchctl`/log "loader staged in bundle for game mode" in notproton-wine.log).

## 2026-11-11 19:37-20:35 FSR 3 frame generation (rush task 1853) — toggle found, 3D-scene fps NOT measured
- File route impossible: config.ini (steamapps/common/2054970/) has no FG/upscaler keys; the option lives in the game's options save (userdata/.../win64_save/data00-1.bin). Backups: lab/2054970/fg-backups/20261111-1940/. config.ini restored to the backup (the game had rewritten WindowMode Borderless->Normal on exit). Player's data001Slot.bin untouched (mtime Oct 18); data00-1.bin/data000.bin mtimes still 14:15 so the FG=On toggle was never saved (game killed, not quit): FG is effectively Off again.
- Live Options route works: title -> Options (click 961,905) -> Graphics (176,519) -> "FSR 3 Frame Generation" row (952,622), right arrow (1127,622) toggles Off->On. Row is NOT greyed out (DLSS rows are). Settings seen at that time: 1280x720, Borderless, FSR3 SR Off, Rendering Mode Interlaced, Ray Tracing On: NOT the ComputerBase settings, so the baseline numbers below are not benchmark-comparable either way.
- Measurements (Metal HUD, title/menu scene only): FG Off in menu 25.4-26.1 fps / GPU 20-31 ms; FG On in the Options menu 26.1-26.3 fps (unchanged, frame interval 38 ms); menu sweep with FG On (SWEEP-20261111-1946, fg-on-a) 25.1 fps / GPU 27.7 / p99 50.5 vs base 23.5-24.1 in the same flow: inside the ~2 fps noise floor. FG does not generate frames in menus, so this says nothing about gameplay.
- Not measured: gameplay/creator scene with FG On vs Off. The sweep (fg-on-newgame, SWEEP-20261111-1956) failed at 'start': 21 clicks deferred because the user was at the Mac. Matrix kept: sweeps/fg-on-newgame-20261111.json (needs FG set On first and the user away). Also the FG toggle must be saved by quitting the game normally, not killing it.
- Lesson: blind key presses (gkey down x4, f) landed on Change Save Slot and an overwrite dialog ("No saved data found... overwrite current slot") — answered No / Escape, nothing saved. Use gclick with a shot after each step only.
- Note: running sweep.py from the lane-G task needs lane_g_busy patched (it compares the claim pid to its own pid, the claim is the runner's).
CHANGED: nothing kept (config.ini restored; FG not saved).

## 2026-11-12 02:00 FSR 3 frame-gen gameplay run — SKIPPED (close-out rest2)
- Sweep fg-on-newgame ran twice (SWEEP-20261111-1956, SWEEP-20261112-0124) and failed both times at 'newgame' (clicks deferred: user present). A third run would hit the same OCR/user-present gate, and FG=On is not saved (game killed, not quit), so a "clean" run needs the user away plus a normal quit to persist the toggle. Menu numbers (FG On/Off 25-26 fps, within noise) are the only data. Matrix kept: sweeps/fg-on-newgame-20261111.json. DD2 closed as NOT perfect: ~27 fps vs 47-49 on comparable cards.
CHANGED: nothing.
