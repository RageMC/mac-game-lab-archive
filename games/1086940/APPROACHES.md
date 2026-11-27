# Baldur's Gate 3 (1086940) — ranked approaches (deep dive 2026-11-05)

## Root cause of the stall (from logs, not guessed)
- Steam's only Windows launch entry is `Launcher\LariLauncher.exe` (appinfo launch/0). The game exe never started in
  any run: Nov 4 run args = `[.../Launcher/LariLauncher.exe]`, every `.exe` in the logs is LariLauncher/system.
- LariLauncher 4.74.51.947 is .NET (bundled DotNetCore) + WPF + CefSharp. Its runlog
  (`pfx/.../AppData/Local/Larian Studios/Launcher/Logs/runlog.txt`) shows: preferences.json load fails with
  "Culture is not supported ... bgc is an invalid culture identifier", then "Platform Steam", then the process dies with
  `err:seh:call_seh_handlers invalid frame` / `NtRaiseException Exception frame is not in stack limits` (wine log l.421)
  ~62 s in. The lab's "xaudio" failure class is a mislabel; nothing in the game ran.
- D3DMetal is not available on this runner: NotProton drops `CX_GRAPHICS_BACKEND=d3dmetal` on the FEX (aarch64-unix)
  runner (run script l.195/221), so the preflight hint "d3dmetal" was never applied. DX11 here means DXMT.
- `Launcher/launcher.cfg` maps vulkan -> ..\bin\bg3.exe, dx11 -> ..\bin\bg3_dx11.exe.

## Results
- 2026-11-05 00:08 (result-20261105-000801): approach 1 WORKS. direct-dx11.log proves Steam ran the wrapper; wine log has
  bg3_dx11.exe only, no LariLauncher. Ran the full 300 s, stage gameplay(=menu), DXMT D3D11 FL11_1, fps_avg 57.9,
  fps_min 0.4 (load), p99 33.4 ms. Screen: Larian in-game EULA the whole time. "xaudio" class = false positive (regsvr32 XAudio2_* lines).
- 2026-11-05 00:16 (result-20261105-001633): ingame-clicks Accept at 960 1005 (t=124 s) accepted the in-game EULA
  (logged in lab/AGREEMENTS.md); next screen "Explicit Content" (Continue at the same 960 1005). Stage menu, fps_avg 37.8,
  p99 50.1 ms, gpu_ms_avg 15.3. HUD there: FPS 30.00, frame interval 33.34 ms, GPU 16.1 ms -> vsync halving
  (GPU just over the 16.67 ms budget snaps to 30). New #2 below.

## Ranked list
1. **[EXECUTED 2026-11-05] Bypass the launcher at the launch-command layer, DX11 on DXMT.**
   Change: Steam LaunchOptions `CX_GRAPHICS_BACKEND=dxmt ~/claude-queue/lab/1086940/direct-dx11.sh %command%`.
   The wrapper swaps `Launcher/LariLauncher.exe` -> `bin/bg3_dx11.exe` and logs in/out args to direct-dx11.log
   (no game file touched). Measure: direct-dx11.log exists (proves Steam ran the wrapper), bg3_dx11.exe in wine log,
   fps_avg/min/p99 from `game-lab.py run 1086940`. If direct-dx11.log is missing, Steam/mac ignored the prefix: fall back
   to `--skip-launcher` (two dashes) after %command% (launcher still starts; may still crash).
2. **Stop vsync halving (60->30).** Hypothesis: DXMT presents with vsync on a 2-deep swapchain, so a 16-17 ms GPU frame
   snaps to 33 ms. Changes, one per run: in-game Options > Graphics VSync off / triple buffering (allowed for BG3), or
   DXMT_CONFIG frame-latency / present settings (check dxmt src for the knob), or MetalFX spatial 1.5x to get GPU
   < 14 ms. Measure: frame_ms_p99 and share of frames at 33 ms in mst trace; target 60 fps steady on the menu.
3. **Walk the rest of the start-up flow** (Continue -> main menu -> Continue/new game) with gclick/ingame-clicks so
   fps comes from gameplay, not menus. Accept defaults on content toggles.
4. **Backend matrix on the direct exe** (once 1 shows frames): DXMT (dx11) vs DXVK->MoltenVK (`CX_GRAPHICS_BACKEND=dxvk`)
   vs native Vulkan `bin/bg3.exe` via MoltenVK (edit the wrapper target). Measure fps avg/min, p99 frame ms, visual bugs
   (missing models were reported on CrossOver 23 with DXVK). Keep the best.
5. **Rosetta runner + D3DMetal** (`notproton-fex-rosetta-41073`, GPTK 4.0b3): the Whisky-proven BG3 path is
   D3DMetal + ESync + bg3_dx11.exe. Measure same fps triplet vs #2 winner.
6. **Repair the launcher itself** (needed for "zero bugs": mod manager, Larian account, launcher-only settings):
   a) culture: set prefix `HKCU\Control Panel\International` LocaleName/sLanguage to en-US and/or
   `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1`; find where "bgc" comes from (macOS language list -> Wine locale map).
   b) SEH invalid frame: `WINEDEBUG=+seh,+unwind,+loaddll` on LariLauncher, compare FEX vs Rosetta runner (CoreCLR
   stack-limit checks under arm64ec emulation); if Rosetta works, the bug is in FEX/arm64ec unwinding -> check FEX and
   Wine upstream commits. c) CefSharp GPU: `--disable-gpu` style switch if the crash is in libcef.
7. **Performance polish on the winner:** WINEMSYNC=1, DXMT MetalFX spatial upscale
   (`DXMT_CONFIG=d3d11.metalSpatialUpscaleFactor=1.5`), Retina off; profile CPU-bound Act 3 city with MTL_HUD.
8. **Reference baseline:** the native macOS build (launch entry 1) gives a target fps for the Windows build on this M1 Max.

## History
- [2026-11-04] Baseline: Steam rungameid -> LariLauncher crash ~62 s (labelled xaudio). Old list: accept EULA, --skip-launcher, DX11, Vulkan last.
