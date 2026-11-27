---
type: tool
title: DXMT (D3D10/11 -> Metal): Part (2)
aliases: ["dxmt-part-2"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/dxmt-forks-d3d12.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "knowledge/fex-aot-codemaps-winpad.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "car-mechanic-sim-2021-runs10-16.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "compat-sources.md", "cs2-repro.md", "d3dmetal-sync-overhead-apple-forum.md", "dxmt-d3d9-omnitroid.md", "dxmt-gs-vertex-crash-vmpal106.md", "dxmt-init-order-macos27-crash.md"]
---
# DXMT (D3D10/11 -> Metal): Part (2)

## Current
- elseform/dxmt-wine (anomaly-2026.10.10) fixes a MetalFX/DLSS motion-vector fence bug (5800422) where the downscaled-MV write used key 0 so it was not fence-tracked before the temporal scaler read; "Upstream main still has the `0`." (src: knowledge/dxmt-forks-d3d12.md)
- "first open D3D12 path that claims M1 support; compare with D3DMetal 3 for DX12 titles" (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- "M1/M2 (Apple7/8) supported (0.1 needed M3+)" (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- "could eliminate stutter in FEX-under-Wine games on Mac" (src: knowledge/fex-aot-codemaps-winpad.md) (src: LOCAL-INDEX.md)
- "D3D12 tiled resource support and a critical MetalFX DLSS write fence bug" (src: knowledge/dxmt-forks-d3d12.md) (src: LOCAL-INDEX.md)
- BG3 launcher crashes under FEX but swapping to bin/bg3_dx11.exe with CX_GRAPHICS_BACKEND=dxmt yields a full 300 s run, DXMT D3D11 FL11_1, ~58 fps on the in-game EULA screen (src: bg3-launcher-bypass.md)
- Steam launch-option wrapper (CX_GRAPHICS_BACKEND=dxmt /path/wrapper.sh %command%) that swaps Launcher\LariLauncher.exe -> bin/bg3_dx11.exe in argv works for games whose launcher breaks CX_GRAPHICS_BACKEND=dxmt /path/wrapper.sh %command%`) that swaps `Launcher/LariLauncher.exe` -> `bin/bg3_dx11.exe` in argv" (src: bg3-launcher-bypass.md)
- D3DMetal is not available on the FEX runner (NotProton drops CX_GRAPHICS_BACKEND=d3dmetal on aarch64-unix) (src: bg3-launcher-bypass.md)
- DXMT can launch Car Mechanic Simulator 2021 but the screen remains black, indicating a rendering issue not due to deadlock. master texture limits Source 1, Destination 0\")" (src: car-mechanic-sim-2021-runs10-16.md)
- Setting DXMT_LOG_LEVEL=info and DXMT_LOG_PATH via launchctl creates log files but they remain empty, indicating DXMT reports no errors. (src: car-mechanic-sim-2021-runs10-16.md)
- DXMT can export frames via shared GPU textures, H.265 stream to Quest (src: cellar-steam-launch-fixes.md)
- A Vulkan layer for live frame inspection on MoltenVK, works under Rosetta x86_64 (src: cellar-steam-launch-fixes.md)
- McKack/overpass-wine commits can be a source for Steam/CEF stability patches (src: cellar-steam-launch-fixes.md)
- DXMT can run the current Windows Steam client in Wine on macOS with fixes (src: cellar-steam-launch-fixes.md)
- Upstream DXMT returns E_FAIL for HWND of another process; Highball fork adds  env var which removed Battle.net libcef int3 on Wine 11 engines. "Upstream DXMT returns E_FAIL for HWND of other process; Highball fork env  removed Battle.net libcef int3 on Wine 11 engines (login area then black)." (src: cider-research-docs-sep2026.md)
- Result: 794 appids, 1,606 entries. Backends across entries: dxmt 1286, dxvk 112, d3dmetal 93, vkd3d 65, none 43, wined3d 7. (src: compat-sources.md)
- Upstream piwas-21/cs2-apple-silicon uses  with Sikarugir Wine 10.0 and MSync. "Upstream pins (profiles/bottle-recipe.yaml, docs/architecture.md): Sikarugir Wine 10.0 (`wine-10.0 (Sikarugir)`, WS12WineSikarugir10.0_6), DXMT v0.80 (builtin build, DLLs in the Wine tree, d3d11/dxgi overrides OFF), MSync, cs2.exe compat mode win8 (audio fix), bottle-wide win10." (src: cs2-repro.md)
- Upstream reports  "Upstream says Gcenx Wine 11.15 and CrossOver 24.0.7 (Wine 9.0) fail for Steam/DXMT." (src: cs2-repro.md)
- D3DMetal adds ~30‑42% frame‑time overhead on D3D12 games, so D3D11 titles should prefer DXMT on Apple Silicon.  (src: d3dmetal-sync-overhead-apple-forum.md) (src: d3dmetal-sync-overhead-apple-forum.md)
- 2026-10-30 OmniTroid/dxmt METAL_NOTES: sample_compare on Depth32Float_Stencil8 returns 0, requiring shader-side compare (src: dxmt-d3d9-omnitroid.md)
- 2026-10-30 OmniTroid/dxmt METAL_NOTES: lodBias sampler property only available on macOS 26+ (src: dxmt-d3d9-omnitroid.md)
- 2026-10-30 OmniTroid/dxmt METAL_NOTES: gather order is (x0,y1),(x1,y1),(x1,y0),(x0,y0) (src: dxmt-d3d9-omnitroid.md)
- 2026-10-30 OmniTroid/dxmt METAL_NOTES: pixel centers require +0.5 viewport shift (src: dxmt-d3d9-omnitroid.md)
- 2026-10-30 OmniTroid/dxmt METAL_NOTES: depthClipMode Clamp required for pretransformed draws (src: dxmt-d3d9-omnitroid.md)
- 2026-10-30 OmniTroid/dxmt METAL_NOTES: float depth-bias rule 2^(e-23) applied in pixel shader (src: dxmt-d3d9-omnitroid.md)
- 2026-10-30 Upstream DXMT forbids AI-written code, so OmniTroid/dxmt D3D9 fork stays separate (src: dxmt-d3d9-omnitroid.md)
- VMPal #106 reports SIGSEGV in  with garbage fault address 0x9de5801b58 on Revit 2027 DX11, "regression since 0.78", root cause unknown. "Issue: Revit 2027 DX11, fault addr 0x9de5801b58 (garbage, not null), thread = shader compile worker; "regression since 0.78". Issue has no root cause." (src: dxmt-gs-vertex-crash-vmpal106.md)
- Fork analysis shows no null deref in  itself; garbage address suggests UAF/race or corrupt SM50ShaderInternal; not reproduced (no Revit). "Fork read (src/airconv/dxbc_converter_gs.cpp:521): no null deref in the function itself (ia_layout use at :603 guarded by is_indexed_draw; pso_data guarded; pGeometryStage only ->gs_input_primitive). Shaders live in PipelineCache::shaders_ for device lifetime, so no dangling ManagedShader. Garbage address suggests UAF/race or corrupt SM50ShaderInternal (not found); not reproduced (no Revit)." (src: dxmt-gs-vertex-crash-vmpal106.md)
- Real bug found and fixed in fork:  read `use_msad`/`use_samplepos` from GS instead of VS, causing VS using msad/sample_pos to get no linked helper (miscompile, not the segv). Fix uses pVertexShader. "Real bug found+fixed in fork: SM50CompileGeometryPipelineVertex (dxbc_converter.cpp ~1500) read use_msad/use_samplepos from the GS instead of the VS, so VS using msad/sample_pos got no linked helper (miscompile, not the segv). Fix: pVertexShader." (src: dxmt-gs-vertex-crash-vmpal106.md)
- Static test  validates the fix (unfixed=FAIL, fixed=PASS); not built/run on hardware. "Test: tests/dxmt-gs-vertex-linkinfo.sh (static grep; unfixed=FAIL, fixed=PASS). Not built/run on hardware." (src: dxmt-gs-vertex-crash-vmpal106.md)
- Fix not posted upstream; commit d162ea4 (gs pointlist) already in fork history. (src: dxmt-gs-vertex-crash-vmpal106.md)
- DXMT device_init-order crash on macOS 27 (2026-10-30): D3D11 device creation dies with  (garbage receiver 0x9090...). Seen in Yaagl 0.4.0 Genshin CN on macOS 27.0.1 (yaagl #781). (src: dxmt-init-order-macos27-crash.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
