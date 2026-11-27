---
type: tool
title: KosmicKrisp (Mesa Metal Vulkan driver)
aliases: ["kosmickrisp", "kk", "KosmicKrisp"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "notproton"]
games: []
status: partial
updated: 2026-11-25
sources: ["knowledge/kosmickrisp-mach9-limits-nov17.md", "knowledge/kosmickrisp-ue5-nanite-timeout-nov17.md", "arclume-macrunner-nov17.md", "nvmac-x87sidecar-metalfx-nov20.md", "mac-gaming-new-finds-nov20.md", "maclauncher-kosmickrisp-vkd3d-nov21.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# KosmicKrisp (Mesa Metal Vulkan driver)

## Current
- UE5 DX12 games on the KosmicKrisp/MoltenVK lane can stall the GPU within ~40 frames (DrainSim, frames 8 and 38; UE "GPU timeout ... 5 seconds"). Open issue, cause unproven: suspected 64-bit image atomic lock spin (src: https://github.com/athei/mach9/issues/170).
- Workaround 1: launch with `-dpcvars=r.Nanite=0`. One run completed 1500 frames at 70 ms/frame. It turns Nanite off, so it is not a fix (src: https://github.com/athei/mach9/issues/170).
- Workaround 2: use D3DMetal instead of the KosmicKrisp lane. The same exe runs there at its 30 fps cap (src: https://github.com/athei/mach9/issues/170).
- The 32 timestamp-heap limit (`CreateQueryHeap E_OUTOFMEMORY` in UE5) is a separate bug. Fixed in athei/mesa a38146868c (shared device heaps); closed 2026-11-13; UE5 not run by the owner (src: https://github.com/athei/mach9/issues/106).
- Not verified on this Mac: no game run yet (lab/PAUSE on).
- threshold-wine-xr provides an OpenXR bridge using DXMT native Metal texture/shared event interfaces combined with KosmicKrisp Vulkan (unvalidated preview) (src: arclume-macrunner-nov17.md)
- The vk‑ngx‑metalfx layer (nivogli) uses KosmicKrisp to provide MetalFX MTL4FXTemporalScaler via the environment variable  (Mesa MR 46529). "<vk‑ngx‑metalfx (nivogli): NVIDIA‑ID Vulkan layer + stub nvngx.dll → MetalFX MTL4FXTemporalScaler via KosmicKrisp (MESA_KK_MFX=1, Mesa MR 46529).>" (src: nvmac-x87sidecar-metalfx-nov20.md)
- Enshrouded Vulkan NGX works with a non‑NVIDIA‑signed nvngx.dll (requires _nvngx.dll absent) (src: nvmac-x87sidecar-metalfx-nov20.md)
- vk‑ngx‑metalfx requires additional env vars NVLAYER_NVX, NGXSTUB_MFX, NGXSTUB_RATIO (src: nvmac-x87sidecar-metalfx-nov20.md)
- DOOM (2016) GOG launcher uses Wine plus KosmicKrisp on macOS 26+ (needs Metal 4), ships notarized, claims M5 Pro / M4 performance video (src: mac-gaming-new-finds-nov20.md)
- Upstream KosmicKrisp and MoltenVK cannot create a vkd3d-proton device; MacLauncher's adapted KK adds the missing features so D3D12 runs via vkd3d-proton in CrossOver/Sikarugir/WineCX (FL12_1, SM6.8 in performance mode), an alternative to D3DMetal. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- KK_EMULATION=performance,+depth_bounds is software depth bounds on M1 Max's Apple7/8 family (native on M5), +ray_tracing is compute emulation and slow; not conformant. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- Deferred background compute-pipeline builds plus a Mesa cache reduce stutter. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- borealis-fex-fix installs adapted KK by replacing libMoltenVK.dylib with a hash-verified shim in CX Preview 27.0.0.41073 ARM64 and NotProton FEX; update/reimport reverts it; tested only on M4 (Project Borealis Prologue, default profile hit a Metal command queue timeout). (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- CrossOver's win32u loads CX_LIBVULKAN when CX_ACTIVE_GRAPHICS_BACKEND=wined3d, enabling per-process KosmicKrisp driver selection via the wine-kosmickrisp launcher without impacting default MoltenVK behavior. (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK is deprecated by Khronos and recommends KosmicKrisp for Vulkan on Apple Silicon Macs (MoltenVK remains the recommendation for Intel Macs and iOS); KosmicKrisp ships a persistent Metal pipeline archive (shader cache) keyed on shader content that survives driver updates, so games stop recompiling shaders every launch (src: https://github.com/procrastinine/maclauncher-kosmickrisp) (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt KosmicKrisp render-pass merging: consecutive Vulkan render passes become encoders of a single Metal command buffer, cutting command buffers/frame ~120 → ~24 and boosting heavy‑scene FPS ~20 → 45–50 (src: inbox/SPEEDUP-VERIFIED.md)
- KosmicKrisp MTL4 allocator leak fix prevents memory growth from persisting across frames, keeping unified memory stable during long sessions (src: inbox/SPEEDUP-VERIFIED.md)
- Philip Turner’s metal‑benchmarks repository supplies detailed Apple GPU micro‑architecture data and a PC‑GPU (AMD/NVIDIA) performance baseline for fair‑comparison benchmarking (src: inbox/SPEEDUP-VERIFIED.md)
- The MLX Apple Silicon memory‑subsystem benchmark quantifies the cache‑to‑DRAM bandwidth penalty and GPU/NPU contention, helping size working sets to avoid unified‑memory contention (src: inbox/SPEEDUP-VERIFIED.md)
- KK_SPOOF_SMOOTH_LINES=1 reports smoothLines=true to avoid expensive line geometry shaders in CAD viewports; KK_CLAMP_VIEW_MISMATCH=1 clamps mismatched texel block sizes to prevent Metal texture-view assertion crashes (src: https://github.com/muradjabir/ZinkKrisp) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none)
- wolf-kosmickrisp merges consecutive render passes into one Metal command buffer, measured ~120 → ~24 command buffers per frame and combat FPS ~20 → 45–50 in heavy scenes (src: https://github.com/DmitriiTrifonov/wolf-kosmickrisp/blob/master/STATUS.md) (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-24 by inbox/SPEEDUP-VERIFIED.md

## Sources
- https://github.com/athei/mach9/issues/170
- https://github.com/athei/mach9/issues/106
- knowledge/kosmickrisp-ue5-nanite-timeout-nov17.md
- knowledge/kosmickrisp-mach9-limits-nov17.md
- arclume-macrunner-nov17.md
- nvmac-x87sidecar-metalfx-nov20.md
- mac-gaming-new-finds-nov20.md
- maclauncher-kosmickrisp-vkd3d-nov21.md
- inbox/SPEEDUP-VERIFIED.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[notproton]] [[shader-compile]]
