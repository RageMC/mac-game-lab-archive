---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (8) archive
aliases: ["dragons-dogma-2-part-8"]
tools: ["d3dmetal", "dxmt", "metalsharp", "moltenvk", "mullion", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/RESEARCH.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "lab/2054970/APPROACHES.md", "knowledge/lab-input-keys.md", "dd2-b1-b2-atomic64-fastpath-nov08.md", "lab/2054970/SWARM.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "dd2-mullion-env-knobs-nov09.md", "dd2-benchmark-baseline-search-nov10.md", "dd2-installer-winrt-typeload-nov10.md", "memory-upkeep-nov10.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (8) archive

## Current
- InstallerMessage.exe references WinRT contract Windows.Foundation.UniversalApiContract v14, which is missing in Wine, causing a TypeLoadException (2026‑11‑10) " v14." (src: dd2-installer-winrt-typeload-nov10.md)
- The bundled wine‑mono 11.3.0 lacks Windows.Foundation.UniversalApiContract and Windows.Media.* assemblies, so the required WinRT types are unavailable (2026‑11‑10) . (src: dd2-installer-winrt-typeload-nov10.md)
- The InstallerMessage helper is non‑blocking and only shows a codec info dialog; its failure does not affect game rendering or FPS (2026‑11‑10) (src: dd2-installer-winrt-typeload-nov10.md)
- 2026-11-10 (src: memory-upkeep-nov10.md)
- Spoof GPU Vendor/Device ID to NVIDIA RTX 3080 (10de:2204) to bypass the  check. "Spoofing an NVIDIA RTX 3080 (`10de:2204`) often forces Wine/DXVK to report higher feature levels or bypass vendor-specific whitelists that block the M1 Max." (src: lab/2054970/SWARM.md)
- Force native Wine D3D12 DLLs via WINEDLLOVERRIDES to avoid the game's stub DLL. d3d12.dll` (Agility SDK). Without forcing native Wine DLLs, the game may use its own stub which fails feature checks." (src: lab/2054970/SWARM.md)
- Enable MoltenVK residency sets with MVK_CONFIG_USE_RESIDENCY_SETS=1 for D3DMetal 4.0b3 compatibility. (src: lab/2054970/SWARM.md)
- Apply dappermint/winecx-gptk#25 patch to ntdll.dll to fix SwitchToFiber/ConvertThreadToFiber crashes on Rosetta. SwitchToFiber`/`ConvertThreadToFiber` issues on Rosetta, this patch resolves the thread-specific data clash." (src: lab/2054970/SWARM.md)
- Upgrade D3DMetal to ≥ 4.0b4 because the game queries AtomicInt64OnDescriptorHeapResourceSupported, and the newer build reports this capability as TRUE. (src: lab/2054970/SWARM.md)
- Switch the DX12 translation path to VKD3D‑Proton by setting  and overriding the native DLLs (`d3d12=n,b;d3d12core=n,b;dxgi=n,b`). "VKD3D‑Proton translates DX12 → Vulkan → MoltenVK directly, bypassing D3DMetal’s capability reporting. If the failure is specific to D3DMetal’s caps, VKD3D may report the required feature as present." (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3D12‑to‑Metal translation refuses many texture allocations (formats 98, 99, 71, 72, 80) for 3‑D textures of various sizes, causing texture creation failures. (src: lab/2054970/SWARM.md)
- Set Wine Direct3D registry entries to spoof NVIDIA RTX 3080: VideoPCIVendorID=0x10DE, VideoPCIDeviceID=0x2204, VideoMemorySize=8192 MB, FeatureLevel=0x00000003. HKCU\\Software\\Wine\\Direct3D\" /v VideoPCIVendorID   /t REG_DWORD /d 0x10DE /f   # NVIDIA" (src: lab/2054970/SWARM.md)
- The game launches without an  dialog, reaches the title screen, and logs ≥ 30 fps in the opening town; the debug log shows `AtomicInt64OnDescriptorHeapResourceSupported = TRUE`. "no  dialog, the game reaches the title screen, and `game‑lab.py` logs FPS (≥ 30 fps in the opening town)." (src: lab/2054970/SWARM.md)
- WINEDEBUG=+d3d12` that the backend reports `FeatureLevel=12_1` (or higher)." (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- main` branch) from the CodeWeavers/MetalSharp repo." "<Download the latest D3DMetal release (≥ 4.0b4 or the current `main` branch) from the CodeWeavers/MetalSharp repo.>" (src: lab/2054970/SWARM.md)
- system32`) – `d3d12.dll`, `d3d12core.dll`, `dxgi.dll`." "<Replace the three DLLs in the FEX/DXMT directory (or the Wine prefix `system32`) – `d3d12.dll`, `d3d12core.dll`, `dxgi.dll`." (src: lab/2054970/SWARM.md)
- D3D12 texture allocation fails with  for 3D textures across formats 71, 72, 80, 98, 99 at various sizes (512×512 to 1024×1024) "PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" (src: lab/2054970/SWARM.md)
- Game process exits with status 143 (SIGTERM) after the WinRT TypeLoadException, confirmed by runner log (src: lab/2054970/SWARM.md)
- Minimum FPS recorded is 0.3 fps, and the measurement was on the menu screen (OCR: START GAME), not gameplay : 0.3" – the minimum frame‑rate dropped to 0.3 fps" "stage_note": "last screenshot is a menu (OCR: START GAME); fps was measured on the menu, not gameplay" (src: lab/2054970/SWARM.md)
- Critical section wait timeout in ntdll sync: thread 0284 blocked by 0280 for 60 seconds ?" wait timed out in thread 0284, blocked by 0280, retrying (60 sec)" (src: lab/2054970/SWARM.md)
- Test with fresh prefix: pass if dialog gone, UI appears, frames>0; optionally set DXVK_HUD=1 to confirm DX12 feature level frames>0`.  <br>‑ **Optional**: set `DXVK_HUD=1` and confirm the HUD shows a DX12 feature" (src: lab/2054970/SWARM.md)
- DD2 is CPU-bound in towns WINEMSYNC=1` reduces thread-switch overhead and has shown ~35 % FPS gains in similar titles (Crime Scene Cleaner)." (src: lab/2054970/SWARM.md)
- Verify MoltenVK residency sets fix by launching with  and `CX_GRAPHICS_BACKEND=d3dmetal`, then check `WINEDEBUG=+d3d12` for `AtomicInt64OnDescriptorHeapResourceSupported` returning true; success = dialog gone, game runs. "Launch; check `WINEDEBUG=+d3d12` for `AtomicInt64OnDescriptorHeapResourceSupported` returning true. Success = dialog gone, game runs." (src: lab/2054970/SWARM.md)
- Each Mullion tool switch triggers a game 'Compiling shaders' pass where the first try times out at 600 s; scene_timeout >=1500 is required. (src: mullion-main-ac4b287-nov10.md)
- None of the lab's atomic64 (lock table / UMax) changes are covered by upstream Mullion commits. (src: mullion-main-ac4b287-nov10.md)
- Mullion ac4b287 built for x86_64 only; aarch64 not built (recipe is x86_64 only). (src: mullion-main-ac4b287-nov10.md)
- Lab patches (11 files) re-applied on ac4b287 in new worktree ~/src/mullion-ac4b287; conflicts only in airconv_public.h (both sides set AIRCONV_VERSION 102; local set to 103) and tests/d3d12/meson.build. git apply --3way`: 9 files clean; conflicts only in airconv_public.h (both sides set AIRCONV_VERSION 102; local set to 103 so caches of upstream-102 and local-102 never collide) and tests/d3d12/meson.build (took upstream's list; the local diff only differed by a test list, d3d12_vbraster.cpp does not exist in the tree)." (src: mullion-main-ac4b287-nov10.md)

## Superseded
- Moved verbatim to [[dragons-dogma-2-part-9]].

## Sources
- see [[dragons-dogma-2]]
Related: [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[moltenvk]] [[mullion]] [[rosetta]]
