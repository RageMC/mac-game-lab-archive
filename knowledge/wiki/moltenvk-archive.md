---
type: tool
title: "Archive 1 of moltenvk (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "metalsharp", "moltenvk-part", "moltenvk", "mullion"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-20
sources: ["lab/2054970/SWARM.md", "watch-recheck-nov10.md", "watch-recheck-nov10b.md", "mullion-fsr3-legalize-and-ipv4opts-nov15.md", "lab/2054970/APPROACHES.md", "lab/526870/SWARM.md", "inbox/SPEEDUP-VERIFIED.md", "knowledge/kk-vs-moltenvk-enshrouded-gfxr.md", "lab/1771300/SWARM.md", "watch-recheck-nov19.md", "mach9-capture-triton-dxr-nov16.md", "kosmickrisp-gpu-capture-nov17.md", "watch-recheck-nov17.md", "mac-wine-discovery-nov17.md", "gh-issues-sweep-nov17.md", "https://github.com/KhronosGroup/MoltenVK/pull/2891", "watch-moltenvk-macgamefix-nov17.md", "https://github.com/KhronosGroup/MoltenVK/pull/2904", "decanter-swingby-nov17.md", "vkd3d-crossover-and-detroit-fixes-nov17.md"]
---
# "Archive 1 of moltenvk (superseded and overflow)"

## Current
- [[moltenvk-part]] - Part
- [[moltenvk-part-2]] - Part (2)
- Setting MVK_CONFIG_USE_RESIDENCY_SETS=1 enables MoltenVK residency sets, potentially adding missing D3DMetal 4.0b3 support. "" (src: lab/2054970/SWARM.md)
- D3DMetal 4.0b3 lacks residency set support, which can be enabled via MoltenVK environment variable. "" (src: lab/2054970/SWARM.md)
- Upgrading D3DMetal to version 4.0b4 or later adds MoltenVK residency‑set support, enabling the AtomicInt64OnDescriptorHeapResourceSupported query. AtomicInt64OnDescriptorHeapResourceSupported` (a residency‑set‑related capability). A newer build implements the missing query, allowing the check to pass." (src: lab/2054970/SWARM.md)
- The residency toggle may enable the feature without a full D3DMetal upgrade if supported by current MoltenVK/D3DMetal. (src: lab/2054970/SWARM.md)
- Items 1, 4, 5 are pure registry/env changes and fast to test. (src: lab/2054970/SWARM.md)
- Item 2 requires obtaining newer D3DMetal binaries from CodeWeavers GitHub releases. (src: lab/2054970/SWARM.md)
- Item 3 needs a VKD3D-Proton/MetalSharp build in the runner; if not present, it's a tool update. (src: lab/2054970/SWARM.md)
- Performance tweaks like  are already covered by sweeps and are secondary to unblocking the GPU check. "Performance tweaks (, etc.) are already covered by sweeps and are secondary to unblocking the GPU check." (src: lab/2054970/SWARM.md)
- MoltenVK PR #2897 implements batch indirect‑count conversion, raising BeamNG FPS from 10.97 to 23.4.  (src: watch-recheck-nov10.md) (src: watch-recheck-nov10.md)
- MoltenVK PR #2898 adds indirect command buffer support for ≥129‑entry indexed indirect counts.  (src: watch-recheck-nov10.md) (src: watch-recheck-nov10.md)
- MoltenVK latest official release remains version 1.4.2 as of 2026‑11‑10. (src: watch-recheck-nov10b.md)
- Not a contradiction (oversee 2026-11-15): 1.4.2 is still the latest release; main at 5189f8de is ~1.4.3 unreleased, 58 commits past v1.4.2. (src: mullion-fsr3-legalize-and-ipv4opts-nov15.md)
- Only PR #2853 has been closed without merging, addressing use‑after‑free bugs. (src: watch-recheck-nov10b.md)
- PRs #2900‑2902 (fence wakeups, pipeline cache libs, useResources) are still open and unmerged, so no new functionality to cherry‑pick. (src: watch-recheck-nov10b.md)
- Enshrouded runs at 60.4 fps with MoltenVK (PR #2841) vs 27.6 fps with KK.  (src: lab/2054970/APPROACHES.md) (src: lab/2054970/APPROACHES.md)
- Setting MVK_CONFIG_SYNCHRONOUS_QUEUE_SUBMITS=1 enables MoltenVK synchronous queue submits (src: lab/526870/SWARM.md)
- Apple's Metal Shader Converter (MSC) combined with DirectXShaderCompiler enables fast D3D12‑to‑Metal conversion, cutting shader compile stalls and first‑frame latency. (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion v0.5+ stores compiled Metal pipelines beside the shader cache, allowing reuse on subsequent launches and reducing compile time from 5–18 ms to 0.1–0.2 ms per pipeline. (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion's flight recorder writes its log at a clean exit to ~/Library/Logs/Mullion, aiding GPU‑error diagnostics. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting MULLION_AIRCONV_SKIP=cbuffer-bounds skips constant‑buffer bounds checks, boosting FPS (e.g., Starfield from 13.3 FPS to 16 FPS) with no visible glitches. (src: inbox/SPEEDUP-VERIFIED.md)
- VKD3D‑Proton‑MacOS MoltenVK fixes required for DXVK 3.1 on Metal include workgroup sizes from LocalSizeId, runtime‑sized descriptor arrays, compute shaders with groupshared memory, geometry pipelines without multisample state, and geometry shader limits. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting VK_ICD_FILENAMES to MoltenVK's icd.json enables Vulkan via MoltenVK on macOS. "" (src: lab/1771300/SWARM.md)
- Setting VK_LAYER_PATH to the explicit layer directory allows MoltenVK layers to be discovered. "" (src: lab/1771300/SWARM.md)
- Continued in [[moltenvk-part-4]].
- MoltenVK PR #2771 remains open as of 2026-11-19, with no merge or release beyond version 1.4.2. (src: watch-recheck-nov19.md)
- mach9 adds compatdb capture keys vulkan_capture=true and metal_capture=true for GPU tracing, integrated into Wine/Mesa/DXMT forks. (src: mach9-capture-triton-dxr-nov16.md)
- KosmicKrisp Metal GPU capture is enabled via MESA_KK_GPU_CAPTURE=1, which captures from device creation to destruction.  (src: kosmickrisp-gpu-capture-nov17.md) (src: kosmickrisp-gpu-capture-nov17.md)
- MESA_KK_GPU_CAPTURE_IMMEDIATELY is absent in the current Homebrew Mesa 26.3.0 build and should not be used.  (src: kosmickrisp-gpu-capture-nov17.md) (src: kosmickrisp-gpu-capture-nov17.md)
- KosmicKrisp capture directory defaults to Xcode if MESA_KK_GPU_CAPTURE_DIRECTORY is unset.  (src: kosmickrisp-gpu-capture-nov17.md) (src: kosmickrisp-gpu-capture-nov17.md)
- KosmicKrisp integrates Vulkan 1.4 conformance into Mesa as of July 2026, requiring Metal 4 and Apple silicon hardware.  (src: mac-wine-discovery-nov17.md) (src: mac-wine-discovery-nov17.md)
- Setting DXVK_SHADER_CACHE_PATH persists DXVK's internal shader cache across lab runs, eliminating startup hitching.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Persisting Vulkan VkPipelineCache blobs to disk serializes compilation artifacts across runs, converting startup hitching into a file read.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Run Metal/Vulkan apps in Release build with Metal API Validation and GPU Frame Capture disabled to ensure benchmarked fps matches PC-GPU benchmarks.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK issue #2054 reports Detroit: Become Human crashes on startup with a null dereference at offset +0xc0 in the Vulkan driver DLL; not yet analysed. (src: gh-issues-sweep-nov17.md)
- PR #2891  (src: https://github.com/KhronosGroup/MoltenVK/pull/2891) (src: watch-moltenvk-macgamefix-nov17.md)
- PR #2904  (src: https://github.com/KhronosGroup/MoltenVK/pull/2904) (src: watch-moltenvk-macgamefix-nov17.md)
- MoltenVK lacks Vulkan 1.3 features required by DXVK 2.x/3.x, making DXVK 1.10.3 the default Vulkan backend.  (src: decanter-swingby-nov17.md) (src: decanter-swingby-nov17.md)
- DXVK 2.x/3.x need Vulkan 1.3 features MoltenVK lacks, so DXVK 1.10.3 is the default Vulkan choice. (src: decanter-swingby-nov17.md)
- Swingby‑dxvk 2.4.1 includes MoltenVK patches. (src: decanter-swingby-nov17.md)
- CrossOver bundles MoltenVK 1.2, older than the official 1.4.2 release. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)

## Superseded
- MoltenVK is currently the better choice for Enshrouded on M1 Max. (src: knowledge/kk-vs-moltenvk-enshrouded-gfxr.md) - superseded 2026-11-08 by inbox/SPEEDUP-VERIFIED.md
- KosmicKrisp has slower compute dispatches compared to MoltenVK. (src: knowledge/kk-vs-moltenvk-enshrouded-gfxr.md) - superseded 2026-11-08 by inbox/SPEEDUP-VERIFIED.md
- MoltenVK PR #2771 (WIP Metal ray query/RT) and #2842 (VK_EXT_mesh_shader) are open as of 2026-11-17, not merged, and the latest official release remains version 1.4.2. (src: watch-recheck-nov17.md) - superseded 2026-11-19 by watch-recheck-nov19.md

## Sources
- Main page: [[moltenvk]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[kosmickrisp]] [[metalsharp]] [[moltenvk-part]] [[moltenvk]] [[mullion]] [[shader-compile]]
