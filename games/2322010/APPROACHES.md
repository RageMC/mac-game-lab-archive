
- 2026-11-12 16:44 auto-sweep queued: STACKED test of MVK_CONFIG_FAST_MATH_ENABLED=1; MVK_CONFIG_PERFORMANCE_TRACKING=1; MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=1 (auto-20261112-164411.json; results in SWEEP-*.md)

- 2026-11-12 17:43 auto-sweep queued: STACKED test of WINEMSYNC=1 (auto-20261112-174316.json; results in SWEEP-*.md)

- 2026-11-12 17:43 auto-sweep queued: STACKED test of DXVK_STATE_CACHE=1) (auto-20261112-174320.json; results in SWEEP-*.md)

- 2026-11-12 19:13 auto-sweep queued: STACKED test of ROSETTA_ADVERTISE_AVX=1; ROSETTA_ADVERTISE_AVX=0 (auto-20261112-191347.json; results in SWEEP-*.md)

- 2026-11-12 20:21 auto-sweep queued: STACKED test of ROSETTA_ADVERTISE_AVX=1 D3DM_ENABLE_METALFX=1 DXMT_ENABLE_NVEXT=1; DXMT_METALFX_SPATIAL_SWAPCHAIN=1; CX_GRAPHICS_BACKEND=dxmt; DXMT_SHADER_CACHE=0) (auto-20261112-202112.json; results in SWEEP-*.md)

- 2026-11-12 20:50 auto-sweep queued: STACKED test of FEX_TSOENABLED=0; WINEMSYNC=0 (auto-20261112-205046.json; results in SWEEP-*.md)

- 2026-11-12 20:51 auto-sweep queued: STACKED test of MVK_CONFIG_FAST_MATH_ENABLED=2 MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=0 MVK_CONFIG_MAX_ACTIVE_METAL_COMMAND_BUFFERS_PER_QUEUE=64 MVK_CONFIG_FORCE_LOW_POWER_GPU=0) (auto-20261112-205157.json; results in SWEEP-*.md)

- 2026-11-12 21:05 oversee: Web leads 2026-11-12 21:05 (oversee): umu-protonfixes gamefixes-steam/2322010.py sets only SteamDeck=1 ("Game needs SteamDeck=1 to avoid PlayStation SDK install error") (src: https://github.com/Open-Wine-Components/umu-protonfixes/blob/master/gamefixes-steam/2322010.py). Desktop-Linux reports: launch option `SteamDeck=1 %command%` skips the PlayStation overlay; without it "The program cannot start because the PlayStation PC SDK runtime is missing" (src: https://www.gamingonlinux.com/2024/09/god-of-war-ragnarok-steam-deck-verified-needs-a-launch-option-for-desktop-linux/page=1/, https://www.protondb.com/app/2322010). A linked PSN account may be required (user-only sign-in; NEEDS-USER if the game asks). Try SteamDeck=1 first in the lab launch env (record in knowledge/notproton-overlay.json with cxp_everything decision if it works).
- 2026-11-13 00:20 run skipped: a CrossOver Preview wineserver-x86 (pid 60260, up 10h, no game exe, probably the user's Everything bottle) was running; rule forbids touching Wine then. Next run: first launch with SteamDeck=1 via LaunchOptions (see 21:05 lead), full-screen shot of any Steam dialog, accept agreements.

## 2026-11-13 00:45 deep dive (opus): ROOT CAUSE of both "no-launch" runs = Steam's pre-launch EULA prompt
Evidence: Steam logs/console_log.txt 17:04:45 and 17:15:56: `GameAction [AppID 2322010, ActionID 1] : LaunchApp waiting for user response to ShowEula ""`.
No notproton `run` call followed (compatdata/2322010/notproton-run.log last written 16:45 by the install-script evaluator).
It is NOT a Wine/D3DMetal failure. game-lab.py never looked at console_log for ShowEula, so result said no_launch_cause "unknown".
Fixed in code (tools/game-lab.py, backup .bak-showeula): steam_waiting() reads the pending Steam task; the run loop now
OCRs the Lab Screen and presses Accept on ShowEula (standing permission 2026-11-04, logged to lab/AGREEMENTS.md, max 3
tries, never with the user at the Mac); launch_tail includes the app's console_log lines; no_launch_cause = "eula".
Test: tests/game-lab-showeula-test.sh (tests.list line game-lab-showeula).
Not run now: the user's CrossOver Preview "Everything" bottle wineserver (pid 60260) was up, and the rules forbid touching Wine while it is.

Prefix note: compatdata/2322010 has no `pfx` (the aa64 one was moved to pfx.aa64-20261112-170344 for the Rosetta tool).
The new Rosetta prefix is seeded on the next launch; Steam's install script (PlayStation SDK 2.50, HasRunKey in the
prefix registry) will run again in it first.

### Ranked approaches
1. **Accept the Steam EULA + SteamDeck=1 (do first).** Change: `game-lab.py run 2322010 300` with the patched run loop
   (auto Accept) and lab/2322010/launch-env `SteamDeck=1` (new per-game file, written into Steam LaunchOptions on the
   run's Steam restart; already tested on a localconfig copy -> `SteamDeck=1 CX_GRAPHICS_BACKEND=d3dmetal %command%`).
   Measure: result json `steam_eula` shows "eula" pressed, `<appid>_eula_` key appears in localconfig.vdf, notproton-run.log
   gets a GoWR.exe run, wine_started true. If Accept OCR misses: take the Lab Screen shot, click Accept by hand with
   `game-lab.py click <global x> <global y>` (Lab Screen px (x,y) = global (x-1920, y-1080)), log AGREEMENTS.md.
2. **PlayStation PC SDK runtime install (iscriptevaluator -> install_pspc_sdk_runtime.bat quiet -> msiexec x2).** Hypothesis:
   the 514 MB PsPcSdkRuntimeInstaller.msi fails under Wine (the 15:45 tracked PIDs all exited -1). SteamDeck=1 makes
   the game skip the SDK check. If the game still says "PlayStation PC SDK runtime is missing": add game args
   `-disablePSPCSteam` (RipperMoonKit GPTK guide) via set_launch_arg; or run the bat by hand in the prefix with
   WINEDEBUG=+msi and read the msiexec error. Measure: game passes the SDK dialog (OCR), notproton log has no msiexec error.
   PSN account linking was reportedly made optional by Sony in early 2025 (unverified here); if the game demands a PSN sign-in -> NEEDS-USER (sign-in only).
3. **Recommended GPTK args** (src: RipperMoonKit gowr.md): `-dxSkipDriverVersionCheck -disableNvStreamline -novalidation`.
   Hypothesis: the game's GPU driver-version check and Streamline (sl.interposer.dll, NVIDIA-only) break under D3DMetal.
   Change: append after %command% (set_launch_arg). Measure: frames presented / no driver dialog.
4. **GameInput delay-load.** RipperMoonKit says GPTK3's Wine lacks gameinput.dll and GoWR dies with 0xc06d007e before a
   window. Our runner (CrossOver 27.0.0.41073) ships a builtin gameinput.dll exporting GameInputCreate (ordinal 1), so
   probably fine. Only if the log shows c06d007e: build the stub (mingw) and set WINEDLLOVERRIDES=GameInput=n.
5. **F16C/AVX.** AppleGamingWiki CrossOver 24/25 "Perfect" entries needed the PCGamingWiki F16C patch (pre-AVX Rosetta).
   Our Rosetta tool defaults ROSETTA_ADVERTISE_AVX=1 (macOS 15+ Rosetta has AVX2/F16C), so the patch should be
   unnecessary. Only if a crash at an F16C instruction (vcvtph2ps/vcvtps2ph, illegal instruction c000001d) shows:
   confirm ROSETTA_ADVERTISE_AVX=1 in the run log line "avx:". A binary patch of GoWR.exe is a game-file mod; prefer the env.
6. **Performance (once it renders).** Reference target (Definition of perfect): find a benchmark of comparable PC cards
   (M1 Max ~ RTX 2070/RX 6600-class raster in D3D12 titles; cite before using) at the same preset. AppleGamingWiki:
   M1 Pro 1080p Medium 20-30 fps on CrossOver 24.0.5. Levers: D3DMetal MetalFX (D3DM_ENABLE_METALFX=1, Rosetta only),
   FSR3 in-game (game ships amd_fidelityfx_dx12.dll; FSR4 hook path from the Enshrouded setup), DXMT is not an option
   (no d3d12). Sweeps already queued for MVK/MSync/AVX vars are irrelevant for D3DMetal (MoltenVK not in the path).

## 2026-11-13 run attempt (approach #1)
Not run: wineserver-x86 pid 60260 (user's CrossOver Preview Everything bottle, up 12 h) is active, rule forbids
touching Wine then. Nothing changed; #1 still pending. Retry when no wineserver runs:
`python3 ~/claude-queue/tools/game-lab.py run 2322010 300`, then check steam_eula / no_launch_cause / wine_started.
#2-#6 depend on a launch reaching the game, so they wait too.

## 2026-11-13 09:12 run (lab task, wineserver-x86 rule no longer blocks)
- can-run: ok. `game-lab.py run 2322010 300` ran, launch-env SteamDeck=1 applied. Result: no-launch again (retry once, same). Steam console_log 09:07:35: `LaunchApp waiting for user response to ShowEula` -> the EULA is STILL unaccepted.
- #2-#6 still wait for a launch to reach the game. Next: once that window is gone from the Lab Screen, rerun; or the user accepts the EULA by hand in Steam.
2026-11-13 11:39:08: user stopped all game work for a research project (lab/PAUSE, game tasks -> tasks-held, Lab Screen off).
