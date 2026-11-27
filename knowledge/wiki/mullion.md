---
type: tool
title: Mullion (DXMT fork with D3D12)
aliases: ["mullion"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-24
sources: ["knowledge/dragons-dogma-2-2054970.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/dxmt-cx-probes-pr221.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/oct29-hogwarts-malloc-mullion-pso.md", "knowledge/obelisk-mullion-unity-d3d12.md", "knowledge/m1-apple7-metal-pitfalls.md", "knowledge/dxmt-probe-tests.md", "nightforge-profiles.md", "oct29-winemac-surface-metalsharp.md", "speedup-sweeps-design-nov07.md", "lab/2054970/APPROACHES.md", "notproton-overlay-design-nov08.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "lab/2054970/SWARM.md", "dd2-mullion-env-knobs-nov09.md", "process-safety-pkill-argv-nov10.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10b.md", "oversee-sweep-starvation-nov10.md", "lab/526870/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "watch-recheck-nov13c.md", "INDEX.md", "mullion-fsr3-legalize-and-ipv4opts-nov15.md", "diablo4-nvapi-d3dx9-gather-nov15.md", "speedup-triage-nov15-1745.md", "watch-recheck-nov16.md", "watch-recheck-nov17.md", "new-finds-nov16-night.md", "gamemode-hardlink-qpc-fex-mullion-nov17c.md", "mullion-condvar-flightdump-nov17.md", "unity-mono-teb-lasterror-nov17.md", "ferry-engine-selection-nov17d.md", "mac-gaming-new-finds-nov20.md"]
---
# Mullion (DXMT fork with D3D12)

## Current
Subtopic pages (moved verbatim, sources unchanged):
- Upstream Mullion main is now ed40e54e, 132 commits ahead of ac4b287. (src: watch-recheck-nov13c.md)
- Mullion ac4b287 built with AIRCONV_VERSION 103 into new runner crossover-27.0.0.41073-mullion-ac4b287 and tool notproton-mullion-ac4b287-rosetta-41073 on 2026-11-10 20:00. (src: lab/2054970/APPROACHES.md)
- Mullion main 3009606e includes PR #189 (d3d12_texture.cpp +61) that refuses views of missing mip/array slice; it is validation‑only and has no performance effect for Dragon's Dogma 2. (src: watch-recheck-nov10b.md)
- Upstream changed dxil_converter.cpp, d3d12_command_list.cpp, d3d12_device.cpp, winemetal_thunks.c, d3d12_command_allocator.cpp; hunks applied without conflict; no lab atomic64 changes covered by upstream. (src: mullion-main-ac4b287-nov10.md)
- Allocator-reset / archive patches not re-evaluated against PR #175 yet; not verified in a run. (src: mullion-main-ac4b287-nov10.md)
- Continued in [[mullion-part-5]].
- Mullion FSR3 legalize findings added on 2026-11-15 (src: INDEX.md)
- Mullion #238 (2026-11-15) unable to legalize instruction ... <2 x s1>\"" (src: mullion-fsr3-legalize-and-ipv4opts-nov15.md)
- Mullion #241 reports Diablo IV on CX Preview 27.0.0.41303 + Mullion 0.5-alpha.3 crashes in ARM64 bottle with  (src: diablo4-nvapi-d3dx9-gather-nov15.md) (src: diablo4-nvapi-d3dx9-gather-nov15.md)
- Mullion (D3DMetal) ignores DXVK_* environment variables (2026-11-15) (src: speedup-triage-nov15-1745.md)
- Setting MTL_HUD_ENABLED=1 and MTL_HUD_LOG_ENABLED=1 overlays frame times and GPU time during testing (src: inbox/SPEEDUP-VERIFIED.md)
- Using MULLION_TRACE_CPU=1 with MULLION_DIAG=profile profiles CPU‑bound stutters (src: inbox/SPEEDUP-VERIFIED.md)
- Setting MVK_SHADOW_IMPORT=1 with MoltenVK fixes stale readbacks for 32‑bit Vulkan games such as The Sims Legacy Collection (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion upstream head is commit afa307cd, 116 commits ahead of 314ac82a. (src: watch-recheck-nov16.md)
- Recent Mullion changes focus on D3D12, airconv, and shader‑cache performance and correctness, with tests only for atomics/dispatch/archive (d3d12_archive_folders, ray_dispatchers). (src: watch-recheck-nov16.md)
- Mullion main commit range afa307cd..36f5b82b adds d3d12 depth‑bias same pipeline support. (src: watch-recheck-nov17.md)
- MULLION_SYNC_INTERVAL can be set 0..4 to force D3D12 Present interval; interval 0 makes games ignore in‑game Vsync (observed on a rented M1) (src: new-finds-nov16-night.md)
- Dying Light: The Beast (D3D12+DXR) on M5 Ultra, macOS 27.3, 1440p XeSS: ~14 fps menu, ~9 fps in-world with RT GI+shadows (~40 fps w/o RT); GPU time is one ~55 ms compute block/frame; FSR crashes the Metal compiler (#238). RT is not yet usable. (src: gamemode-hardlink-qpc-fex-mullion-nov17c.md)
- Mullion PR #251 adds DLSS jittered-MV jitter removal for MetalFX (Overwatch 2 shake), startup/feature-level work, NVAPI loads wherever DXGI enables NVEXT; tested on Wine 11.17 x86_64. (src: gamemode-hardlink-qpc-fex-mullion-nov17c.md)
- jdrly/dxmt fork (Claude-maintained, tracks 3Shain/dxmt): env  (exact value) enables a MetalFX spatial swapchain (tested for GW2, not run on Mac in PR). "src: https://github.com/jdrly/dxmt/pull/290" (src: gamemode-hardlink-qpc-fex-mullion-nov17c.md)
- Mullion NaN fix #255, Wukong artifacts, Bridgeplay Game Mode clone, mach9 KK bench (2026-11-17) (src: INDEX.md)
- Older current facts and extra sources moved to [[mullion-archive]] (src: knowledge/wiki/mullion-archive.md)
- Ferry (rhyvo/Ferry) engine-selection heuristic (2026-11-17) routes OpenGL/Clickteam games to Mullion. (src: ferry-engine-selection-nov17d.md)
- Ferry's suggested engine fallback order includes Mullion after Mach9: D3DMetal -> Mach9 -> Mullion -> Wine (2026-11-17). (src: ferry-engine-selection-nov17d.md)
- A lookalike repo github.com/representational-clupeidfish698/mullion copies Mullion's name with a download-the-release README and is untrusted; the real project is github.com/dttdrv/mullion. (src: mac-gaming-new-finds-nov20.md)
- Mullion now supports a pre‑configured CrossOver bottle for Witcher 3 that includes the exact DLL overrides and environment tweaks needed to reach 60 fps on an M1 Pro. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting MTL_LOG_COMPILE_STATS=2 causes Metal to log, per pipeline build,  = 1 or 0 for each stage, providing a direct hit/miss count for shader compilation. "<MTL_LOG_COMPILE_STATS=2 makes Metal log, per pipeline build, "Function was cached" = 1 or 0 for each stage (the payload is private in the unified log, so it needs an in-process os_log hook to read), which gives a direct hit and miss count for a launch.>" (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion compiles shaders in background workers, skipping pending draws so that frame drops during shader compilation are avoided. (src: inbox/SPEEDUP-VERIFIED.md)
- Profiling M1 Max performance with Apple PMU counters should be done with tasks pinned to big cores (e.g., Firestorm) to avoid mixing big/LITTLE cores or VMs. (src: inbox/SPEEDUP-VERIFIED.md)
- Using multiple GPU work queues (TA, 3D, CP) on the AGX GPU enables concurrent execution of independent work, improving overall throughput. (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion v0.5-alpha.4 adds a persistent pipeline archive that survives across launches; on repeat runs a cached pipeline costs 0.1–0.2 ms versus 5–18 ms to compile, eliminating shader-compile stutter on second and later launches. (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion #28 moves the translation of D3D12 command lists from the game thread to the queue thread, raising 17‑drawstress FPS from 36 to 62 and reducing render‑thread CPU share from 24% to ~10% () (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Superseded claims moved to [[mullion-archive]] (src: knowledge/wiki/mullion-archive.md)

## Sources
- knowledge/dragons-dogma-2-2054970.md
- knowledge/mullion-and-new-wrappers-oct2026d.md
- knowledge/metalsharp-wine-4-gptk4b3-oct2026.md
- knowledge/dxmt-cx-probes-pr221.md
- knowledge/mullion-main-pipeline-archive-hang-dd2.md
- knowledge/oct29-hogwarts-malloc-mullion-pso.md
- knowledge/obelisk-mullion-unity-d3d12.md
- knowledge/m1-apple7-metal-pitfalls.md
- knowledge/dxmt-probe-tests.md
- nightforge-profiles.md
- oct29-winemac-surface-metalsharp.md
- speedup-sweeps-design-nov07.md
- lab/2054970/APPROACHES.md
- notproton-overlay-design-nov08.md
- dd2-visibility-raster-atomic64-locktable-nov08.md
- lab/2054970/SWARM.md
- dd2-mullion-env-knobs-nov09.md
- process-safety-pkill-argv-nov10.md
- mullion-main-ac4b287-nov10.md
- watch-recheck-nov10b.md
- oversee-sweep-starvation-nov10.md
- lab/526870/APPROACHES.md
- inbox/SPEEDUP-VERIFIED.md
- inbox/SWARM-SELF.md
- watch-recheck-nov13c.md
- INDEX.md
- mullion-fsr3-legalize-and-ipv4opts-nov15.md
- diablo4-nvapi-d3dx9-gather-nov15.md
- speedup-triage-nov15-1745.md
- watch-recheck-nov16.md
- watch-recheck-nov17.md
- new-finds-nov16-night.md
- gamemode-hardlink-qpc-fex-mullion-nov17c.md
- mullion-condvar-flightdump-nov17.md
- unity-mono-teb-lasterror-nov17.md
See also: [[apple-gpu-tbdr-and-dxvk-hang-diagnosis]]
- ferry-engine-selection-nov17d.md
- mac-gaming-new-finds-nov20.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[notproton]] [[rosetta]] [[shader-compile]]
