---
type: tool
title: NotProton (Steam compat tool for macOS): Part
aliases: ["notproton-part"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["knowledge/dragons-dogma-2-2054970.md", "knowledge/crime-scene-cleaner-1040200.md", "knowledge/notproton.md", "knowledge/vr-on-mac-macvr-cluster.md", "compatibilitytools.d/notproton-mullion-rosetta-41073/run line ~1878 checked 2026-11-08", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/free-notproton-fork.md", "knowledge/people-and-projects.md", "knowledge/enshrouded.md", "bg3-launcher-bypass.md", "compat-sources.md", "core-keeper-save-fix.md", "d3d9-metal-gamepad.md"]
---
# NotProton (Steam compat tool for macOS): Part

## Current
- NotProton wraps launches only for tools named `notproton*` listed in `~/Library/Application Support/notproton/tools`, else Steam returns AppError_46 "OS Error 260". (src: knowledge/dragons-dogma-2-2054970.md)
- The working lane uses `notproton-mullion-rosetta-41073` (symlinked to runner root `crossover-27.0.0.41073-mullion` with `lib/dxmt` replaced by Mullion) with launch option `CX_GRAPHICS_BACKEND=dxmt` and no d3d12 proxy. (src: knowledge/dragons-dogma-2-2054970.md)
- Mullion (PR #11 merged 2026-10-19) emulates 64-bit atomics with locks below Apple8 and reports TRUE for `OPTIONS11 AtomicInt64OnDescriptorHeapResourceSupported`, fixing the "Unsupported graphics card" abort seen on D3DMetal. (src: knowledge/dragons-dogma-2-2054970.md)
- Performance target is ~47-49 fps at 1080p max details + DLSS/FSR Quality (no RT) based on RTX 3060/4060/RX 7600/6700 XT benchmarks. (src: knowledge/dragons-dogma-2-2054970.md)
- NotProton with DXMT can run Crime Scene Cleaner on M1 Max ("same courtyard view 36.95 fps", "game loaded scenes"). (src: knowledge/crime-scene-cleaner-1040200.md)
- Fix for D3D11 device failure: set `CX_GRAPHICS_BACKEND=dxmt`. (src: knowledge/crime-scene-cleaner-1040200.md)
- NotProton with FEX and DXMT achieves 36.1 fps avg, p99 50 ms, GPU 12.3 ms. (src: knowledge/crime-scene-cleaner-1040200.md)
- DXMT's `kSwapchainLatency = 1` may be the bottleneck. (src: knowledge/crime-scene-cleaner-1040200.md)
- Setting `WINEMSYNC=1` improves performance to 47.4-51.4 fps / 19.4-21.1 ms / GPU ~10 ms. (src: knowledge/crime-scene-cleaner-1040200.md)
- D3DMetal cannot run on FEX tool. (src: knowledge/crime-scene-cleaner-1040200.md)
- FEX/Rosetta defaults were changed in 1.2.1. (src: knowledge/notproton.md)
- NotProton works only when Steam starts via `/Applications/Steam.app`. (src: knowledge/notproton.md)
- Steam without injection does not work. (src: knowledge/notproton.md)
- The runner used is `notproton-fex-41073`. (src: knowledge/notproton.md)
- Generic WINE* environment variables are NOT forwarded via launch options; only specific WINE* vars (WINEMSYNC, WINEDLLOVERRIDES, WINEDEBUG, WINEPREFIX, WINESERVER, WINEDLLPATH) are in the fixed list. (src: knowledge/vr-on-mac-macvr-cluster.md)
- Launch-option env reaches the game only for names matching CX_GRAPHICS*, D3DM_*, DXMT_*, DXVK_*, FEX_*, MTL_*, ROSETTA_*, Steam* and the fixed WINE list; MULLION_*, MVK_*, VKD3D_*, SDL_* need `launchctl setenv` (see [[notproton-launch-option-env-forwarding]]). (src: compatibilitytools.d/notproton-mullion-rosetta-41073/run line ~1878 checked 2026-11-08)
- Games are launched as a separate LaunchServices app via 'open -n -W -a launcher.app', meaning they are not a child process of the run script. (src: knowledge/vr-on-mac-macvr-cluster.md)
- Environment variables such as MVK_CONFIG_*, WINEOSYNC, WINE_LARGE_ADDRESS_AWARE, PULSE_LATENCY_MSEC, CX_BOTTLE_PATH, VKD3D_*, and SDL_* are dropped by the launch option filter. (src: knowledge/vr-on-mac-macvr-cluster.md)
- To set dropped variables, one must use `launchctl setenv` via a local.game-env LaunchAgent, as these are not currently set globally or via launch options. (src: knowledge/vr-on-mac-macvr-cluster.md)
- NotProton FEX contains the POP double-consume bug as of 2026-10-29. (src: knowledge/fex-darwin-double-pop-smc.md)
- Synthetic testing confirmed the bug with 200/200 failures showing stack double-consumption. (src: knowledge/fex-darwin-double-pop-smc.md)
- NotProton 1.2.1 includes FEX only as precompiled binaries within a specific CrossOver runner. (src: knowledge/fex-darwin-double-pop-smc.md)
- The FEX implementation consists of specific JIT DLLs and SO shims built on October 14. (src: knowledge/fex-darwin-double-pop-smc.md)
- The valid signed loader executable is located within the runner's Wine directory and functions from the shell. (src: knowledge/fex-darwin-double-pop-smc.md)
- Executing the loader manually requires setting specific environment variables and a new prefix. (src: knowledge/fex-darwin-double-pop-smc.md)
- Fixed in upstream NotProton only runs on paid CrossOver Preview. (src: knowledge/free-notproton-fork.md)
- Does not work with EA App games due to kernel AC. (src: knowledge/free-notproton-fork.md)
- Fix for blank Win32 dialog text in Sonic Frontiers. (src: knowledge/free-notproton-fork.md)
- M1 Max results show Arkham Knight High at 1800x1169 avg 92fps, native res 65. (src: knowledge/free-notproton-fork.md)
- Retina display setting exposes native resolution. (src: knowledge/free-notproton-fork.md)
- Latest release is v1.2.2 (dated 10‑27). (src: knowledge/people-and-projects.md)
- Supplies the Steam‑bridge environment variable `WINEFORGE_STEAM_BRIDGE=1`. (src: knowledge/people-and-projects.md)
- Installed NotProton is 1.2.1 (checked 2026-11-17 in the app Info.plist; applies a reduced-x87 default); upstream latest release is 1.2.2, not installed. (src: knowledge/enshrouded.md, knowledge/people-and-projects.md)
- The runner used for the game is notproton‑fex‑41073, which combines FEX CrossOver and DXMT. (src: knowledge/enshrouded.md)
- NotProton writes its own log file under the game’s compatdata directory. (src: knowledge/enshrouded.md)
- "D3DMetal is not available on the FEX runner" (bg3-launcher-bypass.md) (src: bg3-launcher-bypass.md)
- NotProton (NotProtonNot/NotProton @ 4df944f) has no per-appid quirk data (grep for 6–7 digit IDs in docs and JSON/conf files found none), so it was not imported into the compat database. (src: compat-sources.md)
- NotProton source repository is https://github.com/NotProtonNot/NotProton (commit 4df944f). (src: compat-sources.md)
- As of 2026-10-28, NotProton was untested for the Core Keeper Mono/GetLastError save bug that is fixed in CrossOver Preview 20261006 (27.0.0.41069, Wine 11.17, FEX). (src: core-keeper-save-fix.md)
- NotProton could use d9mt to skip MoltenVK for D3D9 games, but untested on M1 Max. (src: d3d9-metal-gamepad.md)
- NotProton includes a controller bridge used by MacGameFix for DualSense haptics. (src: d3d9-metal-gamepad.md)
- d9mt builds on M1 Max with macOS 27.2/Xcode (~10 min) and shows bench improvements over CX default D3D9 (perdraw 46.5→9.0ms, bindbench 35.7→3.55, churn 29.6→15.9, pso 6.7→3.7). (src: d3d9-metal-gamepad.md)
- d9mt requires CX Preview engine copy with bridge installed via install-bridge-builtins.sh; WINEDLLPATH alone fails. (src: d3d9-metal-gamepad.md)
- mtld3d is incompatible with NotProton because it requires athei/wine-build Wine, not CX. (src: d3d9-metal-gamepad.md)

- Related: [[steam-blocked-by-leaked-posix-semaphores-kern-posix-sem-max]] (Steam refuses steam:// URLs after leaked POSIX semaphores; tools/semclean.py). (src: query 2026-11-11)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
