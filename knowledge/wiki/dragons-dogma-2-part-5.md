---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (5)
aliases: ["dragons-dogma-2-part-5"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "https://wiki.winehq.org/Wine_User%27s_Guide#DLL_Overrides"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (5)

## Current
- FEX_X87REDUCEDPRECISION and FEX_TSOENABLED apply only to the arm64 FEX build, which is not used in our Rosetta path. (src: lab/2054970/APPROACHES.md)
- MetalSharp’s x86_64 build runs Wine 11.17 under Rosetta, matching our CrossOver‑27 runner; the arm64 FEX build requires macOS 26.4+, and we are on 27.2. (src: lab/2054970/APPROACHES.md)
- MetalSharp v6.0 arm64 tarball has been downloaded to /tmp/ms-dl and SHA256 verified OK, but not yet installed. (src: lab/2054970/APPROACHES.md)
- MetalSharp’s DD2 rule uses pipeline=dxmt on Mullion, identical to our current routing, so no performance gain is expected from routing alone. (src: lab/2054970/APPROACHES.md)
- D3D12 texture creation fails with E_INVALIDARG for 3D textures (dimension 3) across multiple DXGI formats:  — the translation layer (DXMT/D3DMetal) rejects volume texture allocation. (src: lab/2054970/SWARM.md)
- Resource allocation refused for 3D textures (dimension 3) for formats 71, 72, 80, 98, 99 at various sizes (e.g., 512×512×1, 1024×1024×1) with multiple mip levels: (src: lab/2054970/SWARM.md)
- Compute pipelines split into partial dispatches, indicating potential serialization / performance loss: (src: lab/2054970/SWARM.md)
- Installer fails with System.TypeLoadException missing Windows.Foundation.UniversalApiContract Version=14.0.0.0: (src: lab/2054970/SWARM.md)
- winebth driver fails to start: \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/2054970/SWARM.md)
- Ranked experiment 2 — Upgrade D3DMetal to build with residency-set support (>=4.0b4 or main-branch) and export ; newer builds added the missing toggle so the capability check can succeed. "Newer builds added the missing toggle, so the capability check can succeed." (src: lab/2054970/SWARM.md)
- Set CX_GRAPHICS_BACKEND to vkd3d to use VKD3D‑Proton instead of D3DMetal. "" (src: lab/2054970/SWARM.md)
- Optionally install the latest MetalSharp‑VKD3D build and point the runner to it. "" (src: lab/2054970/SWARM.md)
- Override native d3d12, d3d12core, and dxgi with Wine DLL overrides when using VKD3D‑Proton. "d3d12=n,b;d3d12core=n,b;dxgi=n,b\"`" (src: lab/2054970/SWARM.md)
- Use a clean Wine prefix when launching DD2 with VKD3D‑Proton. "" (src: lab/2054970/SWARM.md)
- Successful launch shows no  dialog and reaches the title screen. "`No  dialog and the game reaches the title screen → success.`" (src: lab/2054970/SWARM.md)
- Enable WINEDEBUG for d3d12 and dxgi to verify VKD3D loads and reports the AtomicInt64 flag as true. "" (src: lab/2054970/SWARM.md)
- Resource allocation refused for volume texture format 98 at 512x512x1 with 7 mip levels (and similar for formats 71,72,80,99 at various sizes). (src: lab/2054970/SWARM.md)
- Apply a patch to ntdll to resolve the Fiber‑TSD clash in Dragon's Dogma 2. (src: lab/2054970/SWARM.md)
- D3D12 texture creation fails repeatedly with E_INVALIDARG for 3D textures across multiple DXGI formats, preventing volume texture allocation.  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Resource allocation is refused for several texture formats (98,71,72,80,99) at various dimensions and mip levels, causing texture creation failures.  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Compute pipelines are split into partial dispatches, indicating possible serialization and performance loss.  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- WINEMSYNC=1 and D3DM_SUPPORT_DXR=1 provide no measurable FPS improvement for DD2; base 20.1 fps avg vs 19.6/18.6/19.6 with env vars. (src: lab/2054970/APPROACHES.md)
- D3DM_SUPPORT_DXR=1 does not improve fps and is rejected for the benchmark end‑scene (src: lab/2054970/APPROACHES.md)
- 2026-11-09 17:38 run 300s: backend d3dmetal, tool notproton-fex-rosetta-41073 (compat-db dx12-rosetta), menu only: fps_avg 71.1, fps_min 0.4, verdict ok. (src: lab/2054970/APPROACHES.md)
- Mullion/dxmt digest number (25.7) is a different backend. (src: lab/2054970/APPROACHES.md)
- 2026-11-09 run 20261109-174549 (MULLION_D3D12_METAL4=0 MULLION_PIPELINE_ARCHIVE=0, 300 s, main menu): fps_avg 33.5, fps_min 0.4, p99 66.8 ms; prior run 20261109-173229 (same menu) fps_avg 71.1; Metal4-off looks worse on menu, to be confirmed by repeat. (src: lab/2054970/APPROACHES.md)
- CodeWeavers' D3DMetal 2.0 blog post (2024-09-25) lists Dragon's Dogma 2 as compatible on Apple silicon, with no fps numbers. (src: lab/2054970/APPROACHES.md)
- Runner notes 57-71 fps menu runs unexplained (base 24 vs 20.8 unexplained); DXMT not yet a full-stack gameplay measurement; no benchmark comparison yet. (src: lab/2054970/APPROACHES.md)
- Use Wine DLL overrides  in launch options to prevent the game's Agility SDK DLLs from bypassing Wine's translation layer and capability patches. ",b;d3d12core=n,b;dxgi=n,b"` (src: https://wiki.winehq.org/Wine_User%27s_Guide#DLL_Overrides) (src: lab/2054970/SWARM.md)
- 2026-11-09 18:06 menu‑only run averaged 51.7 fps (min 0.4, p99 66.7 ms) with 6 deferred in‑game clicks; pinned tool waited on env stacks. (src: lab/2054970/APPROACHES.md)
- D3D12 3D texture allocation refused for multiple formats (98, 71, 80, 72, 99) with (src: lab/2054970/SWARM.md)
- winebth (Bluetooth) driver fails to load in Wine prefix: \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/2054970/SWARM.md)
- Metal HUD reports severe frame-time spike to 138.76 ms indicating stutter: 2026-11-09 19:02:03.869 DD2.exe[64416:14940922] metal-HUD: 19928,6254.22,9838.90,51.91,29.79,59.38,34.25,48.63,29.65,50.27,29.22,56.39,33.69,51.09,28.61,51.04,31.99,138.76,39.02,62.75,29.54,49.25,33.73,50.24,30.90,51.54,30.15,65.00,33.21,52.20,30.91,53.65,30.67,51.66,34.26,53.35,31.69,50.69,30.10")" 2026-11-09 19:02:03.869 DD2.exe[64416:14940922] metal-HUD: 19928,6254.22,9838.90,51.91,29.79,59.38,34.25,48.63,29.65,50.27,29.22,56.39,33.69,51.09,28.61,51.04,31.99,138.76,39.02,62.75,29.54,49.25,33.73,50.24,30.90,51.54,30.15,65.00,33.21,52.20,30.91,53.65,30.67,51.66,34.26,53.35,31.69,50.69,30.10")" (src: lab/2054970/SWARM.md)
- D3D12 3D texture allocation is refused by the Metal backend, causing missing assets and rendering breakdowns. (src: lab/2054970/SWARM.md)
- D3D12-to-Metal translation layer receives invalid arguments during texture setup, triggering allocation refusals. (src: lab/2054970/SWARM.md)
- Unhandled System.TypeLoadException for 'Windows.Foundation.UniversalApiContract' assembly blocks launch. (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[mullion]] [[notproton]] [[rosetta]]
