---
type: tool
title: Mullion (DXMT fork with D3D12): Part (2)
aliases: ["mullion-part-2"]
tools: ["crossover", "dxmt", "metalsharp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["oct29-winemac-surface-metalsharp.md", "speedup-sweeps-design-nov07.md", "lab/2054970/APPROACHES.md", "notproton-overlay-design-nov08.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "lab/2054970/054f6c09-dxil.dis", "lab/2054970/mullion-diag-frame6575.txt", "lab/2054970/mullion-diag-report-20261108-110516.txt", "new source"]
---
# Mullion (DXMT fork with D3D12): Part (2)

## Current
- Jedi Fallen Order UE4 fails CreateUnorderedAccessView E_INVALIDARG for R32_UINT UAV of R8G8B8A8_TYPELESS with Mullion (#4) - typeless cast rule: D3D11 allows this when the format family matches (R8G8B8A8 vs R32 are same bit width, allowed with typeless). (src: oct29-winemac-surface-metalsharp.md)
- MetalSharp Wine 4.0 (using Mullion) shows 0  errors in Steam test, only 2 use_window_client_surface lines. "MetalSharp Wine 4.0 tar.xz (wine-11.20-87, arm64 FEX; https://github.com/metalsharp/MetalSharp-Wine/releases/download/v4.0/metalsharp-wine-4.0-arm64.tar.xz, 910MB): 0 , only 2 use_window_client_surface lines (use 1 then use 0, no detach-ignore); CEF webhelper child processes launched." (src: oct29-winemac-surface-metalsharp.md)
- The profiling mode MULLION_DIAG=profile has only been tested on the menu; it still needs to be run during gameplay. (src: speedup-sweeps-design-nov07.md)
- The sweep configuration file sweep-flow.json used for automated variant testing is currently unverified. (src: speedup-sweeps-design-nov07.md)
- After the first variant run, slot 2 is occupied; resetting it requires locating the save file and checking Steam Cloud status. pick\"); resetting slot 2 needs the save-file location and a Steam Cloud check." (src: speedup-sweeps-design-nov07.md)
- NotProton silently drops MULLION_* env vars from Steam launch options; use  instead. "MULLION_* in a Steam launch option is silently dropped: any earlier MULLION_* A/B done through launch options did not test anything." (src: lab/2054970/APPROACHES.md)
- Correct env var for Mullion diagnostics output path is MULLION_DIAG_PATH, not MULLION_DIAG_DIR. (src: lab/2054970/APPROACHES.md)
- Mullion lane is a handler (tools/notproton-mullion.py) in the NotProton overlay; the overlay restores lib/dxmt (archive-off build) from the previous Mullion runner when the newest one lost it. (src: notproton-overlay-design-nov08.md)
- Mullion build  used in 2026-11-08 DD2 testing "Runner: the run log shows the Mullion build crossover-27.0.0.41073-mullion via notproton-mullion-rosetta-41073 (DXMT)." (src: lab/2054970/APPROACHES.md)
- Test environment variables for Mullion ray tracing and debugging: MVK_CONFIG_ENABLE_EXPERIMENTAL_RAY_TRACING=1; MULLION_GPU_FAMILY=Apple7; MULLION_FLIGHT=exit; MULLION_D3D12_DUMP_FRAMES=1 (src: lab/2054970/APPROACHES.md)
- DD2 menu performance on Mullion: 28-33 fps, 17 ms GPU-side ceiling, periodic drops to 15 fps (src: lab/2054970/APPROACHES.md)
- Installer CodecCheck throws UniversalApiContract TypeLoadException at startup, known NO-LAUNCH issue (src: lab/2054970/APPROACHES.md)
- Run terminated at 301 s with SIGTERM (status 143) , source unidentified (runner timeout/coexist stop candidates) "Run 11:05 ended at 301 s with status 143 (SIGTERM) after ; no game exception. Requested 1500 s. The source of the signal is unidentified (candidates: runner timeout/coexist stop)." (src: lab/2054970/APPROACHES.md)
- Mullion upstream has no commits after 78509d7 as of 13:35 on 2026-11-08; new open PRs #176 and #177 do not touch atomics (src: lab/2054970/APPROACHES.md) (src: lab/2054970/APPROACHES.md)
- Mullion's lock table on M1 Max consists of 4096 locks, calculated as bit_ceil(gpuCoreCount*4*simd_width) (src: lab/2054970/APPROACHES.md) locked`)." (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- The lock table uses Fibonacci hashing and creates three device‑scope fences per locked update (src: lab/2054970/APPROACHES.md) locked`)." (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- DD2’s hot pipeline 054f6c09 is a meshlet visibility‑buffer software rasterizer using DXIL resources and an InterlockedMax(uint64) per pixel (src: lab/2054970/054f6c09-dxil.dis) (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- In a heavy 3D frame (frame 6575, 11:05), the GPU spent 53.6 ms total, with pipeline 054f6c09 consuming 26.2 ms (49 %) (src: lab/2054970/mullion-diag-frame6575.txt) (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- The B2 high‑half fast path for pipeline 054f6c09 measured 0.152 ms per draw on 2026‑11‑08 (src: lab/2054970/mullion-diag-report-20261108-110516.txt) (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- DD2 does not wait on swapchain latency objects; its waits are fence waits, so swapchain frame‑latency serialization is not the cause of hangs (src: lab/2054970/APPROACHES.md) MTL4CommandBuffer_waitUntilCompleted 82%\" in profile reports is the completion thread under profile mode (d3d12_command_queue.cpp:875), not render time." (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- Prior art for 32‑bit‑only visibility buffers on M1 is documented at https://github.com/philipturner/ue5-nanite-macos/blob/main/AtomicsWorkaround (src: new source) (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- for 64-bit UMax-unused on buffers in shaders whose only i64 atomics are such maxes (src: lab/2054970/APPROACHES.md) (src: lab/2054970/APPROACHES.md)
- DD2 title scene on Mullion v102: 18.4 -> 25.0 fps, GPU 40.17 -> 21.51 ms/frame, p99 80.6 -> 52.3, 0 faults in 3 runs. (src: lab/2054970/APPROACHES.md)
- New bottleneck identified: frame ~40 ms with GPU ~21 ms indicates CPU/submission-bound (DD2 is CPU-heavy on PC too). (src: lab/2054970/APPROACHES.md)
- Risk: Metal documents no forward-progress guarantee between threadgroups; Apple GPUs failed occupancy-bound progress model (Sorensen et al., OOPSLA 2021). (src: lab/2054970/APPROACHES.md)
- hibit (MULLION_ATOMIC64_UMAX=hibit) reduces bench atomic64 from 6.3 -> 4.3 ms but no in-game gain while CPU-bound. check", hibit stays opt-in. [...] hibit: MULLION_ATOMIC64_UMAX=hibit: bench 6.3 -> 4.3 ms, no in-game gain while CPU-bound; retry once CPU is fixed" (src: lab/2054970/APPROACHES.md)

## Superseded
- MULLION_DIAG environment variable can be passed via Steam LaunchOptions to affect Mullion behavior, as confirmed on 2026-11-07. (src: speedup-sweeps-design-nov07.md) - superseded 2026-11-19 by lab/2054970/APPROACHES.md (NotProton drops MULLION_* from Steam launch options; the 11-07 "confirmed" note predates that finding)
- (none yet)

## Sources
- Parent: [[mullion]]
Related: [[crossover]] [[dragons-dogma-2]] [[dxmt]] [[i64-atomics-apple7]] [[metalsharp]] [[mullion]] [[notproton]] [[rosetta]]
