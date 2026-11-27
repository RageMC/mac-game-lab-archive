---
type: tool
title: "D3DMetal / GPTK: Part (9)"
aliases: ["d3dmetal-part-9"]
tools: ["crossover", "d3dmetal", "dxmt"]
games: []
status: partial
updated: 2026-11-11
sources: ["lab/526870/SWARM.md", "lab/526870/APPROACHES.md", "lab/1771300/RESEARCH.md", "lab/1771300/SWARM.md"]
---
# "D3DMetal / GPTK: Part (9)"

## Current
### Highball report #843 launch options (lab/526870)
- Steam browser GPU off (`1`); recommended DLL overrides for many D3DMetal games. (src: lab/526870/SWARM.md)
- Game args: disable 120 s render-thread timeout; force all CPU cores; no EOS overlay; disable multiplayer/EOS; skip splash; `-nosound` avoids audio driver issues; disable texture streaming (avoids texture format rejections). (src: lab/526870/SWARM.md)
- GPTK 4.0b3 via D3DMetal on M1 Max, DX11 at 1080p: 133 fps gameplay, 60 fps menu, GPU frame 5.4 ms, HUD shows D3D11, 900 s run menu->gameplay without crash. (src: lab/526870/APPROACHES.md)

### Kingdom Come: Deliverance II (lab/1771300)
- DX12-only (CryEngine, SM 6.0): only D3DMetal translates it; DXVK/DXMT stop at DX11 and no VKD3D-Proton ships with the runners. (src: https://github.com/Echarnus/Cellar/pull/182) (src: lab/1771300/RESEARCH.md)
- CrossOver 24+ (or latest Wine-GE) bundles D3DMetal/DXMT and proven DXVK/VKD3D paths. (src: lab/1771300/SWARM.md)
- D3DMetal 4 essential: D3DMetal 3 stutters from failed shader compilation; engine x64-crossover26.3-r28 removed the stutter on M2 Ultra; use x64-crossover26.3-r29 with Highball >= 0.10.23 (M2 Ultra: 5/5 after 30 min). (src: lab/1771300/SWARM.md) (src: lab/1771300/RESEARCH.md)
- V-Sync must be off (on caps FPS at 20). Env: sync=msync, winver=win10, dpi=96, dxvkAsync=true, frameGen=off. (src: lab/1771300/SWARM.md) (src: lab/1771300/RESEARCH.md)
- CrossOver 26.1 officially rates it; ProtonDB Platinum (0.94, 324 reports); expected to run well on M1 Max 64 GB, matching/exceeding M2 (4/5, grass flicker). (src: lab/1771300/SWARM.md)

## Superseded
- (none yet)

## Sources
- lab/526870/SWARM.md
- lab/526870/APPROACHES.md
- lab/1771300/RESEARCH.md
- lab/1771300/SWARM.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]]
