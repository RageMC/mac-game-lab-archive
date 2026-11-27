---
type: tool
title: D3DMetal / GPTK: Part (8)
aliases: ["d3dmetal-part-8"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "moltenvk", "mullion"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/SWARM.md", "lab/2054970/SWARM.md", "lab/2054970/APPROACHES.md"]
---
# D3DMetal / GPTK: Part (8)

## Current
- Enabling kernel‑space sync for Wine with  reduces thread‑switch overhead on Apple‑silicon, giving a noticeable FPS boost in CPU‑bound sections (towns, AI). "`export WINEMSYNC=1` reduces thread‑switch overhead on Apple‑silicon, giving a noticeable FPS boost in CPU‑bound sections (towns, AI)." (src: lab/2054970/SWARM.md)
- D3DMetal fails to create 3‑D (volume) textures, logging  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- The installer crashes due to a missing WinRT assembly, reporting  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal rejects volume (3‑D) texture creation, logging  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal refuses allocation of a 3‑D texture format 98 (RGBA8 UNORM) at 512×512×1 with 7 mip levels, reporting  (src: lab/2054970/SWARM.md)
- MULLION_D3D12_METAL4=0 on Dragon's Dogma 2 main menu yields fps_avg 33.5, fps_min 0.4, p99 66.8 ms; prior run with same menu gave fps_avg 71.1, indicating Metal4-off is worse on the menu. (src: lab/2054970/APPROACHES.md)
- CodeWeavers' D3DMetal 2.0 announcement (2024-09-25) lists Dragon's Dogma 2 as compatible on Apple silicon, with no fps numbers provided. (src: lab/2054970/APPROACHES.md)
- No Mac fps benchmark for Dragon's Dogma 2 has been found yet. (src: lab/2054970/APPROACHES.md)
- VKD3D-Proton (MetalSharp fork) implements the full DX12 feature set on MoltenVK, including the atomic-int-on-descriptor-heap capability that D3DMetal 4.0b3 misses. (src: lab/2054970/SWARM.md)
- WINEMSYNC=1 reduces thread-switch overhead with ~35% FPS gain seen in similar CPU-bound titles. (src: lab/2054970/SWARM.md)
- D3D12_FORCE_FEATURE_LEVEL=12_2 and D3DM_FORCE_D3D12_OPTIONS* env vars force all D3D12_FEATURE_DATA_D3D12_OPTIONS queries to return true, bypassing capability gates. D3D12_FEATURE_DATA_D3D12_OPTIONS` queries to return true, bypassing the capability gate directly." (src: lab/2054970/SWARM.md)
- MVK_CONFIG_USE_RESIDENCY_SETS=1 may enable residency sets on D3DMetal builds that have the code path but gate it behind this toggle. (src: lab/2054970/SWARM.md)
- D3DMetal 4.0b4 or newer includes residency‑set support, enabling AtomicInt64OnDescriptorHeapResourceSupported. (src: lab/2054970/SWARM.md)
- CrossOver's DX12 bottle with the DirectX 12 toggle enabled uses a pre-configured MoltenVK+DXVK DX12 implementation that may satisfy capability checks out of the box, allowing the game to launch past the dialog, reach the title screen, and achieve playable FPS (≥30). WINEDEBUG=+d3d12,+dxgi` errors." (src: lab/2054970/SWARM.md)
- Disabling Steam Overlay via  prevents overlay hooks from interfering with DX12 initialization and capability queries in Wine, which can cause false "Unsupported graphics card" errors. "Disable Steam Overlay | Add  to launch options. | Overlay hooks can interfere with DX12 init and capability queries in Wine, causing false "Unsupported" errors. | Launch; dialog gone. Check `console_log` for overlay-related errors." (src: lab/2054970/SWARM.md)
- VKD3D‑Proton can be used as the DX12 translation layer instead of D3DMetal by setting  and `WINEDLLOVERRIDES="d3d12=n,b;d3d12core=n,b;dxgi=n,b"`, bypassing D3DMetal's capability reporting. "VKD3D‑Proton translates DX12 → Vulkan → MoltenVK directly, bypassing D3DMetal's capability reporting. It often exposes the missing `AtomicInt64` feature even when D3DMetal does not." (src: lab/2054970/SWARM.md)
- enables kernel‑space synchronization, reducing thread‑switch overhead and raising FPS ~20‑35% in CPU‑bound titles like DD2. " moves the Wine event‑loop into the kernel, cutting thread‑switch overhead and typically raising FPS by ~20‑35 % in similar titles." (src: lab/2054970/SWARM.md)
- Game process repeatedly exits with status 143 (SIGTERM), indicating external termination rather than a crash. (src: lab/2054970/SWARM.md)
- Reported performance metrics (fps_min 0.3, frame_ms_p99 50.06, main‑thread pause 586 ms) were captured on the menu screen, not during gameplay. (src: lab/2054970/SWARM.md)
- Mullion v103-lab fix (indirect resolver, 14 CPU-GPU syncs/frame) is in progress to address CPU-bound frame pattern. (src: lab/2054970/SWARM.md)
- Upgrading D3DMetal to version 4.0b4 or later with residency‑sets support may resolve the  capability failure. "Replace `d3d12.dll`, `d3d12core.dll`, `dxgi.dll` in the runner's `dxmt` folder with a build containing `MVK_CONFIG_USE_RESIDENCY_SETS` (commit f799fa19 or later)." (src: lab/2054970/SWARM.md)
- Setting  enables MoltenVK residency‑set handling for D3DMetal backends. "Add  to launch options (with D3DMetal backend)." (src: lab/2054970/SWARM.md)
- enables Wine kernel‑space sync, moving the event loop into the kernel to reduce thread‑switch overhead; in CPU‑bound town scenes it typically raises FPS by ~20‑35 % in similar titles. "DD2 is CPU‑bound in many town scenes.  moves the Wine event‑loop into the kernel, reducing thread‑switch overhead and typically raising FPS by ~20‑35 % in similar titles." (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Dragon's Dogma 2's installer requires the Windows.Foundation.UniversalApiContract (UWP APIs), which Wine/CrossOver lacks, causing a TypeLoadException and preventing launch. Windows.Foundation.UniversalApiContract` (UWP APIs), which Wine/CrossOver does not provide." (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[moltenvk]] [[mullion]]
