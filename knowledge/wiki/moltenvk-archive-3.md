---
type: tool
title: "Archive 3 of moltenvk (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "kosmickrisp", "moltenvk", "notproton"]
games: []
status: partial
updated: 2026-11-24
sources: ["knowledge/wiki/moltenvk-archive-2.md", "maclauncher-kosmickrisp-vkd3d-nov21.md", "inbox/SPEEDUP-VERIFIED.md", "https://github.com/BSF2016/TrackMania-MacOS"]
---
# "Archive 3 of moltenvk (superseded and overflow)"

## Current
- Older facts and superseded claims moved to [[moltenvk-archive-2]] (src: knowledge/wiki/moltenvk-archive-2.md)
- MacLauncher's adapted KosmicKrisp enables vkd3d-proton D3D12 on MoltenVK (FL12_1, SM6.8 in performance mode) in CrossOver/Sikarugir/WineCX, while upstream KosmicKrisp and MoltenVK cannot create a vkd3d-proton device. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- KK_EMULATION=performance enables depth bounds (software on M4, native M5) and ray tracing (compute emulation, slow) for KosmicKrisp on MoltenVK. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- Deferred background compute-pipeline builds combined with Mesa cache reduce stutter in KosmicKrisp on MoltenVK. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- borealis-fex-fix installs adapted KosmicKrisp by replacing libMoltenVK.dylib with a shim (hash-verified original) in CrossOver Preview 27.0.0.41073 ARM64 and NotProton FEX; updates revert it. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- Project Borealis Prologue tested on M4 with adapted KosmicKrisp requires -DP=Windows_Performance; default profile hits Metal command queue timeout. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- Effect on M1 Max (Apple7/8 family, depth bounds software) and performance vs D3DMetal/MoltenVK on Vulkan/DXVK games is untested; must go through overlay, never overwrite user's libMoltenVK. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- ESO MoltenVK Patcher redirects the macOS client of The Elder Scrolls Online from its statically embedded MoltenVK 1.0.18 runtime to the current official MoltenVK 1.4.2 release with Vulkan 1.3+ features and performance improvements; on M4 MacBook Air held 60 FPS VSync for 93 minutes gameplay (src: inbox/SPEEDUP-VERIFIED.md)
- TrackMania-MacOS demonstrates a working D9VK→Vulkan→MoltenVK→Metal stack with accurate 24-bit x87 physics for DirectX 9 game compatibility on Apple Silicon (src: https://github.com/BSF2016/TrackMania-MacOS) (src: inbox/SPEEDUP-VERIFIED.md)
- Use async DXVK + MoltenVK (XIV on Mac approach) for D3D11 titles; unofficial FFXIV client beats official Wine wrapper with M1 Pro/Max  vs base M1 "It offers additional features which include some optimization to how the game is run (asynchronous DXVK and MoltenVK that translate original Windows DX graphics call to Vulkan to Apple Metal API)." (src: inbox/SPEEDUP-VERIFIED.md)
- Disable diagnostics/instrumentation in production builds by default (PERF_DIAGNOSTICS=0) for MoltenVK to remove per-entry timing branches, trace formatting, and stderr writes from translation-cache hot paths (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[moltenvk]]
Related: [[crossover]] [[d3dmetal]] [[kosmickrisp]] [[moltenvk]] [[notproton]]
