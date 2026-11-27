---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (11)
aliases: ["dragons-dogma-2-part-11"]
tools: ["crossover", "notproton"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-12
sources: ["lab/2054970/RESEARCH.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "lab/2054970/APPROACHES.md", "knowledge/lab-input-keys.md", "dd2-b1-b2-atomic64-fastpath-nov08.md", "lab/2054970/SWARM.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "dd2-mullion-env-knobs-nov09.md", "dd2-benchmark-baseline-search-nov10.md", "dd2-installer-winrt-typeload-nov10.md", "memory-upkeep-nov10.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "dd2-kosmickrisp-blocker-nov11.md", "dd2-lessons.md", "lab/1771300/SWARM.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (11)

## Current
- Wine Bluetooth driver (winebth) fails to load with error c00000e5 (invalid parameter) at startup. \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/1771300/SWARM.md)
- Dragon's Dogma 2 launch produces a cascade of child processes that all exit with code -1 (abnormal termination) before any rendering occurs.  (repeated for PIDs 4470, 4473, 4478, 4484, 4488, 4492, 4496, 4501, 4528) (src: lab/1771300/SWARM.md)
- Main game process receives SIGTERM (exit code 143) after the cascade of crashes, and Steam removes the app from the running list.  / "Remove 2054970 from running list" (src: lab/1771300/SWARM.md)
- Automated launch analysis classifies the run as  with 0 presented frames, 0 game windows seen, and wine_started=false. "wine_started": false / "stage":  / "game_windows_seen": 0 / "fps_samples": 0 (src: lab/1771300/SWARM.md)
- D3DM_ENABLE_METALFX flag is ignored on arm64 Wine, preventing the game from using the Metal‑based D3D implementation. (src: lab/1771300/SWARM.md)
- FSR3 FG toggle menu FPS is 25‑26 fps, within noise, and not saved without proper quit. (src: lab/2054970/APPROACHES.md)
- Current gameplay FPS is ~27 fps, far below the 47‑49 fps on comparable cards. (src: lab/2054970/APPROACHES.md)
- D3DM_ENABLE_METALFX flag is ignored on Apple Silicon, causing missing graphics features or no rendering. (src: lab/1771300/SWARM.md)
- REFramework zip also ships openvr_api.dll and openxr_loader.dll; mods.py installs only dinput8.dll (sha 25b8f3cf...ac58) (src: mods-on-mac.md)
- REFramework log ends at  after thread suspend/unlock; game window stayed black, 0 presented frames in 300 s "Log ends at  after thread suspend/unlock; game window stayed black, 0 presented frames in 300 s (stage launcher-or-menu-no-frames)." (src: mods-on-mac.md)
- Wine fake device ids: staging on C: and game on Z: hide ; fix: put staging folder on Z: (Z:\Users\<you>\Library\Application Support\notproton\mods\vortex-staging\{GAME}) -> Hardlink Deployment appears "Fixes found... 1. Wine fake device ids: staging on C: and game on Z: hide  (Vortex 2.10 then only offers Symlink). Fix: put the staging folder on Z: (Z:\Users\<you>\Library\Application Support\notproton\mods\vortex-staging\{GAME}) -> Hardlink Deployment appears." (src: mods-on-mac.md)
- CrossOver's generated ~/Applications/CrossOver/Vortex.app never forwards nxm:// URL; replaced by ~/Applications/Vortex NXM (CrossOver Preview).app (AppleScript applet running ) "5. CrossOver's generated ~/Applications/CrossOver/Vortex.app (Menu Helper) starts Vortex but NEVER forwards a clicked nxm:// URL, even with CFBundleURLTypes. Replaced by ~/Applications/Vortex NXM (CrossOver Preview).app (AppleScript applet, source lab/mods/nxm-handler/handler.applescript) that runs ." (src: mods-on-mac.md)
- Dragon's Dogma 2 main process crashes with exit code -1 on arm64 Wine. (src: lab/1771300/SWARM.md)
- Wine on arm64 ignores D3DM_ENABLE_METALFX flag, falling back to slower software path or refusing to create D3D device, leading to hangs or very low performance. (src: lab/1771300/SWARM.md)
- Dragon's Dogma 2 (AppID 2054970) processes repeatedly crash with exit code -1 across multiple PIDs (61810, 61758, 61755, 61748, 61745, 61742, 61737, 61732, 61723, 60584, 61760). (src: lab/1771300/SWARM.md)
- COM class {870af99c-171d-4f9e-af0d-e63df40c2bc9} not registered in Wine, preventing object creation for context 0x1. (src: lab/1771300/SWARM.md)
- Wine process receives termination signal (SIGTERM) killing the wine prefix during Dragon's Dogma 2 runs. (src: lab/1771300/SWARM.md)
- Wine on arm64 ignores the D3DM_ENABLE_METALFX environment variable, causing fallback to a slower software path or D3D device creation failure. (src: lab/1771300/SWARM.md)
- Dragon's Dogma 2 (AppID 2054970) main process and multiple child processes terminate with exit code -1, indicating abnormal crashes. (src: lab/1771300/SWARM.md)
- Wine fails to load its Bluetooth driver (winebth) with error c00000e5 (invalid parameter) and the service fails to start with error 1359. \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/1771300/SWARM.md)
- The Wine prefix receives a termination signal (SIGTERM) forcing the game to shut down. (src: lab/1771300/SWARM.md)
- – the Direct3D‑to‑Metal translation flag is being dropped on Apple Silicon; without it Wine falls back to a slower software path or may refuse to create a D3D device, leading to hangs or very low performance. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – the main game process (PID 61810) terminated with exit code -1, which Wine reports as an abnormal crash. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – another tracked process (likely a child or helper) also crashed. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – another process terminated abnormally. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – the final game process exited, confirming that the whole session ended prematurely. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- indicates that while frames were being presented, the system was unable to detect a proper game window, suggesting a potential issue with window management or rendering. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- : 10" suggests that there were multiple instances where the system failed to detect a game window, which could be causing the game to stall or not display properly. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- : 0.5" indicates that the game experienced very low frame rates, potentially causing stalling or freezing during gameplay. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- winebth" failed to start: 1359" – service startup failure for winebth. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – COM class not registered error. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – COM class object creation failed. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – The Wine process received a termination signal (likely SIGTERM), forcing the game to shut down. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- Wine logs show  indicating the Direct3D-to-Metal translation flag is dropped on Apple Silicon, forcing a slower software path or D3D device creation failure. (src: lab/1771300/SWARM.md)
- Multiple Dragon's Dogma 2 (AppID 2054970) processes terminate abnormally with exit code -1, e.g.  and "Game 2054970 going away; no longer tracking PID 61760". (src: lab/1771300/SWARM.md)
- On arm64 Wine the flag D3DM_ENABLE_METALFX is ignored, causing fallback to a slower software path or failure to create a D3D device. (src: lab/1771300/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[dragons-dogma-2]] [[notproton]]
