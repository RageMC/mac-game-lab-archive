---
type: tool
title: D3DMetal / GPTK: Part (6)
aliases: ["d3dmetal-part-6"]
tools: ["d3dmetal", "dxmt", "moltenvk", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["winemac-input-steam-ipc-alloy.md", "witcher3-gggmac-metalfx.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "lab/1040200/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# D3DMetal / GPTK: Part (6)

## Current
- CX27 winemac.so (x86_64 and arm64) still has the warp discard; arm64 offsets 0x7170 (str d0,[x19,#0x128] -> nop 1f2003d5) and 0x71ec (mov w2,#0x6000 -> #0, 02008052). (src: winemac-input-steam-ipc-alloy.md)
- D3DMetal provides an NGX bridge DLL that can replace the stock Wine nvngx.dll placeholder to enable MetalFX (DLSS) support. (src: witcher3-gggmac-metalfx.md)
- Steam client hangs with no window under Wine builds whose C:\windows\Fonts is empty; copying Wine's fonts into C:\windows\Fonts resolves the hang. (src: wrapper-fixes-oct2026b.md)
- Setting RetinaMode=N and LogPixels=96 in the Wine registry avoids incorrect Retina scaling on M1 Macs. (src: wrapper-fixes-oct2026b.md)
- D3DMetal requires a GFXT host interface (windows, events, registry, allocation, swapchains); current stubs only support cross-process shared resources. (src: wrapper-fixes-oct2026b.md)
- Recommended backend mapping: use D3DMetal for DirectX 12 games, DXMT for DirectX 10/11, and DXVK for DirectX 9. (src: wrapper-fixes-oct2026b.md)
- Unwine's 120 fps mode forces DXMT games that request 60 Hz to run at 120 fps, improving performance on M1 GPUs. (src: wrapper-fixes-oct2026b.md)
- Black Myth: Wukong hangs during loading when run with D3DMetal (D3D12) on Apple Silicon (M1 Air). (src: wrapper-fixes-oct2026b.md)
- D3DMetal 4.0b3 does not expose  because residency-sets are disabled; newer builds expose the flag. "DD2 queries , a capability that older 4.0b3 D3DMetal does **not** expose because residency‑sets are disabled. Newer builds expose the flag, letting the check pass." (src: lab/2054970/SWARM.md)
- can force the residency-set flag in some D3DMetal builds when `CX_GRAPHICS_BACKEND=d3dmetal`. "Some D3DMetal builds expose the flag only when the env‑var is set." (src: lab/2054970/SWARM.md)
- VKD3D-Proton backend () often reports a fuller feature set than D3DMetal. "VKD3D‑Proton translates DX12 → Vulkan → MoltenVK and often reports a fuller feature set than D3DMetal." (src: lab/2054970/SWARM.md)
- reduces thread-switch overhead on Apple Silicon, raising FPS ~20-35% in CPU-bound sections. "Reduces thread‑switch overhead on Apple‑silicon; in CPU‑bound sections (towns) it can raise FPS by ~20‑35 % and may prevent time‑outs that abort the game after the graphics check." (src: lab/2054970/SWARM.md)
- ntdll patch for Fiber-TSD clash (dappermint/winecx-gptk #25) fixes crashes on Apple Silicon. SwitchTo`" (src: lab/2054970/SWARM.md)
- CX_GRAPHICS_BACKEND=dxmt avoids Unity D3D11 failure; D3DMetal may be faster on Unity deferred/HDRP passes. (src: lab/1040200/APPROACHES.md)
- Whisky-proven Baldur's Gate 3 path on Rosetta runner uses D3DMetal + ESync +  with GPTK 4.0b3. "the Whisky-proven BG3 path is D3DMetal + ESync + bg3_dx11.exe" (src: lab/1086940/APPROACHES.md)
- Steam Overlay interferes with DX12 initialization and capability queries, causing false  errors; workaround is `GAMEOVERLAYENABLED=0`. "Steam Overlay hooks can interfere with DX12 initialization and capability queries, causing false 'Unsupported' errors." (src: lab/2054970/SWARM.md)
- Highest-priority experiments for  are upgrading D3DMetal and GPU spoofing; VKD3D is fallback if D3DMetal is fundamentally broken. "Experiments 1 & 2 are the highest priority as they directly address the 'Unsupported graphics card' block. Experiment 3 is a strong fallback if D3DMetal is fundamentally broken." (src: lab/2054970/SWARM.md)
- int/winecx-gptk#25 ntdll.dll prefix patch resolves SwitchToFiber/ConvertThreadToFiber crashes on Rosetta SwitchToFiber`/`ConvertThreadToFiber` issues on Rosetta, this patch resolves the TSD mismatch." (src: lab/2054970/SWARM.md)
- Upgrading D3DMetal to a newer build (≥ 4.0b4) adds residency‑set support and proper handling of AtomicInt64OnDescriptorHeapResourceSupported queries. (src: lab/2054970/SWARM.md)
- Switching the DX12 translation backend to VKD3D‑Proton bypasses D3DMetal caps and can satisfy Direct3D feature checks on Apple Silicon. (src: lab/2054970/SWARM.md)
- Enabling Wine kernel‑space sync with WINEMSYNC=1 can improve CPU‑bound performance on M1 Max for games like Dragon's Dogma 2. (src: lab/2054970/SWARM.md)
- Forcing all D3D12 feature‑option queries to return true via environment variables can bypass unsupported‑feature dialogs. (src: lab/2054970/SWARM.md)
- Set  for games offering DLSS — Mac Game Porter enables this by default; maps DLSS upscaling requests to Apple's MetalFX upscaler, giving free upscaling without needing NVIDIA hardware — raises FPS at same visual quality on D3DMetal games "Performance : D3DM_ENABLE_METALFX=1 (DLSS upscaling requests go to MetalFX, where the game offers DLSS), esync, and the Unreal first-run Epic preset is lowered to High." (src: inbox/SPEEDUP-VERIFIED.md)
- Route per-game runtime choice: GPTK for games, Wine Staging for launchers — Carafe and BEER both pair GPTK Wine (with D3DMetal) for graphics-heavy games and Wine Staging (Gcenx builds) for Chromium-based launchers like Steam — avoids the launcher crash problem while keeping D3DMetal for games bottles"), pairs each one with the right Wine build (Apple GPTK for graphics-heavy games, Wine Staging for modern Chromium-based launchers like Steam)." (src: inbox/SPEEDUP-VERIFIED.md)
- Dragon's Dogma 2 exits with status 143, causing the Wine prefix to be killed. (src: lab/2054970/SWARM.md)
- A termination signal (SIGTERM) is received, causing the Wine prefix to shut down prematurely. (src: lab/2054970/SWARM.md)
- D3DM_FORCE_D3D12_OPTIONS1=1 (and related options) forces AtomicInt64 to return true regardless of hardware support, bypassing DD2's initial capability check. (src: lab/2054970/SWARM.md)
- WINEMSYNC=1 improves CPU-bound stutter in DD2 town areas and may prevent secondary thread-synchronization crashes. (src: lab/2054970/SWARM.md)
- D3DMetal's texture creation fails with E_INVALIDARG for 3D textures, as shown by log  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal refuses allocation of 3D textures with DXGI format 98 (BC7_UNORM), e.g.,  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- occurs when texture metadata population fails due to invalid parameters from allocation refusal. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- 2026‑11‑08 D3DMetal/DXMT refuses allocation of a 3‑D texture with DXGI format 98 (512×512×1, 7 mip levels) causing texture creation failures. (src: lab/2054970/SWARM.md)
- (https://github.com/lutris/lutris/wiki/How-to:-VKD3D) (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]] [[rosetta]]
