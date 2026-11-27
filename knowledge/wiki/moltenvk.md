---
type: tool
title: MoltenVK (Vulkan -> Metal)
aliases: ["moltenvk"]
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "rosetta"]
games: []
status: partial
updated: 2026-11-26
sources: ["knowledge/rosetta-bound-finals-and-pacing-oct31.md", "knowledge/kosmickrisp-vs-moltenvk-perf.md", "knowledge/kk-vs-moltenvk-enshrouded-gfxr.md", "knowledge/wine-builds-kosmickrisp.md", "knowledge/varmint-vm-eso-patcher.md", "knowledge/moltenvk.md", "knowledge/enshrouded.md", "knowledge/nectarine-engine.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "oct29-late-mvk-wine-hang.md", "oct30-utm-d3dmetal-findings.md", "underlords-1046930.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/SWARM.md", "watch-recheck-nov10.md", "watch-recheck-nov10b.md", "lab/2054970/APPROACHES.md", "lab/526870/SWARM.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md", "watch-recheck-nov13b.md", "mullion-fsr3-legalize-and-ipv4opts-nov15.md", "archive/lab-junk/--help-20261115/SWARM.md", "speedup-triage-nov15-1745.md", "watch-recheck-nov17.md", "mach9-capture-triton-dxr-nov16.md", "kosmickrisp-gpu-capture-nov17.md", "mac-wine-discovery-nov17.md", "gh-issues-sweep-nov17.md", "watch-moltenvk-macgamefix-nov17.md", "decanter-swingby-nov17.md", "vkd3d-crossover-and-detroit-fixes-nov17.md", "round-nov17-1300-saturation.md", "kosmickrisp-mach9-limits-nov17.md", "watch-recheck-nov19.md", "research-mac-repos-nov20.md", "watch-recheck-nov21.md", "maclauncher-kosmickrisp-vkd3d-nov21.md", "i76-everywhere-eval-nov24.md", "mac-wine-finds-nov24.md"]
---
# MoltenVK (Vulkan -> Metal)

## Current
Subtopic pages (moved verbatim, sources unchanged):
- Older facts and superseded claims moved to [[moltenvk-archive]] (src: knowledge/wiki/moltenvk-archive.md)
- Disable OpenMP on macOS builds for MoltenVK to avoid libomp.dylib runtime dependency and cut launch-time dylib resolution and version skew (src: inbox/SPEEDUP-VERIFIED.md)
- <MoltenVK>  (src: https://github.com/AlpyneDreams/d8vk/issues/76) (src: inbox/SPEEDUP-VERIFIED.md)
- <MoltenVK> apple" ) behind the same public API, and the MoltenVK portability code is gone from the Vulkan backend." (src: https://github.com/DirkEngine/DirkEngine/pull/131) (src: inbox/SPEEDUP-VERIFIED.md)
- <MoltenVK>  (src: https://github.com/Vita3K/Vita3K/pull/4370) (src: inbox/SPEEDUP-VERIFIED.md)
- <MoltenVK>  (src: https://github.com/joshan-kana/UTM/pull/47) (src: inbox/SPEEDUP-VERIFIED.md)
- Selective fast math for compute shaders only via MVK_PERF_MATH_MODE=compute-fast keeps vertex/fragment shaders on safe math while enabling fast math for compute kernels where Enshrouded spends most GPU time; tathatvama reports  on M5 Max with no black screen unlike full fast math "compute-fast : Fast math for compute kernels (this includes MoltenVK's own tessellation kernels)." (src: inbox/SPEEDUP-VERIFIED.md)
- Opt out of queue-wide residency set when allocations exceed ~13.7 GiB wired via MVK_CONFIG_USE_RESIDENCY_SETS=0; above threshold each submit evicts/rewires (3.4× slower); Stray 2.3–2.9 → 8.7–8.8 FPS (3.8×), Game 1 +6.3% on M4 Pro 24 GB " (src: inbox/SPEEDUP-VERIFIED.md)
- On Apple Silicon through MoltenVK, software HMMA via subgroup shuffles is ~5x slower than RADV; shared-memory staging reduces Kokiri Forest pass from 43ms to 5.5ms (14→30 fps) on M6; arithmetic unchanged, only memory layout differs (2026-11-22 verified) (src: inbox/SPEEDUP-VERIFIED.md)
- MVK_HIDE_VULKAN_SYMBOLS=1 lets you build MoltenVK with Vulkan static call symbols (vk*) hidden to avoid library linking conflicts when statically bound to a Vulkan loader that exports identical symbols. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT translates DirectX 10/11 directly to Metal in one step, while DXVK+MoltenVK requires two steps (DXVK→Vulkan→MoltenVK); Portnaut benchmarks Assassin's Creed III Remastered at ~60 fps on M4 Pro via DXMT (src: inbox/SPEEDUP-VERIFIED.md)
- Patched DXVK 2.3.1 relaxes Vulkan features Metal lacks (nullDescriptor, geometryShader, transformFeedback, robustBufferAccess2, shaderCullDistance), reaches FEATURE_LEVEL_11_0 on MoltenVK, and enables Skyrim AE and other D3D11 games (src: inbox/SPEEDUP-VERIFIED.md)
- (src: https://github.com/The-Sequence/aero-on-apple-silicon) (src: inbox/SPEEDUP-VERIFIED.md)
- Set MVK_ALLOW_METAL_EVENTS=0 and MVK_ALLOW_METAL_FENCES=1 (or both 0 for CPU semaphore emulation) on M1 Max to avoid the MoltenVK 1.1.5/1.1.6  regression that crashes DXVK games "setting the following in my Crossover environment lets stock MVK 1.1.6 (without my patches) start properly on M1 without the “GPU Lost” errors: “MVK_ALLOW_METAL_EVENTS” = “0” “MVK_ALLOW_METAL_FENCES” = “1”" (src: inbox/SPEEDUP-VERIFIED.md)
- Serialize Vulkan pipeline caches to disk with  at shutdown and reload with `vkCreatePipelineCache()` at startup so MoltenVK skips SPIR-V→MSL shader conversion on subsequent launches "If you have a lot of shaders, you can dramatically improve shader loading time by using the standard Vulkan pipeline cache feature, to serialize shaders and store them in MSL form offline." (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK caches  and `MTLComputePipelineState` objects to prevent frame stutters when converting dynamic Vulkan pipelines into immutable Metal states "Because Metal compiles pipeline states ahead of time, MoltenVK retains a cache of these pipelines to prevent frame stutters when converting dynamic Vulkan pipeline definitions into immutable Metal states." (src: inbox/SPEEDUP-VERIFIED.md)
- Use  / `vkCreatePipelineCache()` to save pipeline binary data to disk between application runs, avoiding repeated shader compilation "The big advantage of a pipeline cache is that the pipeline state can be saved to a file to be used between runs of an application, eliminating some of the costly parts of creation." (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[moltenvk-archive-3]] (src: knowledge/wiki/moltenvk-archive-3.md)
- Wine Devel 11.18 (x86-64 via Rosetta 2) bundles MoltenVK and libvulkan, eliminating separate MoltenVK install and version mismatch (src: inbox/SPEEDUP-VERIFIED.md)
- dgVoodoo 2.78.2 Glide → DXVK → MoltenVK → Metal worked and looked best for old Glide games but was parked because every launch re-pays a MoltenVK shader compile that cannot be persisted (src: i76-everywhere-eval-nov24.md)
- GPTK Patcher Tool (macprotips) swaps MoltenVK alongside GPTK/DXMT in CrossOver 25/26/Preview 27 and runs Doom/Wolf II via MoltenVK, duplicating CrossOver instead of patching in place (src: mac-wine-finds-nov24.md)
- MoltenVK is deprecated by Khronos and recommends KosmicKrisp for Vulkan on Apple Silicon Macs, while MoltenVK remains the recommendation for Intel Macs and iOS (2026-11-24 verified) (src: inbox/SPEEDUP-VERIFIED.md)
- (src: https://github.com/FEX-Emu/FEX/blob/main/CMakeLists.txt) (src: inbox/SPEEDUP-VERIFIED.md)
- (2026-11-24 verified) Patched MoltenVK + Metal ray tracing is experimental/unmerged, not an installable driver; path-traced Doom 2 via patched MoltenVK runs 43.8 FPS (800p) / 51.7 FPS (450p internal) on M4 Max versus 90 FPS at 450p on Intel Arc A770 with the same renderer, showing Apple Silicon Metal RT works but trails a comparable PC GPU and requires an unmerged MoltenVK PR plus a Doom 2 IWAD. (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK 1.4.2 with MVK_CONFIG_VK_SEMAPHORE_SUPPORT_STYLE=2 fixes DX12 freezes in Wine games by providing proper cross-queue semaphore support (src: inbox/SPEEDUP-VERIFIED.md)
- ash-molten enables static linking with MoltenVK, eliminating environment variables and allowing single-binary deployment (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK over MoltenVK via CrossOver ran Witcher 3, Sekiro and Dark Souls solidly on an M1 MacBook Air (2026-11-26 verified) (src: inbox/SPEEDUP-VERIFIED.md)
- Geometry shaders break on MoltenVK, e.g. Outer Wilds (2026-11-26 verified) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- knowledge/rosetta-bound-finals-and-pacing-oct31.md
- knowledge/kosmickrisp-vs-moltenvk-perf.md
- knowledge/kk-vs-moltenvk-enshrouded-gfxr.md
- knowledge/wine-builds-kosmickrisp.md
- knowledge/varmint-vm-eso-patcher.md
- knowledge/moltenvk.md
- knowledge/enshrouded.md
- knowledge/nectarine-engine.md
- knowledge/mullion-and-new-wrappers-oct2026d.md
- oct29-late-mvk-wine-hang.md
- oct30-utm-d3dmetal-findings.md
- underlords-1046930.md
- inbox/SPEEDUP-VERIFIED.md
- lab/2054970/SWARM.md
- watch-recheck-nov10.md
- watch-recheck-nov10b.md
- lab/2054970/APPROACHES.md
- lab/526870/SWARM.md
- lab/1771300/SWARM.md
- lab/2322010/SWARM.md
- watch-recheck-nov13b.md
- mullion-fsr3-legalize-and-ipv4opts-nov15.md
- archive/lab-junk/--help-20261115/SWARM.md
- speedup-triage-nov15-1745.md
- watch-recheck-nov17.md
- mach9-capture-triton-dxr-nov16.md
- kosmickrisp-gpu-capture-nov17.md
- mac-wine-discovery-nov17.md
See also: [[apple-gpu-tbdr-and-dxvk-hang-diagnosis]]
See also: [[kcd2-eula-key-and-guard-window-layer]]
See also: [[swarm-search-site-operator-fix-nov15]]
- gh-issues-sweep-nov17.md
- watch-moltenvk-macgamefix-nov17.md
- decanter-swingby-nov17.md
- vkd3d-crossover-and-detroit-fixes-nov17.md
- round-nov17-1300-saturation.md
- kosmickrisp-mach9-limits-nov17.md
- watch-recheck-nov19.md
- research-mac-repos-nov20.md
- watch-recheck-nov21.md
- maclauncher-kosmickrisp-vkd3d-nov21.md
- i76-everywhere-eval-nov24.md
- mac-wine-finds-nov24.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[rosetta]] [[shader-compile]]
