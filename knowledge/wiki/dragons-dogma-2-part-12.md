---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (12)
aliases: ["dragons-dogma-2-part-12"]
tools: []
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-12
sources: ["lab/2054970/RESEARCH.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "lab/2054970/APPROACHES.md", "knowledge/lab-input-keys.md", "dd2-b1-b2-atomic64-fastpath-nov08.md", "lab/2054970/SWARM.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "dd2-mullion-env-knobs-nov09.md", "dd2-benchmark-baseline-search-nov10.md", "dd2-installer-winrt-typeload-nov10.md", "memory-upkeep-nov10.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "dd2-kosmickrisp-blocker-nov11.md", "dd2-lessons.md", "lab/1771300/SWARM.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (12)

## Current
- Multiple Dragon's Dogma 2 processes (AppID 2054970) terminated with exit code -1 indicating abnormal crashes. (src: lab/1771300/SWARM.md)
- The game presents frames but the guard detects no game window and screenshots do not show the game. (src: lab/1771300/SWARM.md)
- Minimum FPS observed as low as 0.5 indicating severe stalling. : 0.5 (src: lab/1771300/SWARM.md)
- Wine Bluetooth service winebth fails to start with error 1359. winebth" failed to start: 1359" (src: lab/1771300/SWARM.md)
- Wine suppresses version info with HACK: not exposing version info. (src: lab/1771300/SWARM.md)
- Wine applies environment variable and DLL override hacks at process start. (src: lab/1771300/SWARM.md)
- The D3DM_ENABLE_METALFX flag is ignored on arm64 Wine, causing the Direct3D‑to‑Metal translation to be dropped and potentially falling back to a slower software path. (src: lab/1771300/SWARM.md)
- overlay_shim reports missing overlay commit for command buffer hooks, indicating a possible rendering pipeline problem on Apple Silicon. (src: lab/1771300/SWARM.md)
- D3DM_ENABLE_METALFX flag ignored on arm64 Wine, causing fallback to software or device creation failure (src: lab/1771300/SWARM.md)
- Dragon's Dogma 2 process exits with code -1, indicating abnormal crash (src: lab/1771300/SWARM.md)
- Direct3D-to-Metal translation flag D3DM_ENABLE_METALFX is ignored on arm64 Wine, causing fallback to slower path or device creation failure (src: lab/1771300/SWARM.md)
- Final Dragon's Dogma 2 game process (PID 61760) exited prematurely, confirming whole session ended early (src: lab/1771300/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[dragons-dogma-2]]
