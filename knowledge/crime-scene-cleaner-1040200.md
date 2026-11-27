# Crime Scene Cleaner (1040200) on NotProton FEX 41073, M1 Max (2026-10-29)
- Unity D3D11 x64 (CrimeCleaner.exe). Without CX_GRAPHICS_BACKEND: wined3d/Vulkan -> Player.log "d3d11: failed to create device and context (80004005)", "InitializeEngineGraphics failed" (same as [shadespire](shadespire-1022310.md)).
- Fix: Steam launch option `CX_GRAPHICS_BACKEND=dxmt %command%`. Then 200 s up, no errors in Player.log, game loaded scenes.
- (2026-10-29) Not measurable then; since 2026-11-04 measured: 49.8 fps avg at the language menu, DXMT FL_11_1, HUD "Composited".
- 2026-10-29: tools/game-lab.py `run` now auto-retries a d3d11-device failure with per-game Steam launch option `CX_GRAPHICS_BACKEND=dxmt` (set_launch_option, localconfig.vdf, Steam quit first) and records `backend: dxmt` in lab/state.json when the retry works. Test: tests/game-lab-dxmt-test.sh. Untested live (needs a real run).
- 2026-11-04 no-launch root cause: game NOT on disk. Steam (restarted 06:47 by runner.py's fallback as bare `Steam.AppBundle/.../steam_osx`) ran without notproton.dylib -> no compat tools -> content_log `0 mounted depots`, empty `common/1040200` marked Fully Installed. Fixed: Steam restarted via /Applications/Steam.app, redownloaded depot 1040201 (24 GB). IL2CPP build (GameAssembly.dll). Ranked plan: lab/1040200/APPROACHES.md. Details: [notproton](notproton.md) "Steam without injection".
- 2026-11-04 deep dive #2: (1) The 08:48/09:04 no-launches were a **tool-flavor/prefix-arch mismatch**. The Steam mapping had switched to
  the Rosetta tool while the prefix was FEX-built (aa64 ntdll), so NotProton stopped at "prefix arch check" with exit 1. game-lab `run` now calls
  `ensure_compat()`, which follows the prefix arch, and labels the failure `prefix-arch-mismatch` (tests/game-lab-compat-guard-test.sh).
  (2) FEX+DXMT gameplay baseline: 36.1 fps avg, p99 50 ms, GPU 12.3 ms. Trace: presents 34.7 fps, interval p50 28.3 ms,
  0 drawable waits, so the frame is CPU or thread-sync bound, not GPU bound. No thread is pegged (main about 50%, process about 210%). Read present
  intervals before drawable waits: the 60 fps menu segment shows big waits that mean nothing
  (`tools/mst-drawable-wait.py TRACE CrimeCleaner`). (3) D3DMetal cannot run on the FEX tool: NotProton drops
  CX_GRAPHICS_BACKEND=d3dmetal on aarch64 Wine. (4) Saves are in `CrimeCleaner_Data/Saves` (Steam Cloud), not in the
  prefix. PlayerPrefs are in pfx user.reg under `President Studio\CrimeCleaner`. Unity 2021.3.45f2 IL2CPP, GfxDevice threaded=1.
  (5) Lab games play on a 60 Hz virtual "Lab Screen". The user's display runs at 120 Hz.
- 2026-11-04 Rosetta A/B (fresh 8664 prefix, DXMT): gameplay HUD 36.95 fps, frame 27.06 ms, GPU 12 ms, the same as FEX, so the CPU
  translator is not the limit. The next suspect is DXMT `kSwapchainLatency = 1` (waitable swapchain, render thread waits for GPU frame N-1 to
  complete) serializing CPU and GPU (lab/1040200/APPROACHES.md C). D3DMetal A/B is pending on the Rosetta prefix. game-lab bug fixed: the
  Rosetta runner's server is `bin/wineserver-x86`, so wine_running() treated every Rosetta run as no-launch and no trace was taken.
  DXMT's detailed HUD (Commit/Sync/Encode) is compiled only with DXMT_DEBUG.

## Hypothesis C: DXMT kSwapchainLatency (checked 2026-11-04, not built)
- Upstream 3Shain/dxmt main still has `kSwapchainLatency = 1` in src/d3d11/d3d11_swapchain.cpp and src/d3d12/d3d12_swapchain.cpp. No upstream commit or issue found that changes it. Related upstream commits: 019f63f7 (swapchain-local presentation count for latency control, Unity fullscreen freeze fix), c96215c3 (swapchain-scope frame latency control).
- The installed build's version string v0.80-279-g8f06be3 is not in 3Shain/dxmt (`repos/3Shain/dxmt/commits/8f06be3` = 422) and not in the local remote (jdrly/dxmt). The installed binary cannot be rebuilt from git.
- Local tree (dxmt-omnitroid/dxmt, HEAD 021c928) has uncommitted WIP in ~19 files, plus untracked src/dxmt/dxmt_map_fast.hpp and dxmt_timestamp_mode.hpp. Building it does not reproduce the installed binary.
- Source logic: SyncFrameState waits on frame_latency_fence_ for `current_frame_id - frame_latency` (d3d11_swapchain.cpp ~line 728), so latency 1 means Present(N) waits for frame N-1 to complete.
- Build setup: meson build/ exists in the working tree (native_llvm_path ~/scratch-d9mt/.../llvm-x86_64 exists; /usr/local/opt/llvm@15 is missing). The runner's d3d11.dll reports v0.80-279-g8f06be3.

## MSync A/B (2026-11-04 13:51, Rosetta prefix, DXMT v0.80-279)
- NotProton defaults `WINEMSYNC=0` (wineserver sync). Launch option `WINEMSYNC=1 CX_GRAPHICS_BACKEND=dxmt %command%`:
  same courtyard view 36.95 fps / 27.06 ms interval / GPU 11.99 ms -> 47.4-51.4 fps / 19.4-21.1 ms / GPU ~10 ms. Kept.
  Unity GfxDevice threaded=1 jobified=1 hands off every frame, so wait cost was the bottleneck, not the translator.
- No msync errors in 15 min. `sample` on a Rosetta process shows only `<unknown binary>` frames: profile on FEX instead.
- Test: tests/lab-1040200-msync-test.sh. Next: APPROACHES.md M6 (remaining ~9 ms CPU, periodic spikes), M3 osync.
