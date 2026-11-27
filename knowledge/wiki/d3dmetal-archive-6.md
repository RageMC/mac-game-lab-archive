---
type: tool
title: "Archive 6 of d3dmetal (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-24
sources: ["inbox/SPEEDUP-VERIFIED.md", "knowledge/wiki/d3dmetal-archive-5.md", "https://github.com/KarmSakha/mac-game-porter/blob/master/templates/launcher.sh", "https://github.com/BCD1210/soju/blob/main/README.md", "https://github.com/jeffreyzhen/wine-gamemode", "https://portnaut.com/guides/dxmt-vs-d3dmetal-vs-dxvk/", "inbox/SWARM-SELF.md", "knowledge/wiki/d3dmetal-archive-6.md"]
---
# "Archive 6 of d3dmetal (superseded and overflow)"

## Current
- SiliconCellar automates Wine configuration and game launching for Windows Steam and Battle.net games on Apple Silicon at https://github.com/NorseGaud/SiliconCellar (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-22>  (https://github.com/albvalort/proton-macos) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-22>  (https://github.com/rhas1/Vapor/blob/main/README.md#compatibility) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-5]] (src: knowledge/wiki/d3dmetal-archive-5.md)
- Enable MetalFX upscaling via  (GPTK) or `DXMT_METALFX=1` + `DXMT_UPSCALE_FACTOR=1.5` (DXMT) — single biggest GPU perf lever on M1 Max; maps DLSS/FSR requests to Apple MetalFX spatial upscaling, boosting FPS significantly for Unreal/Unity titles | "export D3DM_ENABLE_METALFX=1 # let D3DMetal map DLSS upscaling requests to MetalFX" (src: https://github.com/KarmSakha/mac-game-porter/blob/master/templates/launcher.sh) (src: inbox/SPEEDUP-VERIFIED.md)
- Set  in launch env — many modern Windows games require AVX; Rosetta 2 only exposes AVX when this flag is set, otherwise games hang at launch (e.g., Diablo II: Resurrected freezes at ~86 MB RSS) | "The three keys ROSETTA_ADVERTISE_AVX=1 : D2R's loader requires AVX instructions." (src: https://github.com/BCD1210/soju/blob/main/README.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-22 wine-gamemode shim enables macOS Game Mode for Wine games by replacing bin/wine with a shim that creates per-game games-category bundles, keeping wineserver high-priority | Game mode enabled" in the daemon log, the Game Mode menu bar item appears labelled with the game's name, and it releases when the game leaves fullscreen." (src: https://github.com/jeffreyzhen/wine-gamemode) (src: inbox/SPEEDUP-VERIFIED.md)
- Vermouth launcher provides native macOS interface for Wine with DXMT/DXVK/DXVK-macOS/WineD3D on Apple Silicon (src: inbox/SPEEDUP-VERIFIED.md)
- WineCX engine with msync (WINEMSYNC=1) cuts wineserver round trips for CPU-heavy games, measurable speedup on thread-heavy titles (src: inbox/SPEEDUP-VERIFIED.md)
- PE header architecture detection routes 64-bit games to GPTK and 32-bit games to Classic Wine automatically (src: inbox/SPEEDUP-VERIFIED.md)
- Recipe system uses JSON presets with graphics.backend, dllOverrides, environment, knownIssues regex→fix, winetricks[] for diffable shareable configs (src: inbox/SPEEDUP-VERIFIED.md)
- D3DMetal merge via ditto overwrites Wine's d3d10/11/12/dxgi DLLs with Apple's shims, reproducible and reversible d3d10.dll`, `d3d11.dll`, `d3d12.dll` and `dxgi.dll` — its WineD3D and vkd3d implementations — which is exactly the point; keep copies elsewhere if you want to A/B against them later." (src: inbox/SPEEDUP-VERIFIED.md)
- SONAME_LIBVULKAN define builds Wine without Vulkan since D3DMetal doesn't need it, removes MoltenVK dependency (src: inbox/SPEEDUP-VERIFIED.md)
- ARM64EC ABI mixes native arm64 libraries with translated x86-64 code, only game code goes through FEX (src: inbox/SPEEDUP-VERIFIED.md)
- Warzag model bundles Wine+FEX+DXMT in self-contained app, auto-updates engine, signs in via host Steam app (src: inbox/SPEEDUP-VERIFIED.md)
- Use VKD3D-Proton macOS instead of Apple's D3DMetal for D3D12 games; VKD3D-Proton provides a complete D3D12→Vulkan→MoltenVK→Metal stack that avoids D3DMetal's fence/present handshake issues; Forza Horizon 3 runs at 60fps with VKD3D-Proton while hanging on D3DMetal. (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-23 set MVK_ALLOW_METAL_EVENTS=0 and MVK_ALLOW_METAL_FENCES=1 on M1 Max to avoid MoltenVK 1.1.5/1.1.6  regression that crashes DXVK games "setting the following in my Crossover environment lets stock MVK 1.1.6 (without my patches) start properly on M1 without the “GPU Lost” errors: “MVK_ALLOW_METAL_EVENTS” = “0” “MVK_ALLOW_METAL_FENCES” = “1”" (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK 3.x via KosmicKrisp provides D3D9/D3D10 support on macOS with Vulkan 1.4, fixing the gap where DXVK 1.10.3 is frozen and D3DMetal lacks D3D9; measured 2.4x faster D3D9 performance than WineD3D in Portal and Sonic Adventure DX (src: inbox/SWARM-SELF.md)
- FEX ARM64 Wine runtime for macOS 28+ eliminates Rosetta dependency for future macOS versions, enabling native ARM64 gaming; Highball engine already provides working ARM64 Wine with MoltenVK/D3DMetal support (src: inbox/SWARM-SELF.md)
- DXMT currently only supports x86_64 via Rosetta; native arm64ec build would eliminate translation overhead and improve performance for D3D10/11 games (src: inbox/SWARM-SELF.md)
- FEX CrossOver currently cannot use D3DMetal; adding Rosetta/FEX selection would enable D3DMetal usage on Apple Silicon without requiring full CrossOver reinstall (src: inbox/SWARM-SELF.md)
- DXMT currently only supports D3D10/11; native D3D12 support would reduce dependency on proprietary D3DMetal and improve performance for modern games (src: inbox/SWARM-SELF.md)
- RDR2-specific D3DMetal patches address descriptor stride, dual-source blending, and ntdll issues that prevent RDR2 from running properly on Apple Silicon (src: inbox/SWARM-SELF.md)
- Forza Horizon 5 D3DMetal compatibility patches address fatal errors, missing objects, and crashes that currently prevent FH5 from running on D3DMetal (src: inbox/SWARM-SELF.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-6]] (src: knowledge/wiki/d3dmetal-archive-6.md)
- steamplay-mac bundles CrossOver's D3DMetal and DXMT runtimes with automatic backend selection for playing Windows Steam games in native macOS Steam client on Apple Silicon (src: inbox/SPEEDUP-VERIFIED.md)
- On CrossOver + GPTK/D3DMetal, choosing DLSS in-game makes CrossOver translate it to Apple's MetalFX upscaler instead of XeSS/FSR; on a Mac mini with GPTK 4 this dropped GPU from pinned 100% (XeSS) to ~69% within a second, cutting GPU load and raising effective fps on M1 Max (src: inbox/SPEEDUP-VERIFIED.md)
- Mine2Metal adds MetalFX and AMD FSR upscaling, MetalFX and FSR 3.1 frame generation, HDR (EDR) output, and world shaders in a single Metal backend as a reference integration for GPTK-based Wine games Natural Cinematic") written directly in Metal Shading Language." (src: inbox/SPEEDUP-VERIFIED.md)
- cs2mac technique runs Apple's D3DMetal (built for Wine 7/9 fork) inside stock Wine 11 via import trampoline DLL, single-gsbase ntdll patch (two-file), macdrv_functions export in winemac.so, and one-line black-window fix; on M2 Max D3DMetal beats DXVK (112.6 vs 108 median) and Vulkan (75.8) with best p5 (82) and shortest load stalls (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-23 Whisky (built on CrossOver 22.1.1 + Apple Game Porting Toolkit) integrates GPTK/D3DMetal with Wine in a managed bottle, reducing setup friction for unattended testing (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-23 lsfg-metal (namo-2938/lsfg-metal) adds Lossless Scaling AI frame generation (2x/3x/4x) for Wine games on macOS via a MoltenVK shim + Metal front end, hooking DXVK, vkd3d-proton, WineD3D-Vulkan, DXMT, D3DMetal and OpenGL renderers with fixed/adaptive pacing, a performance shader set and flow scale 0.25–1.0, tunable per bottle via LSFGM_MULTIPLIER, LSFGM_PERFORMANCE_MODE, LSFGM_FLOW_SCALE, LSFGM_PACING_MODE (https://github.com/namo-2938/lsfg-metal). (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- DXMT gives higher FPS and lower latency than D3DMetal on M1 Max for DirectX 11 games; use DXMT for 64-bit DirectX 11, D3DMetal for DirectX 12, and DXVK for 32-bit DirectX 10 and 11 games.  (src: https://portnaut.com/guides/dxmt-vs-d3dmetal-vs-dxvk/) (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-23 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[rosetta]]
