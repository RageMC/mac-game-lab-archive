---
type: problem
title: Shader compilation stalls and caches (D3DMetal/DXMT/Mullion)
aliases: ["compiling shaders", "shader compil", "pipeline cache", "shader cache", "pso"]
tools: ["d3dmetal", "dxmt", "metalsharp", "moltenvk", "notproton"]
games: []
status: partial
updated: 2026-11-26
sources: ["knowledge/titanfall2-mac-dxmt-faults.md", "knowledge/oct29-issue-search-finds.md", "knowledge/rosetta-x87-hwbreakpoints.md", "knowledge/oct29-hogwarts-malloc-mullion-pso.md", "knowledge/dxmt-forks-d3d12.md", "dxmt-gs-vertex-crash-vmpal106.md", "lab/2054970/APPROACHES.md", "lab/1771300/SWARM.md", "keyless-search-probe-nov16.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# Shader compilation stalls and caches (D3DMetal/DXMT/Mullion)

## Current
- Set DXVK_ASYNC=1 launch option enables async shader compilation, reducing stutter on first play (2026-11-20) (src: inbox/SPEEDUP-VERIFIED.md)
- MetalFX is provided by the operating system (2026-11-20) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-20>  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- d3dconfig.exe (Agility SDK) precompiled-db-path lets applications override D3D shader cache registration with a PSDB of precompiled shaders, avoiding runtime shader compilation stalls on first runs on M1 Max (verified 2026-11-20). (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT internal shader cache can be explicitly enabled with a stable per-game cache path under ~/Library/Application Support/OriMac/cache/dxmt/ and per-game DXMT info logs under ~/Library/Logs/OriMac/dxmt/ to reduce first-use shader/PSO hitching across launches (2026-11-20, https://github.com/vladddanyliuk/ori-mac-launcher/issues/7#issuecomment-1865435431) (src: inbox/SPEEDUP-VERIFIED.md)
- CSSilicon's native Metal DXVK pipeline (D3D9→Metal) with pipeline cache reduces shader compile stalls and improves performance (2026-11-20) (src: inbox/SPEEDUP-VERIFIED.md)
- Implement MacGameFix's shader cache persistence for NotProton games by copying the fullest Metal cache file over all four numbered files (functions.data, functions1.data, functions2.data, functions3.data) after game closes.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- d9mt enables shader disk caching for D3D9 games to eliminate compile stutter and enable fast warm boot.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MetalSharp shader presets use pre-compiled SQLite caches to eliminate first-time compilation.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[shader-compile-archive]] (src: knowledge/wiki/shader-compile-archive.md)
- DXVK does not call vkGetPipelineCacheData by default, causing shader compilation to repeat on every game launch.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- LocalJIT P2P compilation cache shares pre-compiled binaries across local network, reducing Metal shader compilation from 70-100ms to near-zero (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- Steam shader pre-caching with background processing reduces Vulkan shader compilation stutter; Metal shaders compile once and cache permanently on disk (2026-11-21) Processing Vulkan shaders” when a game starts and can be skipped with Skip ." (src: inbox/SPEEDUP-VERIFIED.md)
- dxvk.numCompilerThreads=0 uses all CPU cores (10 on M1 Max) for background pipeline compilation, reducing in-game shader compilation stutter (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK shader compression via MVK_CONFIG_SHADER_COMPRESSION_ALGORITHM=1 LZFSE-compresses shader source in pipeline cache to fit under 1 GiB limit and enable reuse (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK-macOS 1.10.3 async and D3D9 fixes (render-target hazard copies, push-constant corrections) improve pipeline state handling and shader cache efficiency for smoother FPS (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- Enable Metal Deferred Rendering to defer shader compilation until draw time, reducing stalls and improving frame rates (2026-11-21, https://www.swiftyn.com/evolution/macos/2026/macos-27-metal-deferred-rendering-best-practices) (src: inbox/SPEEDUP-VERIFIED.md)
- Serialize Vulkan pipeline caches to disk with  at shutdown and reload with `vkCreatePipelineCache()` at startup so MoltenVK skips SPIR‑V→MSL shader conversion on subsequent launches. "If you have a lot of shaders, you can dramatically improve shader loading time by using the standard Vulkan pipeline cache feature, to serialize shaders and store them in MSL form offline." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK caches  and `MTLComputePipelineState` objects to prevent frame stutters when converting dynamic Vulkan pipelines into immutable Metal states. "Because Metal compiles pipeline states ahead of time, MoltenVK retains a cache of these pipelines to prevent frame stutters when converting dynamic Vulkan pipeline definitions into immutable Metal states." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Use  / `vkCreatePipelineCache()` to save pipeline binary data to disk between application runs, avoiding repeated shader compilation. "The big advantage of a pipeline cache is that the pipeline state can be saved to a file to be used between runs of an application, eliminating some of the costly parts of creation." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-23 13:31 verified dxvk-guard` bash wrapper (restores cache before launch, backs up after exit) so shader compilation stutter does not return on every prefix rebuild — on an M1 Max Mac running D3DMetal/DXMT/MoltenVK, shader translation is repeated on every cache loss, so keeping the cache avoids re-compilation stutter entirely." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-24 07:56 verified  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 22:39 verified  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- VKD3D-Proton macOS 5.0 fixes geometry‑shader compilation failures for packed component inputs, preventing  crashes (e.g., Crimson Desert 1.14.00) (src: inbox/SPEEDUP-VERIFIED.md) "Fixes for this report are in VKD3D-Proton macOS 5.0 : https://github.com/metalsharp/VKD3D-Proton-MacOS/releases/tag/v5.0 (from #12 ). Packed geometry shader inputs: SPIRV-Cross now names and reads them per location and component." (src: inbox/SPEEDUP-VERIFIED.md)
- Loading the Metal pipeline cache on a dedicated thread cuts cold‑start time from ~197 s to ~2 s, eliminating long  stalls on M1 Max (src: inbox/SPEEDUP-VERIFIED.md) "The pipeline cache loads on a thread of its own." (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling async pipeline creation by default (KYTY_ASYNC_PIPELINE=1) removes multi‑second freezes during race scenes, with worst frame dropping from 5.7 s to 150 ms (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Reducing shader permutations via a push‑constant window lowers vertex/mesh shader translations by up to 16 %, speeding first‑use area loads and cutting stutter (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- knowledge/titanfall2-mac-dxmt-faults.md
- knowledge/oct29-issue-search-finds.md
- knowledge/rosetta-x87-hwbreakpoints.md
- knowledge/oct29-hogwarts-malloc-mullion-pso.md
- knowledge/dxmt-forks-d3d12.md
- dxmt-gs-vertex-crash-vmpal106.md
- lab/2054970/APPROACHES.md
- lab/1771300/SWARM.md
- keyless-search-probe-nov16.md
- inbox/SPEEDUP-VERIFIED.md
Related: [[d3dmetal]] [[dxmt]] [[metalsharp]] [[moltenvk]] [[notproton]]
