---
type: tool
title: "Archive 1 of d3dmetal (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal-part", "d3dmetal", "dxmt", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-20
sources: ["knowledge/apple-forum-d3dmetal-bugs-2026.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "knowledge/d3d12-caps-probe.md", "knowledge/d3dmetal-shader-cache.md", "knowledge/d3dmetal-crossover.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/d3dmetal-on-upstream-wine.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "cider-research-docs-sep2026.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "d3dmetal-cmdtab-repro-attempt-oct29.md", "d3dmetal-sync-overhead-apple-forum.md", "ds2-d3dmetal-feature-checks.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "frame-generation-mac.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "layer-bugs-oct2026e.md", "new-wrappers-oct31-2026.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-deadlock-crossprocess-iosurface.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "rdr2-mac-framegen.md", "rosetta-lane-cxcompatdb-gnutls.md", "scout-finds-nov03.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "steam-ui-prefix-winemac-oct29z.md", "uncork-cs2-mouse-pacing.md", "wine-mac.md", "winemac-input-steam-ipc-alloy.md", "witcher3-gggmac-metalfx.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "lab/1040200/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/RESEARCH.md", "lab/2054970/APPROACHES.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "lab/526870/APPROACHES.md", "lab/1771300/RESEARCH.md", "lab/1771300/SWARM.md", "silo-eval-nov11.md", "lab/2322010/APPROACHES.md", "lab/2322010/SWARM.md", "diablo4-nvapi-d3dx9-gather-nov15.md", "wineforge-usync-krun-nov15.md", "memory-fixes-sc-offline-carx-nov17.md", "macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md", "mach9-capture-triton-dxr-nov16.md", "gptk4-benchmarks-and-trackers-nov16.md", "INDEX.md", "enfusion-dxgi-fix-and-cx26-forum-nov17.md", "new-wrappers-and-m1max-baselines-nov17.md", "unity6000-d3d12-delayload-nov16.md", "nov17-discovery-round.md", "research-round-nov17-worker.md", "https://github.com/MythicApp/Engine", "wrapper-runtime-pins-nov20.md", "https://github.com/MythicApp/wine", "https://github.com/Alien4042x/WineForge"]
---
# "Archive 1 of d3dmetal (superseded and overflow)"

## Current
- Prefix init (wineboot) hangs on macOS 26 under both FEX and Rosetta; the MacBottle PR #198 workaround is to disable winemac.drv via WINEDLLOVERRIDES winemac.drv=d until the prefix creates a .update‑timestamp file. (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- <fact>  (src: https://github.com/athei/mach9/issues/148) (src: mach9-capture-triton-dxr-nov16.md)
- Wine bug 59595 (UNCONFIRMED) documents wineboot --init hang on macOS 26, Wine 11.5 aarch64 caused by rundll32 WS_VISIBLE window + clipboard timer keeping message pump in CreateWindowW; macdrv_ProcessEvents every 2 s. (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- D3DM_MTL4=0 (Metal 3 backend) does NOT fix the D3DMetal 4.0b2/b3 occlusion hang on macOS 27.0.1. (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- D3DM_NO_WINDOW=1 is undocumented in D3DMetal 4.0b3 Read Me. (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- D3DMetal occlusion hang (Apple thread 852816) NOT tested in lab as of 2026-11-16; lab/PAUSE on, user active, no 'Lab Screen' (can-run fails), test needs D3DMetal game plus Mission Control. (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- danielboston38/wine-macos PR#1 builds self-contained x86_64 Wine.app from upstream tag on macOS 27; notes  doesn't propagate to configure children on macOS 27 -> pass --build/--host. "danielboston38/wine-macos PR#1: build self-contained x86_64 Wine.app from upstream tag on macOS 27; note  doesn't propagate to configure children on macOS 27 -> pass --build/--host." (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- GPTK 4 beta improves GTA V 2K medium‑high performance on a Mac M4 Pro 24 GB, raising fps from 106 to 176 (2026‑11‑16). (src: gptk4-benchmarks-and-trackers-nov16.md)
- GPTK 4 beta improves RDR2 performance on the same hardware, raising fps from 60 to 75 (2026‑11‑16). (src: gptk4-benchmarks-and-trackers-nov16.md)
- D3DMetal uses Metal 4 backend by default on macOS 27; setting D3DM_MTL4=0 selects the Metal 3 backend (2026‑11‑16). (src: gptk4-benchmarks-and-trackers-nov16.md)
- Back 4 Blood fails to launch on d3dmetal on M1/macOS 27.2 due to anti‑cheat; offline single‑player may still work (2026‑11‑16). (src: gptk4-benchmarks-and-trackers-nov16.md)
- HoYoProtect blocks ZZZ, preventing it from running via D3DMetal on M1 (2026‑11‑16). (src: gptk4-benchmarks-and-trackers-nov16.md)
- GPTK4 benchmarks and trackers documented as of 2026-11-16 (src: INDEX.md)
- Silo/Kelter wrappers and M1 Max baselines documented as of 2026-11-17 (src: INDEX.md)
- Mullion NaN fix #255, Wukong artifacts, Bridgeplay Game Mode clone, mach9 KK bench documented as of 2026-11-17 (src: INDEX.md)
- mtld3d fullscreen support documented as of 2026-11-17 (src: INDEX.md)
- Game Mode hard-link cause, FEX QPC=0, Mullion DXR/DLSS documented as of 2026-11-17 (src: INDEX.md)
- CX26 forum regressions and M1 Max vs 3060 baseline documented as of 2026-11-17 (src: INDEX.md)
- vec715/enfusion-dxgi-fix (pushed 2025-12-11) provides a DXGI proxy DLL for Enfusion engine (Arma Reforger); D3DMetal returns no display modes for DXGI format 11, causing adapter/mode enumeration to fail. Proxy supplies fake modes. Works only atop D3DMetal. Unverified here. (src: enfusion-dxgi-fix-and-cx26-forum-nov17.md)
- CodeWeavers forum reports Monster Hunter Wilds title-screen crash on CrossOver 26.1. (src: enfusion-dxgi-fix-and-cx26-forum-nov17.md)
- Wrapper wave (all pushed 2026-11-13..16, mostly 0-10 stars): Silo (49 stars), mac-game-porter, Kelter x2, winplay, decanter, queens-domain-mac. All wrap Wine 11 + GPTK4/D3DMetal + DXMT; none add new Wine‑layer fixes.  (src: new-wrappers-and-m1max-baselines-nov17.md) (src: new-wrappers-and-m1max-baselines-nov17.md)
- Unity 6000.3 titles (e.g., UNBEATABLE) delay‑load d3d12.dll; disabling d3d12 in DXMT/DXVK causes a 0xc06d007e  crash. "Real cause: Unity 6000.3 delay-loads d3d12.dll at startup; Whisky 3.7.0 set d3d12=disabled under DXVK/DXMT, load fails c0000135, exception follows." (src: unity6000-d3d12-delayload-nov16.md)
- Whisky 3.8.0 (issue #285) updates per‑game overrides to keep the built‑in d3d12 unless the GPTK payload is present, fixing the Unity 6000.3 crash. (src: unity6000-d3d12-delayload-nov16.md)
- Wine 11.19 (bundled in Whisky 3.10.0) now exports FlsGetValue2, eliminating the previous harmless UCRT probe warning. (src: unity6000-d3d12-delayload-nov16.md)
- CS2 runs on D3DMetal 4 with default 7.0 fps and recommended 29.4 fps, using DXMT 23.0 fps and a d3d11.dll shim. (src: nov17-discovery-round.md)
- RE2 Remake DX12 ray‑tracing crash under D3DMetal is resolved by applying Template‑1.0.8 from Gcenx. (src: nov17-discovery-round.md)
- <d3dmetal-part-9>  (src: https://github.com/BlenderRUS/enfusion-d3dmetal-fix) (src: research-round-nov17-worker.md)
- <d3dmetal-part-10>  (src: https://www.codeweavers.com/compatibility/crossover/forum/arma-reforger?msg=341265) (src: research-round-nov17-worker.md)
- <d3dmetal-part-11>  (src: apple-forum-d3dmetal-bugs-2026.md) (src: research-round-nov17-worker.md)
- <d3dmetal-part-12>  (src: https://www.applegamingwiki.com/wiki/Trails_in_the_Sky_1st_Chapter) (src: research-round-nov17-worker.md)
- Mythic Engine (GPTK/D3DMetal Wine backend) was archived 25 Dec 2025; work moved to MythicApp/wine based on CrossOver 24 (branch mythic-crossover-24.0.7-stable); GPTKv2 still labelled beta.  (src: https://github.com/MythicApp/Engine) (src: wrapper-runtime-pins-nov20.md)
- MythicApp/wine base (CrossOver 24) is older than the lab's CX 26.3/27 runtime, so it cannot be a fix source for x87, NX_COMPAT, or delay-load issues.  (src: https://github.com/MythicApp/wine) (src: wrapper-runtime-pins-nov20.md)
- WineForge (Alien4042x/WineForge) mentions 32-bit WoW64 with Wine 11.20 but no x87, NX_COMPAT, WINE_DISABLE_NX_COMPAT, Unity or d3d12 delay-load fixes; no release tag or date.  (src: https://github.com/Alien4042x/WineForge) (src: wrapper-runtime-pins-nov20.md)
- NotProton/CrossOver NX_COMPAT state on runners has not been re-measured; free-model notes proposed Scotch issue numbers (#123, #145) for these fixes but they were not fetched and are not confirmed.  (src: wrapper-runtime-pins-nov20.md) (src: wrapper-runtime-pins-nov20.md)

## Superseded
- The ntdll patch tools do not work with any build except Highball CrossOver 26.3 r28. (src: knowledge/d3d12-proxy-over-d3dmetal.md) - superseded 2026-11-08 by lab/2054970/SWARM.md
- GPU identity spoofing does not work through the proxy and relies entirely on launch environment variables. (src: knowledge/d3d12-proxy-over-d3dmetal.md) - superseded 2026-11-09 by lab/2054970/SWARM.md
- 64-bit atomic operations do not work on Apple7 (M1) Metal, meaning hardware spoofing risks shader crashes. (src: knowledge/d3d12-proxy-over-d3dmetal.md) - superseded 2026-11-09 by lab/2054970/SWARM.md
- Dragon's Dogma 2 GPU hangs are fixed by keeping pixel shaders on the SPIR-V path to avoid WaveReadLaneFirst waterfall hangs. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md) - superseded 2026-11-10 by lab/2054970/SWARM.md
- ntdll.dll prefix patch can resolve SwitchToFiber/ConvertThreadToFiber crashes on Rosetta SwitchToFiber`/`ConvertThreadToFiber` issues on Rosetta, this patch resolves the TSD mismatch." (src: lab/2054970/SWARM.md) - superseded 2026-11-10 by lab/2054970/SWARM.md
- — D3DMetal rejects 3D textures of DXGI format 98, causing allocation failures. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md) - superseded 2026-11-10 by lab/2054970/SWARM.md
- new-wrappers-oct31-2026 adds GPTK wrapper fixing UE5 crashes, enabling Game Mode, improving performance. (src: LOCAL-INDEX.md) - superseded 2026-11-17 by new-wrappers-and-m1max-baselines-nov17.md

## Sources
Related: [[crossover]] [[d3dmetal-part]] [[d3dmetal]] [[dxmt]] [[mullion]] [[notproton]] [[rosetta]]
