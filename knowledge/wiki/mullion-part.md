---
type: tool
title: Mullion (DXMT fork with D3D12): Part
aliases: ["mullion-part"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["knowledge/dragons-dogma-2-2054970.md", "lab/2054970/APPROACHES.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/dxmt-probe-tests.md", "knowledge/m1-apple7-metal-pitfalls.md", "knowledge/oct29-hogwarts-malloc-mullion-pso.md", "knowledge/dxmt-cx-probes-pr221.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/obelisk-mullion-unity-d3d12.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "nightforge-profiles.md", "oct29-winemac-surface-metalsharp.md"]
---
# Mullion (DXMT fork with D3D12): Part

## Current
- Status 2026-11-07: gameplay reached on Mullion main 78509d7 + archive-off (src: knowledge/dragons-dogma-2-2054970.md)
- Archive hang root cause fixed in PR #175 (src: knowledge/dragons-dogma-2-2054970.md)
- Mullion upstream: no commits after 78509d7 (2026-11-05) as of 11:50; open PRs #155, #167, #173 (src: knowledge/dragons-dogma-2-2054970.md)
- Mullion (dttdrv/mullion, PR #11 merged 2026-10-19) emulates 64-bit atomics with locks below Apple8 and reports TRUE (src: knowledge/dragons-dogma-2-2054970.md)
- Mullion v0.5-alpha.2 released (src: knowledge/dragons-dogma-2-2054970.md)
- Mullion refuses 4 KB small-alignment requests whose estimate >64 KB in PopulateWMTTextureInfo (src: knowledge/dragons-dogma-2-2054970.md)
- Mullion v102 default (no MULLION_PIPELINE_ARCHIVE=1 needed) reaches title at 24.2-25.2 fps avg with 0 faults. (src: lab/2054970/APPROACHES.md)
- Mullion v102 (lock pipelines in parts of 1048576 threads, UMax pre-check, AIRCONV 102) resolves the archive hang: DD2 title 18.4 -> 25.0 fps, GPU 40.2 -> 21.5 ms, 0 faults. (src: lab/2054970/APPROACHES.md)
- A local patch logged unix call faults, revealing a specific fault during serialization causing the hang. (src: knowledge/mullion-main-pipeline-archive-hang-dd2.md)
- Building Mullion locally required specific steps including setting PATH and using custom build scripts. (src: knowledge/mullion-main-pipeline-archive-hang-dd2.md)
- Debugging under Rosetta was challenging; `sample` and flight dumps were recommended over `winedbg` or `lldb`. (src: knowledge/mullion-main-pipeline-archive-hang-dd2.md)
- Mullion v0.4 (2026‑10‑28) installs via `install.sh --crossover`, creates `~/Library/Mullion/CrossOver` and sets the backend with `CX_GRAPHICS_BACKEND=dxmt` in the bottle’s config. (src: knowledge/dxmt-probe-tests.md)
- Mullion: 143/244 -> 318/322 tests on M1 Pro with 22 PRs (dttdrv/mullion). (src: knowledge/m1-apple7-metal-pitfalls.md)
- Mullion v0.3 on CX Preview 27 (FH5, M4, macOS 27.2): "2784 "fragment shader does not write RT color(1) required for blending" + 920 "rasterSampleCount (8) not supported (src: knowledge/oct29-hogwarts-malloc-mullion-pso.md)
- vkd3d-proton present hang (mach9 #19): (src: knowledge/oct29-hogwarts-malloc-mullion-pso.md)
- THE FINALS via FEX (eac-arm64 poc #3): "FEX "NoExec instruction in entry block (src: knowledge/oct29-hogwarts-malloc-mullion-pso.md)
- Test result (2026-10-29, CX Preview, bottle ms-base): (src: knowledge/oct29-hogwarts-malloc-mullion-pso.md)
- Mullion v0.4 is a fork of upstream DXMT from September 16 that predates PR #221. (src: knowledge/dxmt-cx-probes-pr221.md)
- Upstream DXMT's d3d11.dll does not work as a drop-in replacement due to Mullion's custom core. (src: knowledge/dxmt-cx-probes-pr221.md)
- The fork currently lacks PR #221 (commit e40c9d7) and requires its author to apply the fix. (src: knowledge/dxmt-cx-probes-pr221.md)
- CrossOver Preview and NotProton bundle a divergent DXMT build from an unpublished CodeWeavers tree that also lacks PR #221. (src: knowledge/dxmt-cx-probes-pr221.md)
- Upstream DXMT main at commit 279 is actually c9126a7, confirming the bundled version diverges from public releases. (src: knowledge/dxmt-cx-probes-pr221.md)
- MetalSharp Wine 4.0 is a native arm64 app using FEX for x86_64/i386, with no Rosetta required. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- Mullion (DXMT fork) is the default D3D10/11/12 backend, while vkd3d-proton macOS 4.5 with Apple Metal Shader Converter is opt-in. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- Dragon's Dogma 2 GPU hangs were fixed by keeping pixel shaders with wave ops on the SPIR-V path. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- D3D12 vsync cap issues present in version 3.0 are resolved in version 4.0, which removes the cap. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- CrossOver Preview 20261015 ships D3DMetal 4.0b3, making the previous b2/b3 swap test moot for this specific build. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- For CrossOver Preview, DLLs and dylibs must be swapped together to avoid page faults, as they must match. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- Mullion v0.1‑pre1 on M4/macOS 27 reports feature level 12.0, and Unity 6 games that request 12.1 fall back to D3D11 even when the config forces 12.1 → (src: knowledge/obelisk-mullion-unity-d3d12.md)
- Unity D3D12 titles cannot run because Mullion lacks the D3D11‑on‑12 bridge, causing failures such as Ball X Pit → (src: knowledge/obelisk-mullion-unity-d3d12.md)
- Mullion is a fork of DXMT from commit 7c8dee1 (16 Sep 2026), created 2026-10-05, with v0.4 released 2026-10-25 (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- Adds a DXIL front end and most of D3D12 (~28k LOC, 78k LOC tests) supporting FL 12_2, SM 6.7, RT tier 1.1, mesh/amp shaders, VRS tier 2, tiled resources tier 3, sampler feedback, D3D11On12, ExecuteIndirect (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- v0.4 adds M1/M2 (Apple7/8) support (v0.1 required M3+), 4x MSAA cap below Apple10, `install.sh --crossover <bottle>` for per-bottle CrossOver root, config via `mullion.conf` or MULLION_CONFIG_FILE, `d3d11.metalSpatialUpscale` (PR #66) for MetalFX spatial, and MULLION_TRACE_<CATEGORY> (#70) (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- Claimed performance on unspecified Mac: Black Myth Wukong 28 fps vs D3DMetal 4b3 34; God of War Ragnarök D3D12 26–28 vs 29–40 (shader-compile-skewed); 3DMark Fire Strike 7003 (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- Open issues: Onimusha Way of the Sword crash after save on M5 (#69), M1 Pro wrong shadow volumes/2D lights (#72), D3D9 layer in progress (#68) (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- Value for M1 Max: first open D3D12 path claiming M1 support; compare with D3DMetal 3 for DX12 titles; treat as pre-release (src: knowledge/mullion-and-new-wrappers-oct2026d.md)
- Mullion 0.4 supports M1/M2 and logs refused calls. (src: nightforge-profiles.md)
- Starfield on M1 Max dies with E_INVALIDARG when using NVIDIA Streamline wrappers under Mullion. (src: nightforge-profiles.md)
- MetalSharp 3.0 (wine-11.20-79) uses Mullion for D3D12 but has vsync issue: (src: oct29-winemac-surface-metalsharp.md)

## Superseded
- (none yet)

## Sources
- Parent: [[mullion]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[i64-atomics-apple7]] [[metalsharp]] [[mullion]] [[notproton]] [[rosetta]]
