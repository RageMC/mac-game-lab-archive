# DXMT device_ init-order crash (macOS 27) — 2026-10-30
- Symptom: D3D11 device creation dies with "-[NSIndexPath/NSTaggedPointerString newComputePipelineStateWithDescriptor:...] unrecognized selector" (garbage receiver 0x9090...). Seen in Yaagl 0.4.0 Genshin CN on macOS 27.0.1 (yaagl #781).
- Cause: ClearUAV ctor calls ArgumentEncodingContext::getComputePipeline() which reads ctx.device_, declared after clear_uav_cmd -> uninitialized. Heap-content dependent, so appears on new macOS.
- Fix: 3Shain/dxmt fb45156 (2026-09-30); bundled builds 654f547 (09-15) lack it; v0.80 has it. Our ~/src/dxmt-omnitroid already orders device_ first (dxmt_context.hpp ~838).
- Any wrapper bundling old DXMT on macOS 27 may show this; fix = update DXMT.
- Related: VMPal #106 crash in convert_dxbc_vertex_for_geometry_shader (GS pipeline vertex variant, Revit DX11); DXMT main 10-27 added D3D12 tessellation, GS pointlist fix, double-free fix of sm50_err.
- GPTK4/CX27 context: CX27 Apple-Silicon-only, no 32-bit bottles; D3DMetal 4 targets Metal 4; no public Wine bump list found.
