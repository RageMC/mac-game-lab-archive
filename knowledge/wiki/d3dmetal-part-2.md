---
type: tool
title: D3DMetal / GPTK: Part (2)
aliases: ["d3dmetal-part-2"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/d3d12-caps-probe.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "knowledge/nectarine-engine.md", "LOCAL-INDEX.md", "knowledge/fex-aot-codemaps-winpad.md", "knowledge/dxmt-shader-ir-memory-ow2-fork.md", "knowledge/madeira-ios-dxmt-fixes.md", "knowledge/medieval-dynasty-lab.md", "cider-research-docs-sep2026.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md"]
---
# D3DMetal / GPTK: Part (2)

## Current
- D3DMetal 3.0 vs 4.0b3 capability diff (same Preview 20261015, M1 Max): 4.0b3 adds `ALLOW_TEARING`=1, `DepthBoundsTestSupported`=TRUE, `EnhancedBarriersSupported`=TRUE, OPTIONS13 unrestricted copy/alignment=TRUE, and shader model 6.7 (3.0 reported 6.6). (src: knowledge/d3d12-caps-probe.md)
- HDR-required and DXR-required titles remain blocked on M1; D3DMetal 3.0 and 4.0b3 both report Raytracing tier 0, VRS tier 0, SamplerFeedback 0, and sRGB 8-bit 100 nit output (DXR needs M3+). (src: knowledge/d3d12-caps-probe.md)
- `D3DM_SUPPORT_DXR=1` does not enable DXR on M1 Max; D3DMetal still reports Raytracing tier 0. (src: knowledge/d3d12-caps-probe.md)
- DXMT backend does not work for D3D12 in this build; `D3D12CreateDevice` fails with `0x80004002`. (src: knowledge/d3d12-caps-probe.md)
- D3DMetal backend/version can be selected via env vars; `CX_GRAPHICS_BACKEND=d3dmetal CX_GRAPHICS_BACKEND_VERSION=3` emulates D3DMetal 3.0, while version 4 or unset (src: knowledge/d3d12-caps-probe.md)
- Mullion is a D3D10/11/12→Metal translation layer (DXMT fork) that supports M1/M2 chips and adds a DXIL front end, with performance claims including 28 fps in Black Myth Wukong vs D3DMetal 4b3's 34 fps.  (src: knowledge/mullion-and-new-wrappers-oct2026d.md) (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- Cuvee builds CX 26.3 OSS Wine 11.0 with patches, including a DX12 implementation via vkd3d-proton on MoltenVK, with benchmark results such as 3DMark Steel Nomad 2372.  (src: knowledge/mullion-and-new-wrappers-oct2026d.md) (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- D3DMetal 4 beta2 has issues with 64-bit atomic shader compile errors, which can be worked around by hooking pipeline creation to stub inactive kernels. air.atomic.global.cmpxchg.weak.i64` unlowered = 64-bit atomics missing on GPU);" (src: knowledge/mullion-and-new-wrappers-oct2026d.md) (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- The dannydiaz04/m5-wine-runner provides per-title backend routing, including D3DMetal, DXMT, and MoltenVK-RT, and notes that GPTK 4 betas require newer Wine than GPTK Wine 7.7.  (src: knowledge/mullion-and-new-wrappers-oct2026d.md) (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- The renancamm/ksa-macos-molten-patcher provides a patch for KSA to work on Mac with MoltenVK.  (src: knowledge/mullion-and-new-wrappers-oct2026d.md) (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- Nectarine achieves 1.6–10x performance gains over DXVK on macOS via D3DMetal  (src: knowledge/nectarine-engine.md) (src: LOCAL-INDEX.md)
- FEX AOT code maps precompile x86 blocks to avoid JIT costs  (src: knowledge/fex-aot-codemaps-winpad.md) (src: LOCAL-INDEX.md)
- DXMT fork adds shader IR release, reducing memory footprint  (src: knowledge/dxmt-shader-ir-memory-ow2-fork.md) (src: LOCAL-INDEX.md)
- Madeira fixes DXMT, ARM64EC, and xinput issues, improving stability and performance  (src: knowledge/madeira-ios-dxmt-fixes.md) (src: LOCAL-INDEX.md)
- Medieval Dynasty runs at 145 fps with harmless log noise  (src: knowledge/medieval-dynasty-lab.md) (src: LOCAL-INDEX.md)
- D3DMetal 4.0b2 is x86_64 only, works on macOS 26 via Metal3 backend with a philippremy script that fixes the UE5.6 MaximumSamplerHeapSize assert; D3DM_MTL4=1 is only effective on macOS 27+ but Highball found an MTL4 timing bug on 27.0 so the default is D3DM_MTL4=0; DX12 maps to Metal4, DX11 to Metal3; D3DMetal DLSS maps to MetalFX via D3DM_ENABLE_METALFX=1. D3DM_MTL4=1` only effective macOS 27+, Highball found MTL4 timing bug on 27.0 -> default D3DM_MTL4=0. DX12->Metal4, DX11->Metal3. D3DMetal DLSS->MetalFX: `D3DM_ENABLE_METALFX=1`." (src: cider-research-docs-sep2026.md)
- Upstream Wine 11.11 added cross-process top-level Metal swapchain support (MR !10935) but child-window cross-process swapchain remains unimplemented (FIXME + VK_ERROR_INCOMPATIBLE_DRIVER). (src: cider-research-docs-sep2026.md)
- Highball's DXMT fork adds env var DXMT_ALLOW_CROSS_PROCESS_SWAPCHAIN=1 which removed Battle.net libcef int3 crashes on Wine 11 engines (login area then black). DXMT_ALLOW_CROSS_PROCESS_SWAPCHAIN=1` removed Battle.net libcef int3 on Wine 11 engines (login area then black)." (src: cider-research-docs-sep2026.md)
- CrossOver's Wine includes a mach_vm_remap alias in opengl32's wow64_map_buffer (since 23.5) that upstream 11.18 lacks, avoiding a shadow-buffer copy that would cause performance issues for 32-bit games. mach_vm_remap` alias in opengl32 wow64_map_buffer (since 23.5); upstream (11.18) lacks it -> shadow-buffer copy 'expect performance issues'." (src: cider-research-docs-sep2026.md)
- macOS 27 beta introduces  to run legacy Intel games without Rosetta, but it is not in the release build. "macOS 27  (beta): legacy Intel games, disables Rosetta, new system behaviour; not in release." (src: cider-research-docs-sep2026.md)
- Cider's current baseline is wine-11.18 plus CrossOver 26.3 patches and msync; wine-11.17 had startup regressions (#60327/#60331/#60337) fixed in 11.18. (src: cider-research-docs-sep2026.md)
- Per-bottle backend selection via  `[EnvironmentVariables]` with `CX_GRAPHICS_BACKEND=d3dmetal|dxmt|dxvk|wined3d` and `WINEMSYNC=1`; "Backend is NOT swapped by copying DLLs: bottle d3d11.dll stays the stock builtin; wine binaries route internally relative to CX_ROOT." (src: cx-launch-contract-decanter.md) (src: cx-launch-contract-decanter.md)
- (perl) sets `CX_APPLEGPTK_LIBD3DSHARED_PATH` to `lib64/apple_gptk/external/libd3dshared.dylib`, `DOTNET_EnableWriteXorExecute=0`, `ROSETTA_ADVERTISE_AVX=1` (any value = on; unset to disable). (src: cx-launch-contract-decanter.md) (src: cx-launch-contract-decanter.md)
- wineloader/wineserver are x86_64 (Rosetta); CX_ROOT layout: . (src: cx-launch-contract-decanter.md) (src: cx-launch-contract-decanter.md)
- CrossOver Preview  (20261014) holds only Linux distro package fixes; no macOS game fixes there. (src: cx-launch-contract-decanter.md) (src: cx-launch-contract-decanter.md)
- Decanter-style per-game config (backend + msync + AVX) can be tested by editing  only. (src: cx-launch-contract-decanter.md) (src: cx-launch-contract-decanter.md)
- CrossOver 26.1.0 (2026-04-09) fixes mouse input in many Unity games. (src: cx26-1-unity-mouse-and-wrappers.md)
- Highball wrapper gates D3DMetal behind GPTK license. (src: cx26-1-unity-mouse-and-wrappers.md)
- CrossOver Preview 20261015 is the only Preview build on this Mac. (src: cx26-1-unity-mouse-and-wrappers.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[i64-atomics-apple7]] [[moltenvk]] [[mullion]] [[rosetta]] [[shader-compile]]
