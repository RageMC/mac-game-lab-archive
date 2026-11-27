---
type: concept
title: DD2: Mullion dispatch parts were the GPU bottleneck (v102, +36%)
aliases: ["dd2: mullion dispatch parts were the gpu bottleneck (v102, +36%)"]
tools: ["mullion"]
games: []
status: partial
origin: fileback
updated: 2026-11-11
sources: ["https://github.com/dttdrv/mullion"]
---
# DD2: Mullion dispatch parts were the GPU bottleneck (v102, +36%)

## Current
- The 215.8 ms and 20.1 ms readings at 4096 belong to separate offline builds. The 215.8 ms reading used Mullion v0.4. The 20.1 ms reading used the 78509d7 lab runner with local AI on CPU. Compare part sizes within a build. The in-game A/B below is a separate title-screen measurement. (src: query 2026-11-09)
- Mullion (main 78509d7) d3d12_pipeline_compute.cpp: a compute pipeline whose 64-bit device atomics take locks (src: query 2026-11-09)
- Env MULLION_D3D12_THREADS_AT_ONCE=<threads> overrides the part size (d3d12_device.hpp GroupsAtOnce). MULLION_* env (src: query 2026-11-09)
- Offline bench (DD2 054f6c09 shape, lab/2054970/bench): 4096 -> 215.8 ms/dispatch, 16384 -> 54.3, 65536 -> 28.7, (src: query 2026-11-09)
- The earlier B2 "UMax fast path" patch sat in the groupshared path, not the buffer path DD2 uses: it never ran. (src: query 2026-11-09)
- Offline test recipe: meson setup build64t (same options as build64 + -Denable_tests=true), ninja the test exe, (src: query 2026-11-09)
- The numbers above (215.8 -> 17.1 ms) came from Mullion v0.4: the lab bottle mullion-scratch had CX_ROOT = (src: query 2026-11-09)
- DD2 runner build (main 78509d7 + lab patches), local AI on CPU only: parts 4096 -> 20.1 ms/dispatch, 1048576 -> 6.3 (src: query 2026-11-09)
- The in-game DD2 A/B used the real runner: title 18.4 -> 25.0 fps, GPU 40.2 -> 21.5 ms (SWEEP-20261109-0000). (src: query 2026-11-09)
- d3d12_atomic64_fallback fails with the lab's 262144-lock table only because the test finds the lock table buffer by (src: query 2026-11-09)

## Superseded
- (none yet)

## Sources
- https://github.com/dttdrv/mullion
Related: [[mullion]]
