---
type: concept
title: DD2 hot pipeline = visibility-buffer SW rasterizer; atomic64 lock table A/B
aliases: ["dd2 hot pipeline = visibility-buffer sw rasterizer; atomic64 lock table a/b"]
tools: ["mullion"]
games: []
status: unknown
origin: fileback
updated: 2026-11-08
sources: ["https://github.com/dttdrv/mullion", "https://github.com/philipturner/ue5-nanite-macos/blob/main/AtomicsWorkaround", "https://wccftech.com/re-engine-path-tracing-ser-restir-gi-dlss-rr/amp/"]
---
# DD2 hot pipeline = visibility-buffer SW rasterizer; atomic64 lock table A/B

## Current
- Pipeline 054f6c09 (DD2, RE Engine) = meshlet visibility-buffer SOFTWARE RASTERIZER: DXIL resources (src: query 2026-11-08)
- Heavy 3D frame (11:05 run, frame 6575): GPU 53.6 ms, 054f6c09 = 26.2 ms (49%); one pass of 156 dispatches 24.4 ms. (src: query 2026-11-08)
- B2 high-half fast path: 054f6c09 per draw 0.157 ms (11-07) -> 0.152 ms (11-08 11:05): small. (src: lab/2054970/mullion-diag-report-20261108-110516.txt) (src: query 2026-11-08)
- Mullion's lock table on M1 Max = bit_ceil(gpuCoreCount*4*simd_width) = 4096 locks (d3d12_device.cpp), hashed per (src: query 2026-11-08)
- Ruled out for DD2: swapchain frame-latency serialization (DD2 does not wait on the latency object; its waits are (src: query 2026-11-08)
- mullion-diag report runs >10 min on 1.6 GB records; slice the tail and drop passes without calibration/cmdbuf (src: query 2026-11-08)
- Prior art for 32-bit-only visibility buffers on M1: https://github.com/philipturner/ue5-nanite-macos/blob/main/AtomicsWorkaround (src: query 2026-11-08)

## Superseded
- (none yet)

## Sources
- https://github.com/dttdrv/mullion
- https://github.com/philipturner/ue5-nanite-macos/blob/main/AtomicsWorkaround
- https://wccftech.com/re-engine-path-tracing-ser-restir-gi-dlss-rr/amp/
Related: [[mullion]]
