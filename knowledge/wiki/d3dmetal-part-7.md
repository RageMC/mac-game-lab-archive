---
type: tool
title: D3DMetal / GPTK: Part (7)
aliases: ["d3dmetal-part-7"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/SWARM.md", "lab/2054970/RESEARCH.md", "LOCAL-INDEX.md"]
---
# D3DMetal / GPTK: Part (7)

## Current
- D3DMetal/DXMT cannot allocate 3‑D textures of format 98, refusing the request and emitting a warning. (src: lab/2054970/SWARM.md)
- D3DMetal works for Dragon's Dogma 2 (report says worked yes) (src: lab/2054970/RESEARCH.md)
- Newer D3DMetal builds (≥4.0b4 or master) include the  toggle to enable residency-set support for `AtomicInt64OnDescriptorHeapResourceSupported`. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal 4.0b3 lacks the  toggle, causing `AtomicInt64OnDescriptorHeapResourceSupported` to return false and triggering "Unsupported graphics card" errors. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Setting  with a newer D3DMetal build reports the capability correctly and bypasses the GPU check. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- CrossOver uses  to select the D3DMetal backend. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal 4.0b3 lacks the  toggle required for DD2. "The current 4.0b3 build lacks the  toggle, so the query fails and the game aborts." (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- VKD3D-Proton bypasses D3DMetal capability reporting and exposes the full DX12 1.2 feature set on Apple Silicon.  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal 4.0b3 lacks residency-set logic (MVK_CONFIG_USE_RESIDENCY_SETS) required for the AtomicInt64 feature check, causing  dialog; newer 4.0b4+ or main branch includes this support. "The current 4.0b3 build lacks the residency-set logic required for the AtomicInt64 check. A newer build should correctly report this capability." (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3D12-to-Metal translation refuses 3D (volume) texture allocation for DXGI formats 71, 72, 80, 98, 99, returning E_INVALIDARG from GetResourceAllocationInfo and PopulateWMTTextureInfo.  "warn: PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Setting  enables the residency‑set path, allowing the `AtomicInt64OnDescriptorHeapResourceSupported` query to succeed in GPTK 4.0b3. "the capability query for `AtomicInt64OnDescriptorHeapResourceSupported` fails. Newer builds implement the missing residency‑set path, allowing the check to succeed." (src: lab/2054970/SWARM.md)
- D3DMetal/DXMT refuses to allocate 3D (volume) textures for several DXGI formats (71, 72, 80, 98, 99), causing  errors during texture creation. "warn:  PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Dragon's Dogma 2 launcher crashes with a .NET  because the Windows Runtime contract assembly `Windows.Foundation.UniversalApiContract` is missing in Wine. "System.TypeLoadException: Could not load type of field 'InstallerMessage.Form1+<CodecCheck>d__14:<codecQuary>5__2' (3) due to: Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null' or one of its dependencies." (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal 4.0b4 (or main-branch) adds residency-set support via the  toggle. "Upgrade D3DMetal to a build that includes residency‑set support (≥ 4.0 b4 or main‑branch)" (src: lab/2054970/SWARM.md)
- VKD3D-Proton bypasses D3DMetal by translating DX12→Vulkan→MoltenVK, avoiding the residency-set/AtomicInt64 check. (src: lab/2054970/SWARM.md)
- enables kernel-space synchronization, reducing thread-switch overhead and yielding ~30% FPS gains in CPU-bound titles. " moves the Wine event‑loop into the kernel, reducing thread‑switch overhead. DD2 is CPU‑bound in towns; this setting has shown ~30 % FPS gains in similar titles" (src: lab/2054970/SWARM.md)
- D3DMetal 4.0b3 lacks residency-set support; DD2 queries this cap and newer builds expose the missing feature. (src: lab/2054970/SWARM.md)
- VKD3D-Proton on MoltenVK implements the full DX12 feature set differently and may pass the cap check D3DMetal fails. (src: lab/2054970/SWARM.md)
- MoltenVK residency sets can be enabled via environment variable . "Enable MoltenVK residency sets via env " (src: lab/2054970/SWARM.md)
- D3D12 graphics pipeline compilation occurs at runtime causing stutter (0.3 ms per pipeline). (src: lab/2054970/SWARM.md)
- Forcing all D3D12_OPTIONS queries true via  and `D3DM_FORCE_D3D12_OPTIONS=1 … D3DM_FORCE_D3D12_OPTIONS8=1` bypasses the specific cap check. "Forces every `D3D12_FEATURE_DATA_D3D12_OPTIONS` query true, bypassing the specific cap check." (src: lab/2054970/SWARM.md)
- Spoofing an RTX 3080 (VendorID 0x10de, DeviceID 0x2204) often bypasses DD2's  capability gate. "DD2 checks ; spoofing a known-supported RTX 3080 often bypasses the capability gate." (src: lab/2054970/SWARM.md)
- Set CX_GRAPHICS_BACKEND=vkd3d to use VKD3D‑Proton as the DX12 translation layer. (src: lab/2054970/SWARM.md)
- Override d3d12, d3d12core, and dxgi to the built‑in VKD3D implementation via WINEDLLOVERRIDES. d3d12=n,b;d3d12core=n,b;dxgi=n,b\"" (src: lab/2054970/SWARM.md)
- Enable kernel‑space synchronization with WINEMSYNC=1 to reduce CPU bottleneck and achieve ~40 ms frame time. (src: lab/2054970/SWARM.md)
- D3DMetal shader caching in DX12 UE5 games and Unity titles shows no persistent file generation, leaving compilation performance unoptimized across launches. (src: LOCAL-INDEX.md)
- D3DMetal/DXMT rejects 3D texture (volume texture) allocation with  in `PopulateWMTTextureInfo` at `d3d12_texture.cpp:230` across multiple DXGI formats (71, 72, 80, 98, 99). "PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" — the translation layer (DXMT/D3DMetal) rejects volume texture allocation. (src: lab/2054970/SWARM.md)
- Resource allocation refused for 3D textures (dimension 3) in formats 71, 72, 80, 98, 99 at sizes up to 1024×1024×1 with up to 8 mip levels. (src: lab/2054970/SWARM.md)
- Compute pipelines split into partial dispatches on D3DMetal/DXMT, indicating potential serialization/performance loss. (src: lab/2054970/SWARM.md)
- Using VKD3D‑Proton instead of D3DMetal bypasses the latter’s incomplete capability reporting, eliminating the  dialog and allowing the game to run (any FPS > 0). "VKD3D‑Proton translates DX12 → Vulkan → MoltenVK directly, bypassing D3DMetal’s incomplete capability reporting." (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]]
