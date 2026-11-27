---
type: tool
title: "Archive 4 of crossover (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-24
sources: ["inbox/SPEEDUP-VERIFIED.md", "https://illgaming.net/how-i-got-counter-strike-2-running-at-60-fps-on-a-macbook-air-m1-using-crossover/", "gptk4-graft-and-winemac-mrs-nov21.md", "lightscale-elite-mac-nov21.md", "knowledge/wiki/crossover-archive-3.md", "knowledge/wiki/crossover-archive-4.md", "https://github.com/dttdrv/magevk", "https://github.com/ChilledEther/mac-crossover-fixes"]
---
# "Archive 4 of crossover (superseded and overflow)"

## Current
- MythicApp's Codable Settings struct defines CrossOver bottle configuration defaults: metalHUD=false, msync=true, retinaMode=true, dxvk=false, dxvkAsync=false, windowsVersion=win11, scaling=192, avx2=true (macOS 15+). (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver bottles can be version-controlled with git for reproducible setups; APFS clones provide memory-efficient prefix diffs. (src: inbox/SPEEDUP-VERIFIED.md)
- Prefer DXVK over D3DMetal/DXMT for D3D11 games on M1; illgaming CS2 test shows  while D3DMetal falls apart in heavy fights and DXMT stutters first few rounds (src: https://illgaming.net/how-i-got-counter-strike-2-running-at-60-fps-on-a-macbook-air-m1-using-crossover/) (src: inbox/SPEEDUP-VERIFIED.md)
- CodeWeavers forum reports (unofficial, CXPatcher-style): GPTK 4.0 beta 1/2 D3DMetal grafted into CrossOver 26.2/26.3 fixes 007 First Light startup crash (missing D3DMetal function, E_NOTIMPL) and Jurassic World Evolution 3 (aborts ~2 s under stock D3DMetal 3.0). (src: gptk4-graft-and-winemac-mrs-nov21.md)
- CrossOver 26 baseline components: D3DMetal 3.0, DXMT 0.72, vkd3d 1.18. (src: gptk4-graft-and-winemac-mrs-nov21.md)
- Apple forum 842758 documents D3DMetal Cmd+Tab out of fullscreen D3D11 crash (FindClosestMatchingMode modes[count-1]) with a workaround. (src: gptk4-graft-and-winemac-mrs-nov21.md)
- Wine upstream MR9049 (winemac: GL window minimized Metal assertion) approved but merge unconfirmed; MR9579 (macOS main thread as Wine system thread) draft as of Aug 2026; MR10419 reports Steam crash-restart on macOS (Apr 2026). (src: gptk4-graft-and-winemac-mrs-nov21.md)
- M1 Max delivers up to 400GB/s memory bandwidth (2× M1 Pro, ~6× M1), relevant for GPU-intensive games in CrossOver bottles (src: inbox/SPEEDUP-VERIFIED.md)
- Enable MVK_ALLOW_METAL_FENCES=1 in CrossOver bottles to re-enable MTLFence for VkSemaphore; Apple Gaming Wiki notes  for many games "MoltenVK 1.1.7+ has disabled Semaphore, it should be re-enabled to dramatically improve performance in games." (src: inbox/SPEEDUP-VERIFIED.md)
- Enable AMD FSR fullscreen hack via WINE_FULLSCREEN_FSR=1 to allow lower internal resolution while preserving visual quality, increasing FPS (src: inbox/SPEEDUP-VERIFIED.md)
- Lightscale (MaximKotliar, MIT) is a CrossOver-side overlay app providing frame generation via Lossless Scaling LSFG 3.1 (Metal), scalers LS1/FSR1/BCAS/NIS/nearest, Arm Neural Super Sampling replacing DLSS, per-stage GPU cost HUD; 64-bit DX only, macOS 15+ (src: lightscale-elite-mac-nov21.md)
- AppleGamingWiki reports Elite Dangerous on CrossOver achieves  60+ fps with dips to 38-45 (Jul 2024) "AppleGamingWiki says CX Perfect 60+ fps (dips 38-45, Jul 2024)" (src: lightscale-elite-mac-nov21.md)
- CodeWeavers forum reports DXMT crash at planetary generation on CrossOver 25, D3DMetal backend safer for Elite Dangerous (src: lightscale-elite-mac-nov21.md)
- ED-Unofficial-Patch-Mac (ProbabilityEngineer) provides a DXMT-only port of Elite Dangerous with MetalFX AA/upscale, no VR/DLSS/XeSS (src: lightscale-elite-mac-nov21.md)
- Whisky applies macOS 15.4+ fixes (WINEFSYNC=0, STEAM_RUNTIME=0, and ESync when no sync mode is set) to every launch automatically to prevent Wine process creation failures caused by Apple's changed mach port/threading behavior (src: inbox/SPEEDUP-VERIFIED.md)
- d9mt translates Direct3D9 calls directly to Metal, bypassing the wined3d Vulkan layer to reduce CPU overhead, and is demonstrated working with CrossOver 26.3 + Wine 11 for Star Wars: The Old Republic (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[crossover-archive-3]] (src: knowledge/wiki/crossover-archive-3.md)
- On 64GB M1 Max, default GPU limit is ~73% (~48GB); raising sysctl  to 57344 MB (~56GB) gives Wine/D3DMetal/MoltenVK more unified memory headroom, reducing swap and improving frame consistency in Windows games "For 64 GB+ systems, you can raise the limit:" (src: inbox/SPEEDUP-VERIFIED.md)
- 24GB unified memory is the sweet spot for mixed native+Windows gaming on Apple Silicon; 16GB minimum, 32GB safer for demanding Windows games/large mods/years of headroom (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver + GPTK 4 integration tracked; CodeWeavers support coming per WWDC26 games guide, removing manual library-copy/container setup for one-click bottle updates (src: inbox/SPEEDUP-VERIFIED.md)
- Tracy profiler provides real-time telemetry for Wine/D3DMetal translation bottlenecks.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Enable D3DMetal in CrossOver for Vulkan-only Windows games to prevent crashes. Direct3D to Metal translation layer (D3DMetal)" ⚠️ Critical - the game will crash without this" (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 is required for x86_64 Wine compatibility on Apple Silicon. softwareupdate --install-rosetta` Now your Mac is able to execute x86_64 code." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[crossover-archive-4]] (src: knowledge/wiki/crossover-archive-4.md)
- MacGamingFixes registry save deferral for wineserver eliminates 30-second stutter in CrossOver bottles (264 ms → 10 ms stall) by deferring registry writes while games run (src: inbox/SPEEDUP-VERIFIED.md)
- RE9-CrossOver-Fix sets RenderWorkerThreadPriorityAboveNormal=Disable and ParallelBuildProcessorCount=8 in config.ini to prevent coreaudiod overload during heavy DX12 streaming by ensuring Wine's audio thread meets CoreAudio's deadline (src: inbox/SPEEDUP-VERIFIED.md)
- FixCenterLFE corrects center/LFE misrouting in Wine/CrossOver games (Black Myth: Wukong, Split Fiction) via BlackHole virtual audio device that swaps channel 3 (Center) and channel 4 (LFE) in real time (src: inbox/SPEEDUP-VERIFIED.md)
- MAGE_VK_HEAP_SIZE_MB  (src: https://github.com/dttdrv/magevk) (src: inbox/SPEEDUP-VERIFIED.md)
- Unity Gamepad Support (windows.gaming.input="Blocks the incomplete windows.gaming.input DLL in the Wine registry, forcing the Unity engine to bypass it and fall back to mature XInput and DirectInput standards, which map macOS gamepad inputs flawlessly via SDL." (src: https://github.com/ChilledEther/mac-crossover-fixes) (src: inbox/SPEEDUP-VERIFIED.md)
- Use macgamingdb.app as a compatibility database for per-game FPS, settings, and M-chip tier to avoid trial-and-error  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Use CrossOver Preview for the latest Wine, GPTK, and D3DMetal updates before they reach stable  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Prefer CrossOver over virtualization (Parallels/VMware) for gaming to avoid VM overhead  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Insomnia (macOS menu bar app) prevents MacBook sleep during long-running translation or compilation tasks  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[crossover-archive-4]] (src: knowledge/wiki/crossover-archive-4.md)
- Raise GPU wired memory limit via  before Metal workloads to keep large shaders resident on GPU instead of swapping "Prepare the machine: scripts/gpu-limit.sh raises the GPU memory limit ( sudo sysctl iogpu.wired_limit_mb=58000 )." (src: inbox/SPEEDUP-VERIFIED.md)
- Target M1 Max 32-core GPU Metal performance ≈ Radeon RX 5700 XT / Vega 56 (Geekbench Metal 68870) as a realistic performance ceiling for D3DMetal/DXMT translation (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[crossover]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[rosetta]]
