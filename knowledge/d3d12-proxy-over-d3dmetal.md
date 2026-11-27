# D3D12 proxy in front of D3DMetal (FH5 fix, 2026-11-05)
xvferxedd/fh5-d3dmetal-fix: a d3d12.dll proxy (apd12.dll/.so) forwards to the real D3DMetal d3d12.dll (HB_D3D12_REAL) and patches behaviours D3DMetal gets wrong/lacks; plus two ntdll patch tools that only accept the exact Highball r28 ntdll. Matches D3DMetal 4.0b3. Kill switch HB_D3D12_TSSHIM=0, HB_DESC_STRIDE=0 disables descriptor-stride patch, HB_DEBUG=1 logs to C:\highball\logs. Other hardware/builds untested (author hardware not stated).
Open: could the same proxy idea address Dragon's Dogma 2 "Unsupported graphics card" (missing caps)? Unverified.
Related: padbridge (IOKit interpose for 8BitDo in KCD2, Bridgeplay) shows DYLD-inserted dylib approach for controllers.

## Study result (README fetched 2026-11-05)
Patches in the proxy d3d12.dll (src/d3d12.c + headers):
1. Timestamp shim: D3DMetal 3.0/4.0 EndQuery/ResolveQueryData do nothing for timestamp heaps; proxy answers from CPU clock. Off: HB_D3D12_TSSHIM=0.
2. Descriptor stride: D3DMetal CBV/SRV/UAV increment = 24, NVIDIA/Mullion = 32. Proxy reports 32, hands out fake heap start handles, translates every handle back to 24-byte layout (stride.h). Fixes 0x800705AA (~240k descriptors needed vs ~234k at 24). Off: HB_DESC_STRIDE=0.
3. Dual-source blend rewrite: SRC1 blend factors rewritten to single-source when PS lacks SV_Target1 (fixes black objects; 2784 pipelines).
4. Small: CheckFeatureSupport(SHADER_MODEL) retried with lower values; MSAA depth ResolveSubresource assertion dropped; APPEND_ALIGNED_ELEMENT offsets explicit; RT0 blend off with no RT; CheckInterfaceSupport (UMD version, HB_UMD_VERSION) answered by proxy.
5. unwindguard.h: first-chance handler for AVs in RtlVirtualUnwind(2) called from game code. 6. dxil_shadingrate.c: SV_ShadingRate -> SV_ViewportArrayIndex. 7. memfix.h: K32GetProcessMemoryInfo clamped to real RAM (Wine reports ~140 GB).
GPU identity is NOT in the proxy: launch env D3DM_VENDOR_ID=4318 D3DM_DEVICE_ID=10118 (RTX 4070 description).
Setup: Apple Silicon + Rosetta, Bridgeplay 0.7.62, Highball CrossOver 26.3 r28, GPTK 4.0b3 (apd12.dll hash matches only that); ntdll tools accept only r28 ntdll sha e606762e...; build via Docker llvm-mingw (we have no docker; x86_64-w64-mingw32-gcc exists). GPL-3.0. Tested only on M5 Air 16GB.
Verdict for DD2: generic technique (rename real d3d12.dll, export-forward, hook ID3D12Device::CheckFeatureSupport) fits. DD2 "Unsupported graphics card" cites AtomicInt64OnDescriptorHeapResourceSupported (D3D12_OPTIONS11 cap). Proxy could report TRUE, plus D3DM_VENDOR/DEVICE_ID env. Risk: Metal may not do 64-bit atomics on Apple7 (M1; see m1-apple7-dxmt-d3dmetal-check.md), so spoof could crash later in shaders. Not built: needs vtable-wrapping device proxy; DD2 lane is NotProton+Rosetta (not Highball r28); untested. First cheap try: D3DM_VENDOR_ID/DEVICE_ID env only, no proxy.
