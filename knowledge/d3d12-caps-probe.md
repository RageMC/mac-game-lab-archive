# D3D12 caps probe: what D3DMetal / vkd3d-proton report here (2026-10-28)
Purpose: match game init crashes against reported caps (see ds2-d3dmetal-feature-checks.md; Decima aborts on ALLOW_TEARING=0, DepthBounds=FALSE, SDR-only).
- Tool: ~/dxmt230/capsprobe-src/d3d12caps.cpp (mingw `x86_64-w64-mingw32-g++ -O2 -static ... -ldxgi -ldxguid -luuid`), exe ~/dxmt230/capsprobe-out/d3d12caps.exe, outputs in capsprobe-out/final/. Scratch bottle ~/dxmt230/scratch/bottles-{cx,np}/probe only.
- Run: `CX_BOTTLE_PATH=... CX_GRAPHICS_BACKEND=d3dmetal <runner>/bin/wine --bottle probe --wait-children d3d12caps.exe` (NotProton: also CX_ROOT=runner/CrossOver). Backends: `d3dmetal` or `dxmt` switch works from env alone; do NOT copy gptk DLLs into the bottle (no effect; useless).
- Tell which backend ran: d3dmetal => adapter "AMD Compatibility Mode" (DXGI vendor spoof); dxmt => "Apple M1 Max" 106b. `[fsr4]` log lines appear only when D3DMETAL_FRAMEWORK_PATH (FSR4 build) is inherited from launchctl; use `env -u D3DMETAL_FRAMEWORK_PATH -u D3DM_ENABLE_METALFX -u FSR4_REPLACE` for stock D3DMetal.
## Results on M1 Max, macOS 27.2 (CX Preview 20261015 and NotProton runner crossover-27.0.0.41073-fex: byte-identical output)
D3DMetal: DXGI ALLOW_TEARING = **1**; D3D12 OPTIONS2 DepthBoundsTestSupported = **TRUE**; IDXGIOutput6 colorspace 0 (sRGB, 8-bit, 100 nit; HardwareComposition flags 3); FL 12.2 max; SM 6.7; root sig 1.2 highest; ResourceBinding tier 3, tiled tier 2, ROV yes, WaveOps 32 lanes, Int64 ops, Mesh shader tier 10, barycentrics, enhanced barriers, RenderPasses 2, Raytracing tier 0 (D3DM_SUPPORT_DXR=1 changed nothing on M1; DXR needs M3+), VRS 0, sampler feedback 0, Device5/8/10 yes, MSAA 2x/4x ok, 8x not, UMA reported FALSE. Adapter vendor: stock = AMD 1002:66af; FSR4-patched framework = NVIDIA 10de:2684. dedVRAM 55.7 GB.
DXMT backend (`dxmt`): D3D12CreateDevice fails 0x80004002 (DXMT has no D3D12 in this build); DXGI: Apple M1 Max, ALLOW_TEARING 1, HardwareComposition 0.
## Caveat / open
- This does NOT reproduce the DS2-Mac report (tearing 0, depth bounds FALSE): D3DMetal here (Preview ships 3.0 in apple_gptk3 and 4.0b3 in apple_gptk; which one the default picks is not verified) reports them TRUE. So the DS2 failure was probably an older D3DMetal (macOS 26.4, Preview 20260323) or other path; if a game crashes at init, diff its cap queries against these files rather than assuming the DS2 cause.
- Not tested: CrossOver 26.3 stable (not installed), M3+/HDR display, other hardware.

## D3DMetal 3.0 vs 4.0b3 diff (2026-10-29, same Preview 20261015, M1 Max, scratch bottle probe, no game running)
Stable CX 26.3 is NOT installed; its D3DMetal 3.0 was emulated with Preview's own `lib/apple_gptk3` via env `CX_GRAPHICS_BACKEND=d3dmetal CX_GRAPHICS_BACKEND_VERSION=3` (version 4 and unset = identical = gptk 4.0b3 default). Outputs: ~/dxmt230/capsprobe-out/final/cx-ver3.txt, cx-ver4.txt, cx-verdefault.txt. Use an absolute exe path (relative name: "cannot execute").
| Cap | D3DMetal 3.0 | D3DMetal 4.0b3 | Games affected |
|---|---|---|---|
| DXGI ALLOW_TEARING (CheckFeatureSupport) | hr OK but value=56833 (garbage, never written => treated unsupported) | 1 | Decima/DS2 (aborts on tearing=0); UE5 DX12 swapchains with ALLOW_TEARING flag (Palworld-class, MHW, BMW, Marvel Rivals, THE FINALS); GTA V Enhanced |
| OPTIONS2 DepthBoundsTestSupported | FALSE | TRUE | DS2 (Decima), UE5 DX12 (depth-bounds in lighting) |
| OPTIONS12 EnhancedBarriersSupported | FALSE | TRUE | UE5.5+/5.6 DX12 (enhanced barriers path), GTA V Enhanced |
| OPTIONS13 UnrestrictedBufferTextureCopyPitch / UnrestrictedVertexElementAlignment | FALSE | TRUE | UE5 DX12 copy paths; RAGE/GTA V Enhanced |
| Highest shader model (asks 6_7) | 6.6 | 6.7 | UE5.6 `-dx12` SM6.6+/6.7 shaders; Call of Duty/BO3 (d3d11 path separately broken) |
| Video memory budget | 111 GB | 55.7 GB | none (cosmetic) |
Identical on both: FL 12.2, root sig 1.2, binding tier 3, tiled tier 2, WaveOps 32, Int64, **Mesh shader tier 10, barycentrics, view instancing 2, RenderPasses 2, Device5/8/10**, MSAA 2x/4x. Still missing on BOTH (not a 3-vs-4 gap): Raytracing tier 0 (M1; DXR needs M3+), VRS tier 0, SamplerFeedback 0, WaveMMA 0, work graphs (no OPTIONS21 exposed), HDR (sRGB 8-bit 100 nit output colorspace), TileBasedRenderer/UMA reported FALSE.
=> The 3.0 gap explains DS2-type init aborts (tearing + depth bounds) on stable; 4.0b3 fixes them. Remaining blockers for HDR-required/DXR-required titles are hardware/Apple-side.
