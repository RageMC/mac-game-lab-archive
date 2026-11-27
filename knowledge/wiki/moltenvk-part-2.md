---
type: tool
title: MoltenVK (Vulkan -> Metal): Part (2)
aliases: ["moltenvk-part-2"]
tools: ["d3dmetal", "metalsharp", "moltenvk", "notproton"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["oct29-late-mvk-wine-hang.md", "oct30-utm-d3dmetal-findings.md", "underlords-1046930.md", "lab/2054970/SWARM.md"]
---
# MoltenVK (Vulkan -> Metal): Part (2)

## Current
- MoltenVK command pools retain peak temp buffers; allocations >256KB create a full MTLBuffer never freed until pool destruction, causing memory growth (RDR2 grew to 8.5GB in 4 min with vkd3d) (src: oct29-late-mvk-wine-hang.md)
- metalsharp fix implements unpooled path for >256KB temp allocations plus 512MB shared reserve (MVKMTLBufferAllocation) (src: oct29-late-mvk-wine-hang.md)
- Our MoltenVK-enshrouded tree has identical structure: MVKCommandEncodingPool owns 3 MVKMTLBufferAllocator; MVKMTLBufferAllocationPool never frees MTLBuffers (only sets purgeable volatile) until command pool destruction (src: oct29-late-mvk-wine-hang.md)
- Wine macOS faults on foreign threads (libdispatch Metal/D3DMetal workers) lacking TEB cause save_context fault at 0x2f0 and infinite loop; highball-engine patch 0028 restores default signal action (src: oct29-late-mvk-wine-hang.md)
- Root cause in GravityMark D3D12 with >155k asteroids: Apple AGX residency-set NULL read at 0x14 (src: oct29-late-mvk-wine-hang.md)
- Mitigation for our tree: >256KB temp allocs should bypass pool, release in cmdbuffer completed handler, with 512MB shared reserve (src: oct29-late-mvk-wine-hang.md)
- MoltenVK geometry shaders must fetch vertices with bound stride/format; variables named sampler/array failed to compile. (src: oct30-utm-d3dmetal-findings.md)
- Dota Underlords (1046930) on NotProton reports Vulkan swapchain extensions present via MoltenVK. (src: underlords-1046930.md)
- VKD3D-Proton via MoltenVK often handles DX12 feature queries differently and may pass the check where D3DMetal fails. (src: lab/2054970/SWARM.md)
- Alternative backend path uses  with MoltenVK when D3DMetal is blocked. "Set ." (src: lab/2054970/SWARM.md)
- MVK_CONFIG_USE_RESIDENCY_SETS env var enables residency sets for MoltenVK. (src: lab/2054970/SWARM.md)
- MoltenVK 4.0b3 lacks MVK_CONFIG_USE_RESIDENCY_SETS, causing AtomicInt64OnDescriptorHeapResourceSupported query failure; newer builds add the toggle and fix the check. MVK_CONFIG_USE_RESIDENCY_SETS` toggle, so the capability query for `AtomicInt64OnDescriptorHeapResourceSupported` fails. Newer builds implement the missing residency‑set path, allowing the check to succeed." (src: lab/2054970/SWARM.md)
- Switching the DX12 backend to VKD3D‑Proton via  and `WINEDLLOVERRIDES=d3d12=n,b;d3d12core=n,b;dxgi=n,b` routes DX12→Vulkan→MoltenVK and may already report `AtomicInt64OnDescriptorHeapResourceSupported` without a D3DMetal update. "VKD3D-Proton translates DX12→Vulkan→MoltenVK and exposes a different feature set; it may already report `AtomicInt64OnDescriptorHeapResourceSupported` without needing a D3DMetal update." (src: lab/2054970/SWARM.md)
- Enabling Wine kernel‑space synchronization with  can reduce thread‑switch overhead and has yielded ~35 % FPS gains in comparable titles. " (add to launch options) ... `WINEMSYNC` reduces thread-switch overhead and has given ~35% FPS gains in similar titles (Crime Scene Cleaner)." (src: lab/2054970/SWARM.md)
- Forcing D3D12 feature level 12_2 via the registry (HKCU\Software\Wine\Direct3D" /v FeatureLevel /d 12_2 /f`) or `D3D12_FORCE_FEATURE_LEVEL=12_2` can satisfy games that reject the default feature level reported by D3DMetal on M1 Max. "`Force D3D12 feature level 12_2 via registry` ... The game may reject the default feature level D3DMetal reports. Explicitly advertising FL12_2 (which M1 Max supports) can satisfy the check without a tool update." (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[moltenvk]]
Related: [[d3dmetal]] [[dragons-dogma-2]] [[metalsharp]] [[moltenvk]] [[notproton]]
