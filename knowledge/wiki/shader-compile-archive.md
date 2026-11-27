---
type: problem
title: "Archive 1 of shader-compile (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-26
sources: ["knowledge/dxmt-forks-d3d12.md", "knowledge/titanfall2-mac-dxmt-faults.md", "knowledge/oct29-hogwarts-malloc-mullion-pso.md", "knowledge/oct29-issue-search-finds.md", "knowledge/rosetta-x87-hwbreakpoints.md", "knowledge/dxmt-gs-vertex-crash-vmpal106.md", "dxmt-gs-vertex-crash-vmpal106.md", "lab/2054970/APPROACHES.md", "lab/1771300/SWARM.md", "keyless-search-probe-nov16.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# "Archive 1 of shader-compile (superseded and overflow)"

## Current
- DXMT fork `willfaust/dxmt` (pushed 2026-10-29) is the most active fork, having merged 172 upstream commits (Apr-Oct 2026) and added a D3D9 front-end with an ARM64EC build as x64 d3d9.dll. (src: knowledge/dxmt-forks-d3d12.md)
- `elseform/dxmt-wine` also addresses DLSS depth allocation by cropping depth via blit into a private scratch texture, with the option to disable via `DXMT_DLSS_DEPTH_CROP=0`. (src: knowledge/dxmt-forks-d3d12.md)
- `dappermint/winecx-gptk` (runtimes 4.8.1/4.7.4 from 2026-10-25) bundles dxmt 0.80 and fixes a TEKKEN 8 crash by keeping the fiber pointer at gs:0x20 to avoid macOS pthread TSD QoS slot collisions. (src: knowledge/dxmt-forks-d3d12.md)
- Mullion v0.3 on CX Preview 27 causes PSO failures ("2784 "fragment shader does not write RT color(1) required for blending" + 920 "rasterSampleCount (8) not supported (src: knowledge/oct29-hogwarts-malloc-mullion-pso.md)
- vkd3d-proton present hang workaround (src: knowledge/oct29-hogwarts-malloc-mullion-pso.md)
- FEX Denuvo AC failure unresolved ("FEX "NoExec instruction in entry block (src: knowledge/oct29-hogwarts-malloc-mullion-pso.md)
- D3DMetal 4.0b2 does not work with Helldivers 2. (src: knowledge/oct29-issue-search-finds.md)
- Forza Horizon 6 hitches are caused by ~12,000 deliberate exceptions/s. (src: knowledge/oct29-issue-search-finds.md)
- DLSS via MetalFX in Streamline 2.x works with D3DMetal. (src: knowledge/oct29-issue-search-finds.md)
- Auto HDR in DXMT works with a present shader. (src: knowledge/oct29-issue-search-finds.md)
- DXMT_ENABLE_NVEXT=1 is needed for DLSS(MetalFX). (src: knowledge/oct29-issue-search-finds.md)
- LuidgiAlt patch 0003 enables persistent VkPipelineCache for wined3d-vk. (src: knowledge/rosetta-x87-hwbreakpoints.md)
- Large caches cause slow startup in MoltenVK/DXMT via wined3d-vk. (src: knowledge/rosetta-x87-hwbreakpoints.md)
- Disable persistent cache to fix startup lag. (src: knowledge/rosetta-x87-hwbreakpoints.md)
- Rosetta 27.2 UUID mismatch blocks timewalker patches. (src: knowledge/rosetta-x87-hwbreakpoints.md)
- Shaders live in PipelineCache::shaders_ for device lifetime, preventing dangling ManagedShader references.  (src: knowledge/dxmt-gs-vertex-crash-vmpal106.md) (src: dxmt-gs-vertex-crash-vmpal106.md)
- SM50CompileGeometryPipelineVertex miscompiles by reading use_msad/use_samplepos from GS instead of VS, fixed in fork by using pVertexShader.  (src: knowledge/dxmt-gs-vertex-crash-vmpal106.md) (src: dxmt-gs-vertex-crash-vmpal106.md)
- Fork includes test tests/dxmt-gs-vertex-linkinfo.sh that passes with the fix.  (src: knowledge/dxmt-gs-vertex-crash-vmpal106.md) (src: dxmt-gs-vertex-crash-vmpal106.md)
- First run after a Mullion tool switch triggers a game  pass that times out at 600 s; scene_timeout >=1500 s is required for the first run. "1st try timed out in 'Compiling shaders' at 600 s" (src: lab/2054970/APPROACHES.md)
- MULLION_PIPELINE_ARCHIVE=1 stalls in  for ~4 minutes and the sweep aborts it (no scene reached). "B+MULLION_PIPELINE_ARCHIVE=1 | B | FAILED: stalled in 'Compiling shaders' ~4 min, sweep aborted it (no scene reached)" (src: lab/2054970/APPROACHES.md)
- The MULLION_PIPELINE_ARCHIVE=1 stall is unchanged from the previous hang behavior. (src: lab/2054970/APPROACHES.md)
- D3DMetal 3 on Highball 0.10.22 experiences periodic stutter due to four fragment shader compilation failures (PSO 557, 558, 559, 566) and AGX variant cache overflow. (src: lab/1771300/SWARM.md)
- Switching to D3DMetal 4 (engine x64‑crossover26.3‑r28, Highball ≥ 0.10.23) eliminates the shader‑compilation stalls and yields a perfectly running game. (src: lab/1771300/SWARM.md)
- A r/macgaming discussion reports DXMT shader‑compile stutter on M1 Pro. (src: keyless-search-probe-nov16.md)
- A GitHub discussion notes persistent shader caching in DXMT. (src: keyless-search-probe-nov16.md)
- Keeping Metal's system shader cache warm cuts shader‑compile time from ~683 s to ~24 s on repeat runs (2026‑11‑16) (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK  stores MSL source, adds ~1 s to loading and has 0 % hit rate (2026‑11‑16) "On MoltenVK the pipeline cache file makes the loading screen about 1 s slower, and its hit count is always 0." (src: inbox/SPEEDUP-VERIFIED.md)
- Building MoltenVK with  unlocks extra Metal capabilities for faster paths (2026‑11‑16) "Add MVK_USE_METAL_PRIVATE_API build setting to allow MoltenVK to be built with access to Metal private API calls." (src: inbox/SPEEDUP-VERIFIED.md)
- The  implementation using MTLSharedEvent was reverted in MoltenVK 1.4.2‑rc1 due to measurable performance regressions (2026‑11‑16) "The VK_KHR_external_semaphore_fd implementation was reverted after the underlying approach, which used Apple's MTLSharedEvent primitive for inter-process and inter-queue synchronization, caused measurable performance regressions." (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK shader cache warm-up script speeds up game launch times by pre‑compiling shaders. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- A9 does not work. (src: knowledge/titanfall2-mac-dxmt-faults.md) [moved 2026-11-17 oversee: approach codes without context; see the source dump]
- A10 does not work. (src: knowledge/titanfall2-mac-dxmt-faults.md) [moved 2026-11-17 oversee: approach codes without context; see the source dump]
- A4 does not work. (src: knowledge/titanfall2-mac-dxmt-faults.md) [moved 2026-11-17 oversee: approach codes without context; see the source dump]
- A1 does not work. (src: knowledge/titanfall2-mac-dxmt-faults.md) [moved 2026-11-17 oversee: approach codes without context; see the source dump]
- D4 does not work. (src: knowledge/titanfall2-mac-dxmt-faults.md) [moved 2026-11-17 oversee: approach codes without context; see the source dump]
- B1 does not work. (src: knowledge/titanfall2-mac-dxmt-faults.md) [moved 2026-11-17 oversee: approach codes without context; see the source dump]

## Sources
- Main page: [[shader-compile]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]] [[mullion]] [[rosetta]] [[shader-compile]]
