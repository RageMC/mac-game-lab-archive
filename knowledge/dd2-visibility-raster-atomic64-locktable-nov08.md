# DD2: the hot pipeline is a visibility-buffer software rasterizer; atomic64 lock table A/B (2026-11-08)

- Pipeline 054f6c09 (DD2, RE Engine) = meshlet visibility-buffer SOFTWARE RASTERIZER: DXIL resources
  StructuredBuffer<BindlessMeshInstance>, StructuredBuffer<CulledMeshletInfo>, RWVisibilityStructuredBuffer
  (RWStructuredBuffer<uint64>); per thread a row loop + pixel loop with one InterlockedMax(uint64) per pixel, result
  unused (Nanite-like). (src: lab/2054970/054f6c09-dxil.dis)
- Heavy 3D frame (11:05 run, frame 6575): GPU 53.6 ms, 054f6c09 = 26.2 ms (49%); one pass of 156 dispatches 24.4 ms.
  (src: lab/2054970/mullion-diag-frame6575.txt)
- B2 high-half fast path: 054f6c09 per draw 0.157 ms (11-07) -> 0.152 ms (11-08 11:05): small. (src: lab/2054970/mullion-diag-report-20261108-110516.txt)
- Mullion's lock table on M1 Max = bit_ceil(gpuCoreCount*4*simd_width) = 4096 locks (d3d12_device.cpp), hashed per
  word (Fibonacci), 3 device-scope fences per locked update (dxil_converter.cpp `locked`). Local patch: 64 locks a lane
  (262144), MULLION_ATOMIC64_LOCKS overrides. Result 0.152 -> 0.139 ms/dispatch (-9%). (src: lab/2054970/APPROACHES.md)
- Ruled out for DD2: swapchain frame-latency serialization (DD2 does not wait on the latency object; its waits are
  fence waits); "MTL4CommandBuffer_waitUntilCompleted 82%" in profile reports is the completion thread under
  profile mode (d3d12_command_queue.cpp:875), not render time.
- mullion-diag report runs >10 min on 1.6 GB records; slice the tail and drop passes without calibration/cmdbuf
  records (lab/2054970/diag-slice-filter.py).
- Prior art for 32-bit-only visibility buffers on M1: https://github.com/philipturner/ue5-nanite-macos/blob/main/AtomicsWorkaround
  RE Engine strand hair uses hybrid HW+SW raster: https://wccftech.com/re-engine-path-tracing-ser-restir-gi-dlss-rr/amp/

Sources: https://github.com/dttdrv/mullion (src/airconv/dxil_converter.cpp, src/d3d12/d3d12_device.cpp,
src/d3d12/d3d12_swapchain.cpp, tools/mullion-diag), lab/2054970/APPROACHES.md
