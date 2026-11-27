---
type: tool
title: D3DMetal / GPTK
aliases: ["d3dmetal", "gptk", "game porting toolkit"]
tools: ["crossover", "dxmt", "kosmickrisp", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-26
sources: ["knowledge/apple-forum-d3dmetal-bugs-2026.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "knowledge/d3d12-caps-probe.md", "knowledge/d3dmetal-shader-cache.md", "knowledge/d3dmetal-crossover.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/d3dmetal-on-upstream-wine.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "cider-research-docs-sep2026.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "d3dmetal-cmdtab-repro-attempt-oct29.md", "d3dmetal-sync-overhead-apple-forum.md", "ds2-d3dmetal-feature-checks.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "frame-generation-mac.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "layer-bugs-oct2026e.md", "new-wrappers-oct31-2026.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-deadlock-crossprocess-iosurface.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "rdr2-mac-framegen.md", "rosetta-lane-cxcompatdb-gnutls.md", "scout-finds-nov03.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "steam-ui-prefix-winemac-oct29z.md", "uncork-cs2-mouse-pacing.md", "wine-mac.md", "winemac-input-steam-ipc-alloy.md", "witcher3-gggmac-metalfx.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "lab/1040200/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/RESEARCH.md", "lab/2054970/APPROACHES.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "lab/526870/APPROACHES.md", "lab/1771300/RESEARCH.md", "lab/1771300/SWARM.md", "silo-eval-nov11.md", "lab/2322010/APPROACHES.md", "lab/2322010/SWARM.md", "diablo4-nvapi-d3dx9-gather-nov15.md", "wineforge-usync-krun-nov15.md", "memory-fixes-sc-offline-carx-nov17.md", "macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md", "mach9-capture-triton-dxr-nov16.md", "gptk4-benchmarks-and-trackers-nov16.md", "INDEX.md", "enfusion-dxgi-fix-and-cx26-forum-nov17.md", "new-wrappers-and-m1max-baselines-nov17.md", "unity6000-d3d12-delayload-nov16.md", "nov17-discovery-round.md", "research-round-nov17-worker.md", "research-nov17-r3-codeweavers-forum-leads.md", "ferry-engine-selection-nov17d.md", "shadow-of-war-wows-nov17.md", "research-nov17-r7.md", "decanter-swingby-nov17.md", "swingby-patches-decanter-rules-nov17.md", "round-nov17-1300-saturation.md", "kosmickrisp-mach9-limits-nov17.md", "shader-cache-warmers.md", "jwe3-d3dmetal4-heap-nov17.md", "steam-wine11-dxvk-gk2-nov17.md", "starrupture-supermarket-mac-nov17.md", "mac-wine-discovery-nov17.md", "distiller-gamehub-recipes-nov17.md", "research-mac-repos-nov20.md", "gptk4-m1-no-gain-nov20.md", "mavrik-deadlock-mac-nov20.md", "wrapper-runtime-pins-nov20.md", "new-mac-wine-projects-nov20.md", "m1max-comparison-class-nov20.md", "kelter-layers-nov20.md", "gptk4-graft-and-winemac-mrs-nov21.md", "lightscale-elite-mac-nov21.md", "inbox/SWARM-SELF.md", "elite-lightscale-prep-nov24.md", "watch-recheck-nov24.md"]
---
# D3DMetal / GPTK

## Current
Subtopic pages (moved verbatim, sources unchanged):
### DD2 failure modes and levers (lab/2054970)
- Older current facts and extra sources moved to [[d3dmetal-archive]] (src: knowledge/wiki/d3dmetal-archive.md)
- swonyu/mac-gaming's switch-renderer.sh edits CX_GRAPHICS_BACKEND in cxbottle.conf to A/B test D3DMetal vs DXMT vs DXVK vs wined3d on the same bottle without rebuilding prefixes, cutting renderer-trials from hours to minutes (src: inbox/SPEEDUP-VERIFIED.md)
- swonyu/mac-gaming's launch-game.sh starts Steam in a CrossOver bottle via cxstart (optional -applaunch, timestamped logs, disowned background process) enabling headless game launches from system lanes in parallel Steam" bottle directly (no CrossOver UI), # optionally launching a game by Steam AppID." (src: inbox/SPEEDUP-VERIFIED.md)
- swonyu/mac-gaming's data/results.json stores per-AppID JSON with status, date, renderer, measured FPS/GPU-ms letting the local agent look up verified configs without web searches (src: inbox/SPEEDUP-VERIFIED.md)
- <KosmicKrisp (Mesa's conformant Vulkan 1.4 driver on Metal) enables modern DXVK 2.x/3.x features that MoltenVK cannot provide, fixing the D3D9/D3D10 performance blindspot in D3DMetal>  (src: https://github.com/frankea/Whisky/issues/264) (src: inbox/SWARM-SELF.md)
- <D3DMetal is incompatible with CrossOver's FEX (Apple Silicon) version; it requires the Rosetta version to function correctly>  (src: https://github.com/NotProtonNot/NotProton/issues/3) (src: inbox/SWARM-SELF.md)
- <DXMT 0.80 (2026-04-23) is the preferred D3D11 backend over D3DMetal for performance as it avoids D3D12 translation overhead>  (src: https://github.com/NixOS/nixpkgs/pull/519111) (src: inbox/SWARM-SELF.md)
- <D3DMetal.framework is restricted by GPTK license to non-commercial use and cannot be bundled or redistributed>  (src: https://developer.apple.com/forums/tags/graphics-and-games) (src: inbox/SWARM-SELF.md)
- <Highball-engine Wine 11 opt‑in patch 0032 for Age of Empires IV on M2 Max with D3DMetal increases FPS from 37.8 to 58.7, reducing worst frame time from 133.3 ms to 33.3 ms, and cutting Late Siege exception‑path frames ≥50 ms from 55 to 21 over 75 s> (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-7]] (src: knowledge/wiki/d3dmetal-archive-7.md)
- MoltenVK 1.4.2 with MVK_CONFIG_VK_SEMAPHORE_SUPPORT_STYLE=2 fixes DX12 freezes in Wine games by enabling proper cross-queue semaphore support (D2R-MacOS-Setup, 2026-11-25) (src: inbox/SPEEDUP-VERIFIED.md)
- Yxanu's black-flag-resynced-crossover launcher script configures CrossOver to use D3DMetal with Rosetta AVX, disabling MetalFX path, leveraging GPTK 4.0 beta 3 on M1 Max (2026-11-25) (src: inbox/SPEEDUP-VERIFIED.md)
- Coffee-paladin prevents thermal shutdowns by monitoring chip temperature and freezing heavy processes when limits are reached  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Thermalbar provides real-time monitoring of CPU/GPU temperature, power draw, and thermal throttling for Apple Silicon  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Neutron enables fast backend A/B testing by using APFS clones of Wine builds with overlaid DLLs for DXMT or D3DMetal  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- CrossMac26's D3DMetal 4.0 + DXMT + MSync + Rosetta 2 AVX2 runs Windows Steam and DirectX 12/11 games such as Age of Empires IV on Apple Silicon and fixes the macOS 27 Steam black screen (2026-11-25) (src: inbox/SPEEDUP-VERIFIED.md)
- Highball's pinned Wine 11 engine (CrossOver 26.3 tree, r18) with D3DMetal and Intel GPU spoofing (D3DM_VENDOR_ID=0x8086, D3DM_DEVICE_ID=0x56a1, D3DM_DEVICE_DESCRIPTION=) makes Forza Horizon 4/6 playable on macOS 27 via D3DMetal 4, working around AMD-only code paths "D3DM_VENDOR_ID=0x8086 D3DM_DEVICE_ID=0x56a1 D3DM_DEVICE_DESCRIPTION=Intel(R) Arc(TM) A750 Graphics" (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Superseded claims moved to [[d3dmetal-archive]] (src: knowledge/wiki/d3dmetal-archive.md)

## Sources
- knowledge/apple-forum-d3dmetal-bugs-2026.md
- knowledge/d3d12-proxy-over-d3dmetal.md
- knowledge/d3d12-caps-probe.md
- knowledge/d3dmetal-shader-cache.md
- knowledge/d3dmetal-crossover.md
- knowledge/d3dmetal-probes-oct29.md
- knowledge/metalsharp-wine-4-gptk4b3-oct2026.md
- knowledge/d3dmetal-on-upstream-wine.md
- knowledge/mullion-and-new-wrappers-oct2026d.md
- LOCAL-INDEX.md
- cider-research-docs-sep2026.md
- cx-launch-contract-decanter.md
- cx26-1-unity-mouse-and-wrappers.md
- d3dmetal-cmdtab-repro-attempt-oct29.md
- d3dmetal-sync-overhead-apple-forum.md
- ds2-d3dmetal-feature-checks.md
- dxmt-init-order-macos27-crash.md
- endfield-hadron-steamwine-oct29.md
- engine-coverage-oct2026.md
- frame-generation-mac.md
- game-compat-patterns.md
- gptk4-agentic-notes.md
- layer-bugs-oct2026e.md
- new-wrappers-oct31-2026.md
- nightforge-profiles.md
- oct29-late-dxmt-copysub-winemac-bugs.md
- oct29-late-repo-finds.md
- oct29-launcher-wave-cpuid-framegen.md
- oct30-deadlock-crossprocess-iosurface.md
- oct30-utm-d3dmetal-findings.md
- positron-bridgeplay-presets.md
- rdr2-mac-framegen.md
- rosetta-lane-cxcompatdb-gnutls.md
- scout-finds-nov03.md
- steam-cef-dx12-misdetect-cyder-glpresent.md
- steam-ui-prefix-winemac-oct29z.md
- uncork-cs2-mouse-pacing.md
- wine-mac.md
- winemac-input-steam-ipc-alloy.md
- witcher3-gggmac-metalfx.md
- wrapper-fixes-oct2026b.md
- lab/2054970/SWARM.md
- lab/1040200/APPROACHES.md
- lab/1086940/APPROACHES.md
- inbox/SPEEDUP-VERIFIED.md
- lab/2054970/RESEARCH.md
- lab/2054970/APPROACHES.md
- upscalers-on-mac.md
- lab/526870/SWARM.md
- lab/526870/APPROACHES.md
- lab/1771300/RESEARCH.md
- lab/1771300/SWARM.md
- silo-eval-nov11.md
- lab/2322010/APPROACHES.md
- lab/2322010/SWARM.md
- diablo4-nvapi-d3dx9-gather-nov15.md
- wineforge-usync-krun-nov15.md
- memory-fixes-sc-offline-carx-nov17.md
- macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md
- mach9-capture-triton-dxr-nov16.md
- gptk4-benchmarks-and-trackers-nov16.md
- INDEX.md
- enfusion-dxgi-fix-and-cx26-forum-nov17.md
- new-wrappers-and-m1max-baselines-nov17.md
- unity6000-d3d12-delayload-nov16.md
- nov17-discovery-round.md
- research-round-nov17-worker.md
See also: [[apple-gpu-tbdr-and-dxvk-hang-diagnosis]]
See also: [[god-of-war-ragnarok-no-launch-root-cause-steam-showeula]]
See also: [[kcd2-eula-key-and-guard-window-layer]]
See also: [[macos-26-27-prefix-init-hang-and-d3dmetal-occlusion-lab-stat]]
- research-nov17-r3-codeweavers-forum-leads.md
- ferry-engine-selection-nov17d.md
- shadow-of-war-wows-nov17.md
- research-nov17-r7.md
- decanter-swingby-nov17.md
- swingby-patches-decanter-rules-nov17.md
- round-nov17-1300-saturation.md
- kosmickrisp-mach9-limits-nov17.md
- shader-cache-warmers.md
- jwe3-d3dmetal4-heap-nov17.md
- steam-wine11-dxvk-gk2-nov17.md
- starrupture-supermarket-mac-nov17.md
- mac-wine-discovery-nov17.md
See also: [[distiller-gamehub-recipes-vs-our-list-0x3008-status]]
- distiller-gamehub-recipes-nov17.md
- research-mac-repos-nov20.md
- gptk4-m1-no-gain-nov20.md
- mavrik-deadlock-mac-nov20.md
- wrapper-runtime-pins-nov20.md
- new-mac-wine-projects-nov20.md
- m1max-comparison-class-nov20.md
- kelter-layers-nov20.md
- gptk4-graft-and-winemac-mrs-nov21.md
- lightscale-elite-mac-nov21.md
- inbox/SWARM-SELF.md
- elite-lightscale-prep-nov24.md
- watch-recheck-nov24.md
Related: [[crossover]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[notproton]] [[rosetta]]
