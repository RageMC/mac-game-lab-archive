---
type: tool
title: "Archive 2 of d3dmetal (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal-part", "d3dmetal", "dxmt", "metalsharp", "moltenvk", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-17
sources: ["new-wrappers-and-m1max-baselines-nov17.md", "LOCAL-INDEX.md", "research-nov17-r3-codeweavers-forum-leads.md", "crossover26-baseline.md", "lab/2054970/SWARM.md", "upscalers-on-mac.md", "memory-fixes-sc-offline-carx-nov17.md", "macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md", "ferry-engine-selection-nov17d.md", "swingby-patches-decanter-rules-nov17.md", "shadow-of-war-wows-nov17.md", "research-nov17-r7.md", "decanter-swingby-nov17.md"]
---
# "Archive 2 of d3dmetal (superseded and overflow)"

## Current
- [[d3dmetal-part]] - Part
- [[d3dmetal-part-2]] - Part (2)
- [[d3dmetal-part-3]] - Part (3)
- [[d3dmetal-part-4]] - Part (4)
- [[d3dmetal-part-5]] - Part (5)
- [[d3dmetal-part-6]] - Part (6)
- [[d3dmetal-part-7]] - Part (7)
- [[d3dmetal-part-8]] - Part (8)
- - new-wrappers-oct31-2026 wrappers do not add new Wine‑layer fixes; they simply bundle Wine 11 + GPTK4/D3DMetal + DXMT without additional fixes.  (src: new-wrappers-and-m1max-baselines-nov17.md) (src: new-wrappers-and-m1max-baselines-nov17.md)
- gptk4-agentic-notes: GPTK native Metal capture works; Wine/D3DMetal integration untested as of 2026-10-31. (src: LOCAL-INDEX.md)
- D3DMetal shader caching writes no persistent cache files, so DX12 UE5/Unity games recompile each launch. (src: LOCAL-INDEX.md)
- CrossOver 26 (released 2026-02) bundles Wine 11, D3DMetal 3.0 and DXMT v0.72 (D3D10/11/12); the Diablo IV / Epic / GOG Galaxy fixes came in 26.3. (src: research-nov17-r3-codeweavers-forum-leads.md) (src: crossover26-baseline.md)
- Varco adds AVX support, RTX spoofing, per-game optimizations for D3DMetal games. (src: LOCAL-INDEX.md)
- Newer D3DMetal binaries come from CodeWeavers GitHub releases. (src: lab/2054970/SWARM.md)
- Upscaler/"Unsupported graphics card" hook note. (src: upscalers-on-mac.md)
- GPU vendor/device spoofing (e.g. NVIDIA RTX 3080 10de:2204) can bypass vendor whitelists and M1 Max GPU checks; D3DMetal may reject the default Feature Level, forcing 12_1/12_2 satisfies the minimum. (src: lab/2054970/SWARM.md)
- Forcing native Wine D3D12 DLLs stops the game using its own stub, so translation goes via D3DMetal/VKD3D. (src: lab/2054970/SWARM.md)
- D3DMetal rejects 3D textures of DXGI formats 71, 72, 80, 98, 99 at d3d12_texture.cpp:230 with E_INVALIDARG (specific dimensions/mip levels), repeatedly. (src: lab/2054970/SWARM.md)
- Residency sets: `MVK_CONFIG_USE_RESIDENCY_SETS=1` may improve stability in D3DMetal 4.0b3 / newer D3DMetal. (src: lab/2054970/SWARM.md)
- VKD3D-Proton backend (`CX_GRAPHICS_BACKEND=vkd3d`, `WINEDLLOVERRIDES="d3d12=n,b;d3d12core=n,b;dxgi=n,b"`) bypasses D3DMetal capability reporting: DX12 -> Vulkan -> MoltenVK directly; reports the atomic-int-on-descriptor-heap capability D3DMetal's older build lacks. Needs a MetalSharp/VKD3D-Proton build in the runner (e.g. ~/.local/share/fex/vkd3d/). Validate with a fresh prefix: pass when dialog gone, UI appears, frames>0, optional DXVK_HUD=1. (src: lab/2054970/SWARM.md)
- Continued in [[d3dmetal-part-11]].
- D3DMetal 2.0 mistranslates half-precision in Unity URP Lit causing dark/corrupt metals; D3DMetal 3.0 (CX26) fixes this. (src: memory-fixes-sc-offline-carx-nov17.md)
- Unity 2022 IL2CPP calls a WinRT activation function Wine 11.x lacks; staging Proton WinRT DLLs works around it. (src: memory-fixes-sc-offline-carx-nov17.md)
- GPTK 4.0 beta 1 (WWDC26) implements a missing D3DMetal function that fixes 007 First Light boot crash. (src: memory-fixes-sc-offline-carx-nov17.md)
- D3DMetal regression with REengine games since ~Feb 2026 reported on CodeWeavers forum (unanswered). (src: memory-fixes-sc-offline-carx-nov17.md)
- MoltenVK 1.4.2 pools tessellation scratch buffers (3,700 buffers/5-6 GB -> 507/1.9 GB), reducing GPU memory from 8.5-9 GB to 5.0 GB. (src: memory-fixes-sc-offline-carx-nov17.md)
- mvkshim reports discrete GPU and emits empty pipelines when Apple compiler rejects water/particle shaders. (src: memory-fixes-sc-offline-carx-nov17.md)
- ROSETTA_ADVERTISE_AVX=1 on launcher path enables AVX for Rosetta games. (src: memory-fixes-sc-offline-carx-nov17.md)
- libwinegrid.dylib with WINEGRID=1 redirects mmap/munmap into 128 MB named memory objects, reducing 21 GB heap to ~19 GB (page-rounding fix for 16 KB Apple pages vs 4 KB Rosetta). "Fix  (DYLD_INSERT) redirects mmap/munmap in ntdll.so into 128 MB named memory objects (WINEGRID=1): 21 GB heap -> ~19 GB." (src: memory-fixes-sc-offline-carx-nov17.md)
- D3DMetal 4.0b2/b3 on macOS 27.0.1 hangs when the window is occluded, causing present to stop forever with the error . "<Failed to get drawable for HWND. Run with D3DM_NO_WINDOW=1>" (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- RuneScape: Dragonwilds runs only with D3DMetal selected in the bottle graphics settings; other graphics backends give a pink screen or crash. (src: research-nov17-r3-codeweavers-forum-leads.md)
- Unity 6 (UnityPlayer 6000.x) requires DXMT, D3DMetal fails due to missing interfaces. InitializeEngineGraphics failed\")" (src: swingby-patches-decanter-rules-nov17.md)
- D3DMetal 4 beta is the MetalSharp x86_64 Wine 11 build and requires macOS 27. (src: ferry-engine-selection-nov17d.md)
- Ferry’s DX9 fix claims to speed up games that heavily copy the screen. (src: ferry-engine-selection-nov17d.md)
- Middle-earth: Shadow of War on CX26 (M3) shows invisible enemy models (only particles visible); bug predates CX26 as CX25 previews on M1/M4 also show occasional heads. (src: shadow-of-war-wows-nov17.md)
- World of Warships build 15.8 blocks execution via platform64.dll getHostVersionFromWine detecting  in ntdll wine_get_host_version. "World of Warships build 15.8: platform64.dll getHostVersionFromWine -> ntdll wine_get_host_version detects  and blocks." (src: shadow-of-war-wows-nov17.md)
- Wargaming has ended macOS support for World of Warships. (src: shadow-of-war-wows-nov17.md)
- MHW on CrossOver 26 shows GPU vendor misdetect (AMD mode) and command-buffer timeouts on D3DMetal; spoofing vendor/device ID via a D3DMetal env var is only an unconfirmed idea to test on NotProton. (src: research-nov17-r7.md)
- <Decanter per-game runtime/renderer chooser rule>  (src: decanter-swingby-nov17.md) (src: decanter-swingby-nov17.md)
- <Decanter rule for Unity 6>  (src: decanter-swingby-nov17.md) (src: decanter-swingby-nov17.md)
- <Decanter rule for DXVK version>  (src: decanter-swingby-nov17.md) (src: decanter-swingby-nov17.md)
- <Decanter fallback for garbled 3D>  (src: decanter-swingby-nov17.md) (src: decanter-swingby-nov17.md)
- D3DMetal lacks ID3D11Multithread, requiring WineD3D for video playback. (src: decanter-swingby-nov17.md)
- Unity 6 il2cpp load failures only run on the DXMT backend. (src: decanter-swingby-nov17.md)
- DXVK 2.x/3.x need Vulkan 1.3 features absent in MoltenVK, so DXVK 1.10.3 is the default Vulkan choice. (src: decanter-swingby-nov17.md)
- For black or garbled 3D output, try DXVK 1.10.3 then fallback to WineD3D. (src: decanter-swingby-nov17.md)
- Unity 6 (UnityPlayer 6000.x) only works with DXMT; D3DMetal lacks ID3D11Fence, ID3D11Multithread, D3D11On12 causing initialization failure. InitializeEngineGraphics failed\")" (src: swingby-patches-decanter-rules-nov17.md)
- For Unity (IL2CPP/Mono), Unreal, Godot 64‑bit games, D3DMetal (GPTK) is the default backend; D3D12 is used only if D3D12/D3D12Core.dll (Agility SDK) is present beside the executable. (src: swingby-patches-decanter-rules-nov17.md)

## Superseded
- superseded 2026-11-17 by research-nov17-r3-codeweavers-forum-leads.md: CrossOver 26 includes D3DMetal for D3D10/11/12 via DXMT and D3DMetal, fixing Diablo IV and Epic/GOG Galaxy issues. (src: crossover26-baseline.md) (src: LOCAL-INDEX.md)
- Engine selection heuristic: Ferry selects D3DMetal for 64‑bit D3D11/12 games, Mach9 for DX9/10, 32‑bit DX11, Vulkan, Mullion for OpenGL/Clickteam, and Wine Staging for old 32‑bit installers. (src: ferry-engine-selection-nov17d.md) - superseded 2026-11-17 by swingby-patches-decanter-rules-nov17.md

## Sources
- Main page: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal-part]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[moltenvk]] [[notproton]] [[rosetta]]
