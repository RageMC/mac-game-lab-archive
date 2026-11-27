---
type: tool
title: MetalSharp / MetalSharp-Wine
aliases: ["MetalSharp", "MetalSharp-Wine", "metalsharp-wine"]
tools: ["d3dmetal", "dxmt", "moltenvk", "notproton", "rosetta"]
games: []
status: working
updated: 2026-11-26
sources: ["https://github.com/metalsharp/MetalSharp", "https://github.com/metalsharp/MetalSharp-Wine", "https://github.com/metalsharp/MetalSharp/blob/main/docs/games-supported.md", "https://github.com/metalsharp/MetalSharp/blob/main/configs/mtsp-rules-fex.toml", "https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v6.0", "lab/2054970/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "fex-smc-battlenet-hadron-nov17b.md", "gamemode-hardlink-qpc-fex-mullion-nov17c.md", "bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md", "dxmt-tess-fex-wp-pages-nov17b.md", "mac-wine-finds-nov24.md"]
---
# MetalSharp / MetalSharp-Wine

## Current
- MetalSharp’s official update page is https://metalsharpmac.com/. (src: inbox/SWARM-SELF.md)
- MetalSharp-Wine includes Wine patch 0166 that forces Chromium-based launchers (e.g., Battle.net) to use software rendering (), which breaks Battle.net on the arm64 FEX build with `err:vulkan:vkCreateBuffer Exception 0xc0000005 in Unix call`. (src: https://github.com/metalsharp/MetalSharp-Wine/pull/54) (src: fex-smc-battlenet-hadron-nov17b.md)
- MetalSharp-Wine PR #54 fixes Battle.net on arm64 by reverting its launch rule to  only, avoiding the forced software-render path. (src: https://github.com/metalsharp/MetalSharp-Wine/pull/54) (src: fex-smc-battlenet-hadron-nov17b.md)
- WriteProcessMemory with only  rights left the target's FEX running stale code; fixed in athei/wine arm64-patched (`ntdll: Run x86 code through FEX on arm64 macOS`), smoke test `cross_process_smc`. Matters for injectors/overlays/DRM-free mod loaders on MetalSharp-Wine FEX path. (src: https://github.com/athei/mach9/issues/136) (src: fex-smc-battlenet-hadron-nov17b.md)
- MetalSharp-Wine issue #32 (32-bit QPC=0 on FEX) is confirmed by BFME2 testing where SAGE Unlocked ran 3x too fast under FEX, requiring a patch. (src: bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md)
- FEX 32-bit bug class (MetalSharp-Wine#32) causes QPC to return 0 and slow-motion gameplay when data shares a page with code; fixed in Wine patch 0173 + FEX 0036 (src: dxmt-tess-fex-wp-pages-nov17b.md)
- Rosetta lacks hardware debug registers, causing Denuvo game_plugin.dll (Football Manager 27) to crash, while it works on FEX arm64 engine (Wine 11.18) (src: dxmt-tess-fex-wp-pages-nov17b.md)
- macOS 26.4+ is required for D2R/Blizzard under Rosetta due to OS-side fixes; macOS 26.0.1 hangs after VkInstance (src: dxmt-tess-fex-wp-pages-nov17b.md)
- winemac prefix-init deadlock on macOS 26 (MacBottle#197) can be avoided by setting WINEDLLOVERRIDES=winemac.drv=d only during wineboot (src: dxmt-tess-fex-wp-pages-nov17b.md)
- MetalSharp's native Metal‑based D3D12 translation layer bypasses DXVK overhead, reducing CPU load and speeding launches and frames (2026-11-18) (src: inbox/SPEEDUP-VERIFIED.md)
- Implement MacGameFix's shader cache persistence for NotProton games | Eliminates recompiling shaders on every launch by copying the fullest Metal cache file over all four numbered files (functions.data, functions1.data, functions2.data, functions3.data) after game closes |  (https://github.com/MathiasKowoll/MacGameFix/pull/113) (src: inbox/SPEEDUP-VERIFIED.md)
- Implement d9mt's shader disk cache approach for D3D9 games | Compile shaders once, cache to disk, reload instantly - eliminates compile stutter and enables fast warm boot for D3D9 titles |  (https://github.com/exception7601/d9mt) (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt MetalSharp's shader preset cache system | Deploy pre-compiled shader caches from shader-presets/ directory to eliminate first-time compilation for supported games |  (https://github.com/metalsharp/MetalSharp/blob/main/docs/architecture.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Set FEX_TSOENABLED=0 per-game for titles that don't hand data between threads with plain stores; FEX runs x86 code with strict TSO memory-ordering barriers by default, turning it off raises CPU throughput under FEX JIT (Red Dead Redemption 2 needs it on, so apply per-game, not globally) (2026-11-25) (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK_HUD environment variable controls a HUD which can display the framerate and some stat counters.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- METALSHARP_MSC=compute keeps Apple's Metal Shader Converter only for compute shaders (geometry/tessellation and DXBC stay on SPIR-V); METALSHARP_MSC=0 turns it off entirely, reducing shader compilation stalls and VRAM pressure for games where MSC regresses performance; per-game via launch.local.env (src: inbox/SPEEDUP-VERIFIED.md)
- VKD3D-Proton lane (GRAPHICS_BACKEND=vkd3d) uses unified DXVK across all D3D versions on Vulkan with NEON-accelerated descriptor copies, spin waits, and MSC argument pushes; CopyDescriptors set scan is 3.6–4.6× faster from 32 descriptors (src: inbox/SPEEDUP-VERIFIED.md)
- Cooperative matrix support in Vulkan backend for Apple Silicon enables hardware‑accelerated matrix ops that can match or exceed Metal performance. (src: inbox/SPEEDUP-VERIFIED.md)
- Selecting the translator per game—use DXMT for DirectX 10/11 and D3DMetal for DirectX 11/12—reduces translation loss on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Metal Shader Converter (MSC) directly converts DXIL and DXBC shaders to Metal libraries, skipping SPIR‑V and source generation. (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling vkd3d‑low‑latency (PROTON_VKD3D_LOWLATENCY=1) provides hardware‑agnostic low‑latency frame pacing for DX12 games. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting METALSHARP_TRACE=present,sync logs per‑present latency markers for debugging frame‑pacing and sync issues. (src: inbox/SPEEDUP-VERIFIED.md)
- Building a universal MoltenVK (x86_64 + arm64) with MACOSX_DEPLOYMENT_TARGET=14.0 enables Metal 3 compatibility on macOS 14+. (src: inbox/SPEEDUP-VERIFIED.md)
- Using a small Linux VM with Hangover Wine (ARM64) and FEX to translate x86 code yields ~16× speedup over Rosetta 2 for Windows games. (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[metalsharp-archive]] (src: knowledge/wiki/metalsharp-archive.md)
- DXVK-MacOS now lives under metalsharp/MetalVulkan (dxvk/) as DXVK 3.1.1 base with ARM64X DLLs for MetalSharp Wine and d7vk ddraw for D3D1-7. (src: mac-wine-finds-nov24.md)
- WINEMSYNC=1 (msync) is on by default in MetalSharp Wine and is much faster than going through the wineserver for synchronization (2026-11-25) (src: inbox/SPEEDUP-VERIFIED.md)
- FEX-Wine oneclick provides rootfs + binfmt registration on ARM64 Ubuntu for synthetic Z: root so Windows .exe double-click works via FEX+Wine; useful pattern for lab's FEX+Wine bottles (2026-11-25) usable, not fast"; anti‑cheat games will not work." (src: inbox/SPEEDUP-VERIFIED.md)
- Pre‑warming the Metal pipeline cache on a separate thread reduces cold‑start launch time from 197 s to about 2 s, showing the window appears quickly on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling async pipeline creation by default (KYTY_ASYNC_PIPELINE=1) eliminates multi‑second freezes during race scenes, dropping frames >200 ms to 0 ms worst‑case 150 ms. (src: inbox/SPEEDUP-VERIFIED.md)
- Reducing shader permutations via a push‑constant window cuts vertex shader permutations by up to 16 % in some games, decreasing first‑use shader translations and stutter. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- https://github.com/metalsharp/MetalSharp
- https://github.com/metalsharp/MetalSharp-Wine
- https://github.com/metalsharp/MetalSharp/blob/main/docs/games-supported.md
- https://github.com/metalsharp/MetalSharp/blob/main/configs/mtsp-rules-fex.toml
- https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v6.0
- See also [[mullion]], [[dragons-dogma-2]], [[notproton]], [[fex]], [[moltenvk]]
- lab/2054970/APPROACHES.md
- inbox/SPEEDUP-VERIFIED.md
- inbox/SWARM-SELF.md
- fex-smc-battlenet-hadron-nov17b.md
- gamemode-hardlink-qpc-fex-mullion-nov17c.md
- bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md
- dxmt-tess-fex-wp-pages-nov17b.md
- mac-wine-finds-nov24.md
Related: [[d3dmetal]] [[dxmt]] [[moltenvk]] [[notproton]] [[rosetta]] [[shader-compile]]
