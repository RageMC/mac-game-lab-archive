---
type: game
title: "Dragon's Dogma 2: Part (10) ac4b287 A/B, queued-sweep and swarm-suggestion history"
aliases: ["dragons-dogma-2-part-10"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "moltenvk", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-11
sources: ["lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md"]
---
# "Dragon's Dogma 2: Part (10) ac4b287 A/B, queued-sweep and swarm-suggestion history"

## Current
- WINEMSYNC=1 tested and rejected: no FPS gain in multiple sweeps (20261108-2143: 17.5 vs base 17.8 fps; 20261108-2210: 17.1 vs base 18.2 fps; 20261109-1656: 18.8 vs base 20.8 fps; 20261110-0825: 22.5/21.3 vs base 24.3 fps) (src: lab/2054970/SWARM.md)
- REFramework loading in DD2 under NotProton is queued but NOT RUN (2026-11-10)  (src: mods-on-mac.md) (src: mods-on-mac.md)
- A2 (RUNNING): gameplay fps at benchmark's settings via sweeps/newgame-20261110.json with fixed flow; then read Options and set ComputerBase's settings (1080p, max preset, FSR Q, RT off) (src: lab/2054970/APPROACHES.md)
- H2 (QUEUED): test if 64-bit atomic emulation is GPU cost via MULLION_ATOMIC64_UMAX=racy (TEST ONLY, no lock = upper bound) / base-2 / hibit, 180s each in creator scene (src: lab/2054970/APPROACHES.md)
- 2026-11-10 14:03 auto-sweep queued testing MULLION_AIRCONV_SKIP=cbuffer-bounds, MVK_CONFIG_FAST_MATH_ENABLED=1, MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=0/1, MVK_CONFIG_SHOULD_MAXIMIZE_CONCURRENT_COMPILATION=1 (src: lab/2054970/APPROACHES.md)
- 2026-11-10 16:33 auto-sweep queued testing DXMT_ENABLE_NVEXT=1 (src: lab/2054970/APPROACHES.md)
- Lab DD2 lane uses Mullion 78509d7 (merge of PR #164 d3d12-stitch-passes, 2026-11-05) in ~/src/mullion-main. (src: mullion-main-ac4b287-nov10.md)
- Lab patches re-applied on ac4b287 with conflicts only in airconv_public.h (AIRCONV_VERSION 102 vs local 103) and tests/d3d12/meson.build. (src: mullion-main-ac4b287-nov10.md)
- Upstream changes in dxil_converter.cpp, d3d12_command_list.cpp, d3d12_device.cpp, winemetal_thunks.c, d3d12_command_allocator.cpp applied without conflict; lab's atomic64 changes not covered upstream. (src: mullion-main-ac4b287-nov10.md)
- Allocator-reset / archive patches not re-evaluated against upstream #175 yet; not verified in a run. (src: mullion-main-ac4b287-nov10.md)
- Built x86_64 only (recipe from mullion-main-pipeline-archive-hang-dd2.md); aarch64 not built. (src: mullion-main-ac4b287-nov10.md)
- Lab patches re‑applied on upstream ac4b287 (AIRCONV_VERSION 103) built into new runner crossover‑27.0.0.41073‑mullion‑ac4b287; DD2 stays pinned on the old tool (src: lab/2054970/APPROACHES.md)
- A/B test of Mullion 78509d7 vs ac4b287 in DD2 menu scene shows ac4b287 averages ~25.05 fps vs ~24.8 fps (+1%), inside noise (<5% rule), so NOT adopted; tool restored to notproton-mullion-rosetta-41073. (src: mullion-main-ac4b287-nov10.md)
- Mullion ac4b287 with MULLION_PIPELINE_ARCHIVE=1 still stalls in 'Compiling shaders' (~4 min) and does not reach the scene; unchanged from previous archive hang. (src: mullion-main-ac4b287-nov10.md)
- Latest Mullion release remains v0.5-alpha.2 (2026-11-03). (src: mullion-main-ac4b287-nov10.md)
- 2026-11-11 auto-sweep queued: STACKED test of MVK_CONFIG_USE_METAL_ARGUMENT_BUFFERS=1; MVK_CONFIG_FAST_MATH_ENABLED=2 (src: lab/2054970/APPROACHES.md)
- Generic DD2 task can-run ok, no game running; tasks 20261111-1000..1003 queued. (src: lab/2054970/APPROACHES.md)
- WINEMSYNC=1 moves the Wine event‑loop into the kernel, reducing thread‑switch overhead (src: lab/2054970/SWARM.md)
- WINEMSYNC=1 sweep 20261111-0629 showed no FPS gain: 22.9, 22.3 vs base 24.4 fps (src: lab/2054970/SWARM.md)
- Severe frame time spikes up to ~9025 ms were logged, indicating major stalls. (src: lab/2054970/SWARM.md)
- D3D12 texture creation warnings show invalid arguments and refused allocations. (src: lab/2054970/SWARM.md)
- Game launch fails with a System.TypeLoadException due to missing Windows.Foundation.UniversalApiContract v14.0.0.0. (src: lab/2054970/SWARM.md)
- Install the latest MetalSharp‑vkd3d‑proton build in ~/.local/share/fex/vkd3d/ if not present (src: lab/2054970/SWARM.md)
- VKD3D‑Proton translates DX12 → Vulkan → MoltenVK directly and reports the full DX12 1.1/1.2 feature set, including the atomic‑int‑on‑descriptor‑heap capability (src: lab/2054970/SWARM.md)
- D3DMetal’s older build fails to expose the atomic‑int‑on‑descriptor‑heap capability (src: lab/2054970/SWARM.md)
- Using a different backend isolates the problem from D3DMetal‑specific bugs (src: lab/2054970/SWARM.md)
- Launch with WINEDEBUG=+d3d12,+dxgi to debug DX12 calls WINEDEBUG=+d3d12,+dxgi`." (src: lab/2054970/SWARM.md)
- Verify that the CheckFeatureSupport call returns TRUE for the atomic‑int capability CheckFeatureSupport` call returns **TRUE** for the atomic‑int capability." (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
