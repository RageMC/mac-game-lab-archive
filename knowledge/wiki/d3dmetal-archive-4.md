---
type: tool
title: "Archive 4 of d3dmetal (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "rosetta"]
games: []
status: partial
updated: 2026-11-21
sources: ["distiller-gamehub-recipes-nov17.md", "knowledge/wiki/d3dmetal-archive-3.md", "inbox/SPEEDUP-VERIFIED.md", "research-mac-repos-nov20.md", "https://github.com/Starry-Sky-Federation/ssf-play", "knowledge/wiki/d3dmetal-archive-4.md", "wrapper-runtime-pins-nov20.md", "new-mac-wine-projects-nov20.md", "m1max-comparison-class-nov20.md", "https://github.com/mozin751/dxmt-neural-net", "kelter-layers-nov20.md", "https://illgaming.net/how-i-got-counter-strike-2-running-at-60-fps-on-a-macbook-air-m1-using-crossover/"]
---
# "Archive 4 of d3dmetal (superseded and overflow)"

## Current
- Watch_Dogs.exe requires  to prevent a Ubisoft overlay hang. "Watch_Dogs.exe dll_overrides=overlay64=d (Ubisoft overlay hang)" (src: distiller-gamehub-recipes-nov17.md)
- nullfx/distiller-recipes for Guild Wars and Guild Wars 2 use plain winehq+DXVK, not D3DMetal or DXMT. (src: distiller-gamehub-recipes-nov17.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-3]] (src: knowledge/wiki/d3dmetal-archive-3.md)
- Need for Speed Underground 2 has a native macOS port that runs at a smooth 60 FPS on Apple Silicon, eliminating the need for Wine/D3DMetal translation. (src: inbox/SPEEDUP-VERIFIED.md)
- The mac-gaming-ports repository provides ready‑made Wine + D3DMetal recipes for running Windows Steam games on Apple Silicon Macs without requiring Steam or a CrossOver license. (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-18>  (quote checked against the page) (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver 26 includes a bottle‑wide auto‑selection of DXMT/D3DMetal/DXVK/Wine and enables DLSS via MetalFX for DXMT/D3DMetal, requiring the game's DLSS setting. (src: inbox/SPEEDUP-VERIFIED.md)
- Warframe's macOS wrapper (Javiergptrd/warframe-macos-wrapper) reports DXMT ~60 fps Medium on an M4 Mac mini; D3DMetal support has not yet been play‑tested. (src: research-mac-repos-nov20.md)
- DXMT_ENABLE_NVEXT=1 enables translation of NVIDIA DLSS SuperResolution to Apple's MetalFX Temporal Scaler on Apple Silicon, boosting upscaling FPS without changing in‑game resolution.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Cellar builds per‑game bottles that combine a Wine runner with a chosen graphics‑translation backend (Apple D3DMetal or DXVK→MoltenVK) based on a community profile database.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- nvngx‑on‑metalfx (DLSS to MetalFX, including DLSS‑G to MetalFX frame interpolation).  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Porting Kit bundles Sikarugir-based Wine + Apple D3DMetal for native Metal rendering on M1 Max. Steambuild 32/64bit Metal."" (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK caches pipeline state by default to reduce stuttering. (src: inbox/SPEEDUP-VERIFIED.md)
- Wine's built-in state cache for D3D9 via Nine provides near-zero CPU overhead. (src: inbox/SPEEDUP-VERIFIED.md)
- WINEDLLOVERRIDES= configures DLL loading order for DXMT. "Normally setting environment variable WINEDLLOVERRIDES="dxgi,d3d11,d3d10core=n,b;" should be enough." (src: inbox/SPEEDUP-VERIFIED.md)
- osxEQL embeds a Wine runtime (CrossOver source) optimized for Apple Silicon with DXMT. (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK_PERF_EVENTS=1 enables VK_EXT_debug_utils for performance marker translation. (src: inbox/SPEEDUP-VERIFIED.md)
- ROSETTA_X87_PATH pointing to a bundled runtime_loader can prevent FFX/X-2 from launching under Wine/CrossOver on M1 Max; removing or correctly setting the variable restores launch (2026-11-20). (src: inbox/SPEEDUP-VERIFIED.md)
- x87 accelerator (athei's x87sidecar) delivers ~16× faster x87 micro-benchmark in 32-bit Wine processes: 3419 ms → 215 ms, critical for 32-bit titles (CoD BO2, MW3)  (src: https://github.com/Starry-Sky-Federation/ssf-play) (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK config VK_SEMAPHORE_SUPPORT_STYLE=2 with SPECIALIZED_QUEUE_FAMILIES=1 reduces GPU frame time from ~140ms to ~60-70ms in Vulkan games under Rosetta 2 on M1 Max (2026-11-20). (src: inbox/SPEEDUP-VERIFIED.md)
- Diablo II: Resurrected hangs on launch with D3DMetal due to unsupported flags 0x41 in NtCreateThreadEx; adding DXMT_ALLOW_CROSS_PROCESS_SWAPCHAIN=1 stops the Battle.net crash (2026-11-20). (src: inbox/SPEEDUP-VERIFIED.md)
- Deleting the macOS Metal shader cache at ~/Library/Caches/com.apple.metal frees 500 MB–4 GB and clears stale compiled shaders; games recompile on next launch, improving stability when switching translation layers on M1 Max (2026-11-20). (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-4]] (src: knowledge/wiki/d3dmetal-archive-4.md)
- A source-level check of WineForge 0.6.0.9 (Wine 11.22) commits for NX/x87 fixes would require a clone, which has not been done.  (src: wrapper-runtime-pins-nov20.md) (src: wrapper-runtime-pins-nov20.md)
- <2026-11-20>  (quote checked against the page) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-3]] (src: knowledge/wiki/d3dmetal-archive-3.md)
- D3DMetal (Apple Game Porting Toolkit) runs DirectX 11 and 12 on Mac GPU (2026-11-20) (src: inbox/SPEEDUP-VERIFIED.md)
- Wacmin adds Wine/D3DMetal/DXMT backend support for Windows-only games on M1 Max (unverified, 2026-11-20) (src: inbox/SPEEDUP-VERIFIED.md)
- Mafia (2002) runs at about 60 fps on M1 with Mach9 plus a d3d8.dll frame-limit proxy and a vblank helper; Mach9 is the athei engine (D3D9 on Metal, Wine built in). (src: new-mac-wine-projects-nov20.md)
- Resident Evil Requiem on M3 Max CrossOver 26 ~70 fps 1080p default; M1/M2 crash at launch (notebookcheck, RE Requiem article). Open: is it a GPTK4/Metal feature gap on M1 (try DXMT/older D3DMetal)? (src: m1max-comparison-class-nov20.md)
- No M1 Max + CrossOver 26 + GPTK4 same-settings benchmark exists in public search (3 rounds today) (src: m1max-comparison-class-nov20.md)
- Build DXMT natively for Apple Silicon with  flag to port DX11 games without Wine translation overhead "In order to do this run the following commands after cloning the repository ./configure.sh --native meson setup --native-file build-osx.txt -Ddxmt_native=true -Dnative_llvm_path=toolchains/llvm-darwin build meson compile -C build" (src: https://github.com/mozin751/dxmt-neural-net) (src: inbox/SPEEDUP-VERIFIED.md)
- ROSETTA_ADVERTISE_AVX=1 (unset, never 0) enables AVX under Rosetta 2; CrossOver sets by default; Rosetta treats any value as "on". (src: inbox/SPEEDUP-VERIFIED.md)
- Ferry automatically selects the translation engine per game, using D3DMetal for DX11/12, Mach9 for DX9/Vulkan, and Mullion for OpenGL (src: inbox/SPEEDUP-VERIFIED.md)
- The mac-game-porter launcher template enables D3DM_ENABLE_METALFX=1 to translate DLSS to MetalFX, and sets ROSETTA_ADVERTISE_AVX=1 and WINEESYNC=1 (src: inbox/SPEEDUP-VERIFIED.md)
- Mythic's WineInterface container defaults to msync=true, retinaMode=true, windowsVersion=win11, scaling=192, and avx2=true (src: inbox/SPEEDUP-VERIFIED.md)
- Kelter pauses D3DMetal under Wine 11 because Steam crashes: Apple's dxgi.dll starts a thread in steam.exe that crashes macOS (Kelter's own note, not lab-verified) (src: kelter-layers-nov20.md)
- Prefer DXVK over D3DMetal/DXMT for D3D11 games on M1; illgaming CS2 test shows  (src: https://illgaming.net/how-i-got-counter-strike-2-running-at-60-fps-on-a-macbook-air-m1-using-crossover/) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Fallout audio/stuttering/slowdown can be fixed by patching the main executable's non-self-modifying decoder; the x87sidecar test (ROSETTA_X87_PATH variable) may improve performance on similar stuttering games (2026-11-20). (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-20 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[mullion]] [[rosetta]]
