---
type: tool
title: DXMT (D3D10/11 -> Metal): Part (5)
aliases: ["dxmt-part-5"]
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "LOCAL-INDEX.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dxmt-pr255-merged-nov10.md"]
---
# DXMT (D3D10/11 -> Metal): Part (5)

## Current
- Upstream DXMT documents D3D10 and D3D11. The index entries about D3D12 tiled resources and MetalFX write fences lack a verified fork commit and a matching build result. (src: https://github.com/3Shain/dxmt)
- DXMT supports frame capture via the  environment variable (used alongside `MTL_CAPTURE_ENABLED=1`) for debugging rendering bugs "capture one frame (`MTL_CAPTURE_ENABLED=1`, DXMT ) and diff it against the expected decal/fluid passes" (src: lab/1040200/APPROACHES.md)
- 2026-11-04 default NotProton FEX + DXMT path reaches the menu and gives a first real fps baseline  (src: lab/1046930/APPROACHES.md) (src: lab/1046930/APPROACHES.md)
- BG3 runs on DXMT D3D11 FL11_1 at 57.9 avg fps, 0.4 min fps, p99 33.4 ms on menu (300 s run) (src: lab/1086940/APPROACHES.md)
- DXMT presents with vsync on a 2-deep swapchain, so a 16-17 ms GPU frame snaps to 33 ms (60->30 halving) (src: lab/1086940/APPROACHES.md)
- DXMT_CONFIG exposes frame-latency and present settings knobs for tuning vsync behavior (src: lab/1086940/APPROACHES.md)
- CrossOver 26 includes DXMT support for D3D10/11/12, enabling fixes for Diablo IV and Epic/GOG Galaxy. (src: LOCAL-INDEX.md)
- DXMT probe tests show no FPS decay on M1 Max, confirming stable performance across runs. (src: LOCAL-INDEX.md)
- OmniTroid dxmt adds native D3D9 implementation on DXMT, exposing Metal API specifics and current Wine conformance gaps. (src: LOCAL-INDEX.md)
- macOS 27 crashes caused by an uninitialized device_ in ClearUAV are fixed by updating DXMT. (src: LOCAL-INDEX.md)
- Revit 2027 DX11 shader compilation miscompile fixed: geometry shader now correctly reads vertex shader data. (src: LOCAL-INDEX.md)
- DXMT fps decay is not reproduced in probe tests (src: LOCAL-INDEX.md)
- OmniTroid/dxmt implements native D3D9 on DXMT (src: LOCAL-INDEX.md)
- macOS 27 crash caused by uninitialized device_ in ClearUAV, fixed by DXMT update (src: LOCAL-INDEX.md)
- DXMT fix for Revit 2027 geometry shader miscompile where vertex shader data was read incorrectly (src: LOCAL-INDEX.md)
- Revit 2027 DX11 shader compilation crash fixed by correcting a geometry‑shader misread of vertex‑shader data. (src: LOCAL-INDEX.md)
- macOS 27 crash on DXMT D3D11 device init caused by an uninitialized  in `ClearUAV`; updating DXMT resolves it. "macOS 27 crashes due to uninitialized device_ in ClearUAV, fixed by updating DXMT." (src: LOCAL-INDEX.md)
- OmniTroid/dxmt provides a native D3D9 implementation on DXMT, detailing Metal API specifics and current Wine conformance failures. (src: LOCAL-INDEX.md)
- Using Mach9's native arm64 Wine + FEX runs the graphics stack without AFP, avoiding costly floating‑point mode switches and providing a baseline speed boost for DXMT translations. (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver 26 uses DXMT for D3D10/11/12 translation and fixes Diablo IV and Epic/GOG Galaxy issues. (src: LOCAL-INDEX.md)
- DXMT fixes a Revit 2027 DX11 geometry shader miscompile where the geometry shader incorrectly read vertex shader data. (src: LOCAL-INDEX.md)
- macOS 27 crashes in DXMT due to uninitialized device_ in ClearUAV, fixed by updating DXMT. (src: LOCAL-INDEX.md)
- Madeira fixes DXMT, ARM64EC, and xinput issues, improving stability and performance for iPhone and macOS games. (src: LOCAL-INDEX.md)
- DXMT fixes slow PCMPISTRI translations that were a Rosetta bottleneck. (src: LOCAL-INDEX.md)
- CrossOver 26 includes DXMT backend for D3D10/11/12, fixing Diablo IV and Epic/GOG Galaxy issues. (src: LOCAL-INDEX.md)
- Revit 2027 DX11 geometry‑shader crash fixed by correcting a miscompile where the geometry shader read vertex‑shader data incorrectly. (src: LOCAL-INDEX.md)
- DXMT provides better performance and compatibility for D3D10 and D3D11 games compared to D3DMetal, making it a better choice for running these games on macOS. (src: inbox/SWARM-SELF.md)
- Adopting upstream doitsujin/dxvk via KosmicKrisp alongside DXMT would enable support for modern DirectX 9, 10, and 11 games on macOS, improving compatibility and performance for a wider range of Windows games. (src: inbox/SWARM-SELF.md)
- DXMT probe tests show OverPass fails, Mullion works, Fiber probe passes, and DXMT fps decay is not reproduced (src: LOCAL-INDEX.md)
- OmniTroid dxmt implements native D3D9 on DXMT; testing currently blocked due to Wine conformance failures (src: LOCAL-INDEX.md)
- DXMT fps decay not reproduced in recent tests (src: LOCAL-INDEX.md)
- macOS 27 crash due to uninitialized device_ in ClearUAV fixed by updating DXMT (src: LOCAL-INDEX.md)
- A macOS 27 crash caused by an uninitialized device_ in ClearUAV during D3D11 init was fixed by updating DXMT. (src: LOCAL-INDEX.md)
- Base variant uses CX_GRAPHICS_BACKEND=dxmt. (src: lab/2054970/APPROACHES.md)
- 2026-11-09 auto-sweep queued test of DXMT_METALFX=1 and DXMT_SHADER_CACHE=1 (src: lab/2054970/APPROACHES.md)
- CrossOver 25 lists Dragon's Dogma 2 as supported on Apple Silicon (no Mac fps numbers) (src: lab/2054970/APPROACHES.md)
- Mullion v103-lab fix includes an indirect resolver with 14 CPU-GPU syncs/frame to address CPU-bound frame pattern CPU-bound" frame pattern." (src: lab/2054970/SWARM.md)
- Mullion (DXMT fork) supports D3D12 feature level 12_2 and shader model 6.7 d3d12.dll` with Mullion (DXMT fork) (2/9 models) - **Change:** Replace FEX's DXMT `d3d12.dll` with Mullion's build (supports FL12_2/SM6.7)." (src: lab/2054970/SWARM.md)
- FEX's bundled DXMT lacks D3D12 support (src: lab/2054970/SWARM.md)
- Testing SM6/DXIL requires building DXMT from main at or after commit 6e69d0f (src: dxmt-pr255-merged-nov10.md)

## Superseded
- DXMT forks now provide D3D12 tiled‑resource support and address a critical MetalFX DLSS write‑fence bug. (src: LOCAL-INDEX.md)
- DXMT forks (McKack, willfaust, elseform) add D3D12 tiled resource support (src: LOCAL-INDEX.md)
- DXMT fork adds D3D12 tiled‑resource support and contains a critical MetalFX DLSS write‑fence bug (src: LOCAL-INDEX.md)
- DXMT forks add D3D12 tiled resource support and fix a critical MetalFX DLSS write fence bug (src: LOCAL-INDEX.md)
- (none yet)

## Sources
- Parent: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[kosmickrisp]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
