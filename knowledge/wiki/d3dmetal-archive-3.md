---
type: tool
title: "Archive 3 of d3dmetal (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "metalsharp", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-20
sources: ["swingby-patches-decanter-rules-nov17.md", "round-nov17-1300-saturation.md", "https://github.com/athei/mach9/issues/105", "kosmickrisp-mach9-limits-nov17.md", "knowledge/wiki/d3dmetal-archive-2.md", "shader-cache-warmers.md", "jwe3-d3dmetal4-heap-nov17.md", "mac-wine-discovery-nov17.md", "steam-wine11-dxvk-gk2-nov17.md", "starrupture-supermarket-mac-nov17.md", "inbox/SPEEDUP-VERIFIED.md", "distiller-gamehub-recipes-nov17.md", "gptk4-m1-no-gain-nov20.md", "mavrik-deadlock-mac-nov20.md"]
---
# "Archive 3 of d3dmetal (superseded and overflow)"

## Current
- 32‑bit Windows games require mainline Wine 11 + DXVK 1.10.3; GPTK 32‑bit cannot use its bundled GStreamer, resulting in no video support. (src: swingby-patches-decanter-rules-nov17.md)
- Ren'Py and RPG Maker NW.js (2D Chromium/SDL) should use WineD3D rather than DXVK or D3DMetal. (src: swingby-patches-decanter-rules-nov17.md)
- For non‑modern games, the recommended stack is Wine + DXVK 1.10.3; newer DXVK versions need Vulkan 1.3 features not present in MoltenVK. (src: swingby-patches-decanter-rules-nov17.md)
- CX27 (released June 2026) is Apple-Silicon-only and requires 64-bit bottles. (src: round-nov17-1300-saturation.md)
- FX Steam Launcher claims DXMT achieves 117 fps vs DXVK 41 fps on M1 Max macOS 27 in Death's Door. (src: round-nov17-1300-saturation.md)
- No independent KosmicKrisp + DXVK-under-Wine benchmark exists yet. (src: round-nov17-1300-saturation.md)
- bmy/bbport-mac PS4 port on M4 is GPU-bound by per-draw cost (650-740 draws/frame) at ~23 fps using FSR3.1. (src: round-nov17-1300-saturation.md)
- vkd3d-proton crashes when using D3D12_HEAP_FLAG_SHARED on the KosmicKrisp (KK) backend, causing an immediate termination of the game process.  (src: https://github.com/athei/mach9/issues/105) (src: kosmickrisp-mach9-limits-nov17.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-2]] (src: knowledge/wiki/d3dmetal-archive-2.md)
- Stutter on first visit is caused by translating shaders on the fly and the translator cannot compile offline. (src: shader-cache-warmers.md)
- The Ori shader warmer replays recorded D3D11 pipeline states through D3DMetal to pre‑compile every shader ahead of time. (src: shader-cache-warmers.md)
- The warmer writes its output into the shared Metal cache used by all CrossOver bottles, not a per‑game cache. (src: shader-cache-warmers.md)
- Using the warmer requires D3DMetal to be enabled in the bottle and a CrossOver bottle with Ori installed in the default Steam path. (src: shader-cache-warmers.md)
- D3DMetal 4 (GPTK 4 beta) returns E_NOTIMPL from ID3D12Device::OpenExistingHeapFromAddress, causing Jurassic World Evolution 3 to hang. (src: jwe3-d3dmetal4-heap-nov17.md)
- Using macOS 27.2 beta with CrossOver 26.3 works around the D3DMetal 4 heap regression for Jurassic World Evolution 3. (src: jwe3-d3dmetal4-heap-nov17.md)
- CrossOver 26 (Feb 2026) ships Wine 11.0 with built‑in D3DMetal 3.0, proving D3DMetal can be grafted onto Wine 11. (src: mac-wine-discovery-nov17.md)
- GPTK cask Wine 7.7 64‑bit Steam crashes in builtin bcrypt.dll; the older 32‑bit client crashes on its web UI. (src: steam-wine11-dxvk-gk2-nov17.md)
- StarRupture on CrossOver Preview 26 with D3DMetal crashes DX12 with a D3D12RHI assert and runs DX11 at only 9‑12 fps. (src: starrupture-supermarket-mac-nov17.md)
- Supermarket Together on CrossOver 26.0 using D3D_METAL achieved a median 220 fps at ULTRA 2560×1440 on an M4 Max 48 GB Mac, rated . "CrossOver 26.0, D3D_METAL, M4 Max 48 GB, ULTRA 2560x1440, median 220 fps, rated \"VERY GOOD\"." (src: starrupture-supermarket-mac-nov17.md)
- MythicApp (open-source) implements a custom Apple Game Porting Toolkit launcher enabling Windows DX9‑12 games on macOS without CrossOver, supporting multiple storefronts. (src: inbox/SPEEDUP-VERIFIED.md)
- StarRupture has no native macOS version. (src: starrupture-supermarket-mac-nov17.md)
- Lab check on 2026-11-17 found no evidence the user owns StarRupture (Steam app 1631270): no appmanifest, no librarycache entry, no sharedconfig/localconfig entry, no license-cache match, no ~/Games folder. (src: starrupture-supermarket-mac-nov17.md)
- Wine 10.14 introduces an experimental Metal backend and includes vkd3d 1.17 with shared‑memory support. (src: mac-wine-discovery-nov17.md)
- Highball launcher provides an all‑in‑one package installing Wine, DXMT, D3DMetal and DXVK on macOS, and automatically blocks anti‑cheat games. (src: mac-wine-discovery-nov17.md)
- MoonTheRipper’s RipperMoonKit is a GPTK‑based toolkit targeting Elden Ring on macOS, enabling D3D12 translation via Metal. (src: mac-wine-discovery-nov17.md)
- MetalSharp project advertises support for running Windows games on macOS via its own Metal translation layer, though its compatibility remains unverified. (src: mac-wine-discovery-nov17.md)
- A community DXGI proxy DLL for Arma Reforger returns DXGI_ERROR_NOT_FOUND when D3DMetal reports zero display modes, working around the zero‑mode issue. (src: mac-wine-discovery-nov17.md)
- GTA V Legacy on M2 Pro 16 GB using DXMT requires  (D3D10.1) in settings.xml to avoid black outlines and dark textures seen in the DX11 path. "DX_Version=1 (D3D10.1) in settings.xml is clean" (src: distiller-gamehub-recipes-nov17.md)
- For GTA V Legacy on DXMT, setting  in dxmt.conf fixes black effects, while `preciseDivide=True` is required for itrproj pixel-shader link failures. "d3d11.sampleNaNToZero=True fixes black effects; defuseFma=False; strictMath no help; preciseDivide=True for itrproj pixel-shader link failures" (src: distiller-gamehub-recipes-nov17.md)
- DXMT cannot read a Windows-path ; a Unix path must be used instead. "DXMT can't read a Windows-path DXMT_CONFIG_FILE; use unix path." (src: distiller-gamehub-recipes-nov17.md)
- GameHub hub-rules.txt recommends  and `dxgi=dxmt` as default backend mappings. "default d3d9=mtld3d, dxgi=dxmt." (src: distiller-gamehub-recipes-nov17.md)
- For Zero Hour, GameHub recommends setting  and `d3d11.metalSpatialUpscaleFactor=1.40625`. "Zero Hour DXMT_METALFX_SPATIAL_SWAPCHAIN=1 + d3d11.metalSpatialUpscaleFactor=1.40625" (src: distiller-gamehub-recipes-nov17.md)
- Rockstar Launcher.exe requires  with `WINE_D3D_CONFIG=renderer=gl` because it needs D3D10.1, which DXMT lacks. "Rockstar Launcher.exe -> wined3d + WINE_D3D_CONFIG=renderer=gl (needs D3D10.1, DXMT lacks it)" (src: distiller-gamehub-recipes-nov17.md)
- DXMT is a Metal‑based Direct3D 10/11 translation layer for macOS Wine, avoiding MoltenVK and reducing GPU driver overhead on the M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Apple’s Game Porting Toolkit 4 supplies an evaluation environment and Metal Shader Converter for Windows games, enabling offline shader conversion and eliminating runtime Metal shader compilation stutter on the M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK can be obtained from the Vulkan SDK at runtime and packaged into the .app, avoiding building MoltenVK on non‑Apple platforms. (src: inbox/SPEEDUP-VERIFIED.md)
- GPTK4 on M1-class chips provides no FPS gain over GPTK2, sometimes 2 FPS lower. (src: gptk4-m1-no-gain-nov20.md)
- Expected performance gains from GPTK4 are limited to Apple Silicon generations M3, M4, M5 and later. (src: gptk4-m1-no-gain-nov20.md)
- Reports of up to +66% FPS increase for GTA V / Wukong with GPTK4 are unverified for M1 chips and likely chip‑dependent. (src: gptk4-m1-no-gain-nov20.md)
- For M1 Max, do not anticipate FPS improvements from GPTK4 alone; further D3DMetal testing is required. (src: gptk4-m1-no-gain-nov20.md)
- macOS 28 will retain Rosetta support only for older, unmaintained games. (src: gptk4-m1-no-gain-nov20.md)
- D3D12 support via D3DMetal is available in camsteinberg/mavrik-engine using DXMT built from source with two patches. (src: mavrik-deadlock-mac-nov20.md)

## Superseded
- D3DMetal cannot be grafted onto Wine 11, so DXVK‑macOS 1.10.3 is used for D3D11 games. (src: steam-wine11-dxvk-gk2-nov17.md) - superseded 2026-11-17 by mac-wine-discovery-nov17.md

## Sources
- Main page: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[metalsharp]] [[moltenvk]] [[rosetta]]
