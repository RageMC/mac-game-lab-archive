# M1 Max (Apple7) pitfall check vs DXMT / D3DMetal (2026-10-29)
Repros from partprogramming09/m1-gpu-translation-notes, run on M1 Max (macOS 27, Metal 4) via `xcrun swift` from /tmp/m1repro:
- metal_samplers: maxArgumentBufferSamplerCount=1024; identical descriptors -> 1 gpuResourceID (dedup works), 2048 distinct -> 2048 distinct IDs (no error reported by API; wrong sampling past limit is the note's claim, not shown by this repro).
- metal_texture_type_mismatch: 2D read as texture2d_array: layer reads fine at mip0; mip lods>0 returned WRONG values ("lod 2 got 9 want 11") in the 2D-read-as-array/other-direction cases; 1-layer array view control PASS. Confirms silent wrong results on M1 Max.
- metal_atomic64_minmax: FAIL "AGXMetalG13X: Unsupported i64 atomic operation for given target" (supportsFamily apple7 true, apple8/9 false).
## DXMT (3Shain/dxmt main, source grep)
- Atomics: DXIL AtomicRMW is passed through unchanged (dxil_converter_base.cpp ~580, EmitAtomicRMW) -> a 64-bit atomic min/max in SM6.6 DXIL would hit the same compiler error on Apple7. No Apple7 gating/emulation found. But D3D12 CheckFeatureSupport caps HighestShaderModel at 6.0 (d3d12_device.cpp:277) so SM6.6 titles are not expected to take this path yet; Int64ShaderOps=TRUE is reported though.
- Samplers: D3D12 sampler heap = per-descriptor Sampler objects + argument buffer of gpuResourceIDs (d3d12_descriptor_heap.cpp ~450); no dedup/rounding of LOD bias/aniso, no 1024 guard. A heap >1024 distinct samplers would hit the Apple7 limit. air.max_samplers=16 for D3D11 path (fine).
- Array views: descriptor metadata stores array length (TextureMetadata); shaders have distinct texture2d vs texture2d_array cases keyed on declared resource type; bindless D3D12 type-mismatch handling not verified (no "always array" code seen).
- DXMT issues (search): none mention M1/Apple7/atomic64/sampler limit; Apple7 only used for D3D11 feature level 11_1 vs 11_0 (d3d11.cpp:59) and a tessellation check (d3d11_pipeline_ts.cpp:136).
## D3DMetal: closed source, not checkable. Note UE5.6 D3DMetal 3.0 assert GGlobalSamplerDescriptorHeapSize<=MaximumSamplerHeapSize is sampler-heap-size related (see GAME-COMPAT).
## Conclusion: pitfalls are real on M1 Max; 64-bit atomics and sampler count are the plausible DXMT-D3D12/UE5 risks, but no owned game shows a matching symptom yet. Not tested in any game.
Source: https://github.com/partprogramming09/m1-gpu-translation-notes ; https://github.com/3Shain/dxmt
