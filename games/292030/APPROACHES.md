# Witcher 3 Remastered (292030) — ranked approaches (deep dive 2026-11-05)

Machine: M1 Max 64 GB, macOS 27.2, NotProton 1.2.1 / CrossOver 27.0.0.41073 (FEX + Rosetta flavours), GPTK 4.0b3, DXMT v0.80-279.

## Root causes found (in order they block)
1. **Steam EULA** (runs 090921/092536): console_log `LaunchApp waiting for user response to ShowEula`. Accepted 10:38
   (lab/AGREEMENTS.md). Gotcha: `game-lab.py shot` shows the **Lab Screen**, where the lab keeps Steam's window. Its pixels
   are Lab Screen points, not main-display points. Steam's window was at global (-1600,-940) 1280x800, so Accept
   (shot 1065,857) = global **(-855,-223)**. The old note's (533,429) was wrong: it was the main display at /2.
2. **REDlauncher** is skipped with `--launcher-skip` (BridgePlay gamefix; AppleGamingWiki "DX12: --launcher-skip").
   Verified: launch_args `redprelauncher.exe --launcher-skip`, so witcher3.exe x64_dx12 started directly.
3. **No D3D12 on the FEX (arm64) tool**: witcher3.exe shows *"GPU does not meet minimal requirements. Support for DirectX 12
   is required."* NotProton logs `ignored on arm64 Wine: CX_GRAPHICS_BACKEND=d3dmetal D3DM_ENABLE_METALFX`. The bundled DXMT
   has no d3d12, so D3D12 falls to Wine's vkd3d/MoltenVK, which fails the game's device check. This is the same root cause as
   Dragon's Dogma 2 (lab/2054970/APPROACHES.md).

4. **The Rosetta lane never loaded D3DMetal** (the real root cause; it hit every Rosetta game): x86_64 wine runs from a winetemp
   copy, so the `@executable_path/../../../lib/x86_64` rpath misses. CrossOver's `cxcompatdb.so` (it reads CX_GRAPHICS_BACKEND ->
   D3DMetal) failed with `Library not loaded: @rpath/libgnutls.30.dylib`, and winegstreamer.so / winebus.so fail the same way. With
   CX_GRAPHICS_BACKEND=d3dmetal set, the game still got Wine's vkd3d/MoltenVK d3d12 -> "DirectX 12 is required". **FIXED
   11:05**: lib/x86_64/*.dylib symlinked into lib/wine/x86_64-unix (93 links, list in x86_64-unix-dylib-symlinks.txt; undo = rm
   them). Probe: `trace:process:set_graphics_backend using d3dmetal as the graphics backend`. tests: 166/166 (test
   rosetta-cxcompatdb-loads). Not fixable per game: NotProton's run script and env allowlist come from the signed NotProton.app payload,
   which rewrites them at each Steam start.

## Ranked approaches
1. **Rosetta tool + D3DMetal DX12**: DONE, WORKS (run 110829)
   - Hypothesis: x86_64 CrossOver + D3DMetal 4.0b3 is the D3D12 lane AppleGamingWiki rates "Perfect" (M4/M5 40-65 fps).
     Unlike DD2, W3 has no exotic D3D12 caps check (it ran on M1/M2 under CrossOver 23.x).
   - Change: CompatToolMapping 292030 -> notproton-fex-rosetta-41073; fresh x86_64 prefix (aa64 kept as
     compatdata/292030/pfx.fex-aa64-20261105); LaunchOptions (userdata/305071256 localconfig.vdf, backup
     lab/292030/localconfig.vdf.before-launchopts): `CX_GRAPHICS_BACKEND=d3dmetal HIDE_WINE_EXPORTS=1 %command% --launcher-skip`.
   - Measure: no DX12 error dialog; fps_samples > 0; stage menu/in-game; fps_avg/min, frame_ms_p99.
2. **DX11 build on the FEX tool with DXMT** (no Rosetta, which matters for macOS 28; DXMT is native arm64 Metal)
   - Change: back to notproton-fex-41073 (restore pfx.fex-aa64-20261105), LaunchOptions
     `CX_GRAPHICS_BACKEND=dxmt %command% --launcher-skip`. The DX11 exe is bin/x64/witcher3.exe: REDprelauncher picks
     DX11 vs DX12 from the launcher's saved choice. If `--launcher-skip` keeps choosing x64_dx12, point the launch at the
     DX11 exe with a wrapper like lab/1086940/direct-dx11.sh.
   - Measure: same metrics as #1 at the same spot; pick the faster lane as the default.
3. **Rosetta lane tuning** (after #1 runs): `WINEMSYNC=1` (Crime Scene Cleaner 37->50 fps); check Low Power Mode is off;
   HairWorks off if it crashes on load (CodeWeavers tip; a crash workaround, not a quality change); `D3DM_ENABLE_METALFX=1` +
   swap the placeholder nvngx.dll/nvapi64.dll for D3DMetal's (knowledge/witcher3-gggmac-metalfx.md, keep .orig) so
   DLSS -> MetalFX. HIDE_WINE_EXPORTS=1 is already set so 5.0+ does not skip Streamline.
4. **Display mode**: BridgePlay says exclusive fullscreen flickers and switches resolution on Cmd-Tab -> set Borderless in
   Documents/The Witcher 3/user.settings (back it up first; this is a display-mode setting, not a graphics-quality one).
5. **Keep FEX and get real D3D12**: Mullion (MetalSharp DXMT fork with d3d12) or OverPass runtime into a copy of the runner's
   dxmt dir (back up, tests/run-all.sh first). Same as DD2 #5/#6; test on the game that works best.
6. **Visual bugs known under CrossOver/Wine** (AppleGamingWiki): invisible Hounds of the Wild Hunt, rotfiends (Velen), sirens
   (Skellige), and Skellige coastline glitches. Compare D3DMetal DX12 vs DXMT DX11 at those spots. Capture a Metal frame
   (MTL_CAPTURE_ENABLED=1) for the failing draw (likely GS/stream-out: UTM #8002 family). Fix in the layer.

Normal lab attempts: work down this list, append results below.

## Results
- 2026-11-05 run 102810 (FEX, EULA showing): no-launch. EULA then accepted. Retry 104428: witcher3.exe x64_dx12 started via
  --launcher-skip -> DX12-required dialog (root cause 3). The retry was cut off by the 25-min background limit, so it has no result JSON.
- 2026-11-05 run 105609 (Rosetta, before the dylib fix): same DX12-required dialog; lsof showed Wine's builtin d3d12.dll + MoltenVK.
- 2026-11-05 **run 110829 (Rosetta + D3DMetal, after the fix): RUNS.** D3D12 on Metal 4 via GPTK 4.0b3 (lab's fsr4-mac D3DMetal build),
  fps_avg 56.1, p99 33.7 ms, GPU 3.7 ms/frame, 1920x1080, ~4.4 GB. These frames come from the intro videos and the CDPR
  "You Are Connected [E] Continue" screen (account already linked). Stage "gameplay" is wrong: the game never got past that
  screen, because a click on "[E] Continue" does nothing and the lab has no key presses yet (task 20261105-1125-gamelab-ingame-keys).

## Next (in order)
a. Get past "[E] Continue" and the title screen with in-game keys (task above), then measure in White Orchard (real gameplay).
b. Approach 3 (WINEMSYNC=1, MetalFX/DLSS swap). Note: HIDE_WINE_EXPORTS is NOT in NotProton's env allowlist (only Steam*, CX_GRAPHICS*,
   D3DM_, DXMT_, DXVK_, FEX_, MTL_, ROSETTA_ go through), so it does not reach the game from LaunchOptions. Use ~/game-env.sh
   (launchctl setenv) if Streamline/DLSS turns out to be skipped.
c. Approach 2 (DX11 + DXMT on FEX) as a comparison, approach 6 (visual bugs) once in gameplay.
