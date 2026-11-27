---
type: tool
title: "Archive 3 of crossover (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-23
sources: ["inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "mac-wine-new-projects-nov20.md", "https://discussions.unity.com/t/apple-rosetta-deprecation-and-your-mac-intel-based-games-what-to-do-and-when/1724774", "rosetta-timeline-cx-arm64-nov20.md", "gptk4-mac-benchmarks-nov20.md", "watch-macgamefix-gow-nov20.md", "https://9to5mac.com/2026/07/16/windows-games-run-better-than-ever-on-macs-officially-or-unofficially/", "wrapper-runtime-pins-nov20.md", "https://github.com/MythicApp/wine", "https://github.com/Alien4042x/WineForge", "knowledge/wiki/crossover-archive-2.md", "knowledge/wiki/crossover-archive-3.md", "m1max-comparison-class-nov20.md", "knowledge/wine-mr6866-check-nov20.md", "wine-mr6866-check-nov20.md"]
---
# "Archive 3 of crossover (superseded and overflow)"

## Current
- CrossOver Mac 24.2.2 unlocks a seamless experience for running Windows-native applications directly on your Apple silicon or Intel Mac. (src: inbox/SPEEDUP-VERIFIED.md)
- X4: Foundations can be launched under CrossOver on macOS using the icetear/x4-crossover-moltenvk-fix repository. Couldn't select a compatible vulkan device from (default 1)”." (src: inbox/SPEEDUP-VERIFIED.md)
- Siliconium (2026-11-19) provides native Apple Silicon ports of 6 Windows-only Call of Duty titles, eliminating Wine/CrossOver translation overhead. (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Set  in DXMT config reduces DX11 game memory usage from ~13 GB to ~3.8 GB by freeing shader IR after reflection. "The d3d11.releaseShaderIR patch in our DXMT fork frees the IR as soon as the shader is created — reflection is extracted first and the DXBC copy kept — and rematerialises it only on a cache miss." (src: inbox/SPEEDUP-VERIFIED.md)
- Mac Gaming Booster can force game processes to Nice -20, moving them to the highest execution tier on performance cores for lower latency and more consistent frame timing. (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt the complete 22-export DirectDraw proxy from CrimsonSkiesFix PR #23 to enable native Windows HAL and allow Windows‑only games to run via Wine/CrossOver on Mac. (src: inbox/SWARM-SELF.md)
- Implement DPI‑aware initialization handling (e.g., proper high‑DPI scaling) to prevent  on Windows 11, enabling games to start via Wine/CrossOver on macOS. "Implement DPI-aware initialization handling (e.g., proper high-DPI scaling) to prevent \"Failed to initialize video\" on Windows 11, as seen in CrimsonSkiesFix issue #22." (src: inbox/SWARM-SELF.md)
- wine-cx-mac provides a CrossOver LGPL source build that runs under Rosetta and bundles DXMT and Apple GPTK D3DMetal. (src: mac-wine-new-projects-nov20.md)
- macOS 27 (autumn 2026) is the last macOS version with Rosetta for general use; macOS 28 (~autumn 2027) will keep only a subset for older unmaintained games. game-test-tool` checks the legacy layer (src: https://discussions.unity.com/t/apple-rosetta-deprecation-and-your-mac-intel-based-games-what-to-do-and-when/1724774)." (src: rosetta-timeline-cx-arm64-nov20.md)
- CrossOver Preview ships a universal build with native ARM64 Wine via FEX (requires macOS 26.5+), falling back to Intel Wine + Rosetta; CrossOver 27 will drop Intel‑Mac support and 32‑bit bottles. (src: rosetta-timeline-cx-arm64-nov20.md)
- MACxus (developed on M1 Max) recommends Highball engine for D3D12/Unreal games and uses CrossOver as the default engine otherwise (2026-11-20) (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver 26.3 ships D3DMetal 3.0. (src: gptk4-mac-benchmarks-nov20.md)
- CrossOver 26.3 with GPTK 4 on macOS 27 beta tested on M1 Pro showed no gain over GPTK 2 on macOS 15. (src: gptk4-mac-benchmarks-nov20.md)
- CrossOver Preview 41303 includes a 2XKO shared-memory patch limited to Riot processes. (src: watch-macgamefix-gow-nov20.md)
- CrossOver refused the Ori and the Will of the Wisps shader warmer (NotProton only). (src: watch-macgamefix-gow-nov20.md)
- GPTK 4 beta on M4 Pro 24 GB showed GTA V ~106 fps (GPTK 3) → ~176 fps (GPTK 4 beta) at 2K medium‑high; not an M1 Max baseline.  (src: https://9to5mac.com/2026/07/16/windows-games-run-better-than-ever-on-macs-officially-or-unofficially/) (src: wrapper-runtime-pins-nov20.md)
- MythicApp/wine is a public fork based on CrossOver 24 (branch mythic-crossover-24.0.7-stable), older than CrossOver 26.3/27 runtime.  (src: https://github.com/MythicApp/wine) (src: wrapper-runtime-pins-nov20.md)
- WineForge 0.6.0.3 mentions 32-bit WoW64 with Wine 11.20 but no x87, NX_COMPAT, WINE_DISABLE_NX_COMPAT, Unity or delay-load fixes.  (src: https://github.com/Alien4042x/WineForge) (src: wrapper-runtime-pins-nov20.md)
- Older facts and superseded claims moved to [[crossover-archive-2]] (src: knowledge/wiki/crossover-archive-2.md)
- winerosetta.dll provides x87 instruction emulation for 32-bit games under Wine/CrossOver, working around Rosetta 2's lack of x87 precision/handlers for WoW 1.12/2.4.3/3.3.5a as a drop-in DLL override with no recompile needed (src: inbox/SPEEDUP-VERIFIED.md)
- FEX's experimental code cache minimizes in-game stuttering by caching translated code blocks, reducing JIT compilation overhead during gameplay — relevant since CrossOver Preview uses FEX for native ARM64 Wine (src: inbox/SPEEDUP-VERIFIED.md)
- ROSETTA_X87_LOG_RUN_BREAKS=1 and ROSETTA_X87_LOG_IR_DECLINES=1 log why Rosetta JIT runs terminate, identifying instruction sequences that defeat run fusion (e.g., Denuvo-virtualized code causing constant re-translation) — useful for CrossOver's Rosetta fallback (src: inbox/SPEEDUP-VERIFIED.md)
- Bodega provides curated per-game configurations (backend, sync mode, DLL overrides, env vars, runtimes) applied automatically at launch for CrossOver/Wine bottles, eliminating manual config derivation (src: inbox/SPEEDUP-VERIFIED.md)
- Shittim-Server TLS gateway patches Steam client → lobby connection (port :5000→:5100) for CrossOver/Wine setups, improving Steam multiplayer/lobby reliability on macOS (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[crossover-archive-3]] (src: knowledge/wiki/crossover-archive-3.md)
- Resident Evil Requiem on M3 Max with CrossOver 26 achieves ~70 fps at 1080p default settings; M1/M2 crash at launch (notebookcheck, RE Requiem article). (src: m1max-comparison-class-nov20.md)
- No public M1 Max + CrossOver 26 + GPTK4 same-settings benchmark exists as of 2026-11-20 (3 search rounds). (src: m1max-comparison-class-nov20.md)
- CrossOver's Wine source (VERSION 11.17, commit 3a16aabb / MR 6866) lacks the GSBASE TEB<->macOS TSD swap; signal_x86_64.c loads TEB via %gs:0x30 and never swaps GSBASE to pthread_teb, only mac_thread_gsbase() stores pthread_teb at TEB+0x320.  (src: knowledge/wine-mr6866-check-nov20.md) (src: wine-mr6866-check-nov20.md)
- CrossOver's Wine includes msync (WINEMSYNC=1) for fast in-process synchronization, forward-ported by CodeWeavers from Wine Staging. (src: inbox/SPEEDUP-VERIFIED.md)
- Template launcher script for CrossOver bottles auto-detects screen size, sets borderless fullscreen at native resolution, applies engine-specific args, and enables D3DM_ENABLE_METALFX=1, ROSETTA_ADVERTISE_AVX=1, WINEESYNC=1. (src: inbox/SPEEDUP-VERIFIED.md)
- KosmicKrisp provides up to 2.35× faster performance than MoltenVK on Apple Silicon with full Vulkan 1.4 support (requires Metal 4 and macOS 26+), and CrossOver's win32u loads CX_LIBVULKAN when CX_ACTIVE_GRAPHICS_BACKEND=wined3d enabling per-process driver selection via wine-kosmickrisp launcher (src: inbox/SPEEDUP-VERIFIED.md)
- Enable Vulkan async queue submits with MVK_CONFIG_SYNCHRONOUS_QUEUE_SUBMITS=0 to reduce CPU-GPU synchronization overhead by moving Metal encoding to a separate thread, improving frame pacing in CrossOver's MoltenVK backend (src: inbox/SPEEDUP-VERIFIED.md)
- varbor-engines ships pre-built patched DXMT and ARM64EC DXVK for each CrossOver release, directly improving Apple Silicon compatibility/performance  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- adega-wine provides a pre-patched CrossOver 26 for macOS compiled from CodeWeavers open sources (LGPL) with Adega patches, saving research/build time on Wine and D3DMetal fixes for M1 Max games  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver 27 achieves running ARM64 on macOS and Intel applications without using Rosetta 2 via entitlements + loader changes; extracting patches could enable aarch64-darwin Wine in Nixpkgs for M1 Max  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[crossover]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[notproton]] [[rosetta]]
