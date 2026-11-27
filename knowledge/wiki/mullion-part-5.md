---
type: tool
title: Mullion (DXMT fork with D3D12) (continued: mullion-part-5)
aliases: ["mullion-part-5"]
tools: ["d3dmetal", "metalsharp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-13
sources: ["knowledge/dragons-dogma-2-2054970.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/dxmt-cx-probes-pr221.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/oct29-hogwarts-malloc-mullion-pso.md", "knowledge/obelisk-mullion-unity-d3d12.md", "knowledge/m1-apple7-metal-pitfalls.md", "knowledge/dxmt-probe-tests.md", "nightforge-profiles.md", "oct29-winemac-surface-metalsharp.md", "speedup-sweeps-design-nov07.md", "lab/2054970/APPROACHES.md", "notproton-overlay-design-nov08.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "lab/2054970/SWARM.md", "dd2-mullion-env-knobs-nov09.md", "process-safety-pkill-argv-nov10.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10b.md", "oversee-sweep-starvation-nov10.md", "lab/526870/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "watch-recheck-nov13c.md"]
---
# Mullion (DXMT fork with D3D12) (continued: mullion-part-5)

## Current
- B (ac4b287) is not worse than A (78509d7): no faults, p99/GPU ms marginally lower. (src: lab/2054970/APPROACHES.md)
- Auto-sweep queued for STACKED test of MVK_CONFIG_USE_METAL_PRIVATE_API=1 (auto-20261110-225449.json; results in SWEEP-*.md). (src: lab/2054970/APPROACHES.md)
- M1 (Apple7) lacks 64-bit atomic min/max; Apple8+/Apple9 have them, explaining why MULLION_ATOMIC64_UMAX=hibit showed no FPS change on M1 Max. (src: oversee-sweep-starvation-nov10.md)
- DD2 sweep 20261111-0047 (prologue-type scene, Metal HUD, 120 s): base 20.3 fps; WINEMSYNC=1 alone 37.6; MULLION_D3D12_METAL4=0 + METAL3_EVENT_WAIT=0 25.0; all three stacked 32.8. 32.8 belongs to the stack, not to one var. (src: lab/2054970/SWEEP-20261111-0047.md)
- 2026-11-11 auto-sweep queued: STACKED test of MULLION_D3D12_GPU_ERRORS=1 MULLION_D3D12_ISOLATE=1 (auto-20261111-103047.json; results in SWEEP-*.md) (src: lab/2054970/APPROACHES.md)
- Auto-sweep queued test of MVK_CONFIG_SYNCHRONOUS_QUEUE_SUBMITS=1. (src: lab/526870/APPROACHES.md)
- Auto-sweep queued test of MULLION_AIRCONV_SKIP=cbuffer-bounds. (src: lab/526870/APPROACHES.md)
- Auto-sweep queued test of ROSETTA_ADVERTISE_AVX=1. (src: lab/526870/APPROACHES.md)
- Auto-sweep queued test of D3DM_SUPPORT_DXR=0; WINEESYNC=1. (src: lab/526870/APPROACHES.md)
- Mullion v0.5+ enables persistent Metal pipeline archives (pipelines_*.metallib) to store compiled pipelines beside the shader cache, avoiding recompilation on second launch. (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion's MULLION_AIRCONV_SKIP=cbuffer-bounds skips constant-buffer bounds checks, improving Starfield from 13.3 to 16 FPS with no visible glitches. (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion's MULLION_FLIGHT=exit captures flight recorder logs at clean exit to ~/Library/Logs/Mullion, revealing startup device queries and capability rejections. (src: inbox/SPEEDUP-VERIFIED.md)
- MetalSharp-Wine links Mullion to Apple's Metal Shader Converter (MSC) for faster DXIL/DXBC to Metal library conversion, reducing shader compilation stalls. (src: inbox/SPEEDUP-VERIFIED.md)
- NotProton and Mullion improve compatibility with Windows Steam games (src: inbox/SWARM-SELF.md)
- MULLION_GPU_FAMILY masks capability queries to force older‑GPU fallback paths on an M1 Max, aiding debugging. " ([CODE.md 1.5](CODE.md#1-design)) masks selected capability queries, so the fallback paths an older Mac takes can run on a newer one: `tests/run.py` runs each test as the Mac's own GPU, as Apple9, Apple8 and Apple7, and as those three with Direct3D 12 kept off Metal 4, unless `-`" (src: inbox/SPEEDUP-VERIFIED.md)
- PlayHub's auto-backup watcher saves D3DMetal shader caches after compilation, preventing costly re‑compiles from macOS cache clean‑ups. (src: inbox/SPEEDUP-VERIFIED.md)
- D3DMetal, unlike DXVK, correctly emulates geometry shaders, essential for Unreal Engine and other geometry‑shader games. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting MULLION_LOG_PATH and MULLION_TRACE_GPU=1 enables detailed per‑DLL logs and GPU tracing for Mullion, speeding debugging over generic WINEDEBUG. (src: inbox/SPEEDUP-VERIFIED.md)
- Using FSR 3.1 Quality or Balanced upscaling can boost framerates on M1 Max, similar to ROG Ally recommendations. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (2026-11-17 oversee) "METAL4=0 -> 32.8 fps" and "WINEMSYNC=1 -> 32.8 fps": both misread the stack-all row. (src: lab/2054970/SWEEP-20261111-0047.md)
- (none yet)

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
Related: [[d3dmetal]] [[dragons-dogma-2]] [[i64-atomics-apple7]] [[metalsharp]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
