---
type: tool
title: "Archive 1 of dxmt (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt-part", "dxmt", "moltenvk", "mullion", "rosetta"]
games: []
status: partial
updated: 2026-11-19
sources: ["knowledge/dxmt-cx-probes-pr221.md", "knowledge/dxmt-shader-ir-memory-ow2-fork.md", "knowledge/dxmt-runeon-backports-resizetarget.md", "knowledge/jdrly-dxmt-gw2-perf-fork.md", "knowledge/dxmt-probe-tests.md", "knowledge/crime-scene-cleaner-1040200.md", "knowledge/dxmt-forks-d3d12.md", "knowledge/game-lab-preflight.md", "knowledge/dxmt.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "car-mechanic-sim-2021-runs10-16.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "compat-sources.md", "cs2-repro.md", "d3dmetal-sync-overhead-apple-forum.md", "dxmt-d3d9-omnitroid.md", "dxmt-gs-vertex-crash-vmpal106.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "hadron-findings.md", "highball-db-reports-oct29.md", "highball-maintainer-findings-oct29.md", "ios-wine-port.md", "madeira-ios-dxmt-fixes.md", "measured-results-pipelines.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "scout-finds-nov03.md", "software-tso-cost-titanfall2-mac.md", "uncork-cs2-mouse-pacing.md", "underlords-1046930.md", "wine-mac.md", "winemac-bugzilla-oct2026.md", "wrapper-fixes-oct2026b.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dxmt-pr255-merged-nov10.md", "watch-recheck-nov10.md", "lab/526870/SWARM.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/APPROACHES.md", "silo-eval-nov11.md", "lab/2322010/SWARM.md", "lab/2322010/APPROACHES.md", "archive/lab-junk/--help-20261115/SWARM.md", "keyless-search-probe-nov16.md", "INDEX.md", "nx-compat-large-address-aware-nov17.md", "mach9-capture-triton-dxr-nov16.md", "new-finds-nov16-night.md", "gptk4-benchmarks-and-trackers-nov16.md", "fex-smc-battlenet-hadron-nov17b.md", "mac-wine-discovery-nov17.md", "research-nov17-r3-codeweavers-forum-leads.md", "crossover26-baseline.md", "satisfactory-moltenvk-porting-kit-nov17.md", "https://github.com/athei/mach9/issues/148", "https://github.com/utmapp/mesa/pull/7"]
---
# "Archive 1 of dxmt (superseded and overflow)"

## Current
- Windrose and Tokyo Xtreme Racer achieve 5/5 ratings with DXMT + msync on macOS 27; WWE 2K25 shows pink‑dot artifacts on CrossOver 26.3.  (src: mach9-capture-triton-dxr-nov16.md) (src: mach9-capture-triton-dxr-nov16.md)
- Bourbon (imichaelnorris) PR #1 provides prebuilt wrapper with Wine 10.14 + DXMT 0.70; DX11/Vulkan work, DX12 unconfirmed.  (src: https://github.com/imichaelnorris/Bourbon/pull/1) (src: new-finds-nov16-night.md)
- GTA IV (app 12210) on M5 with DXMT mode, DLL override  and `vcrun2022`: locked 60 fps, rare black squares. "GTA IV (12210), M5, mode dxmt, DLL override dinput8=n,b, vcrun2022: locked 60 fps, rare black squares." (src: https://github.com/gauthierpiarrette/highball-db/issues/1285) (src: new-finds-nov16-night.md)
- D3DMetal uses Metal 4 backend by default on macOS 27, D3DM_MTL4=0 selects Metal 3 (src: gptk4-benchmarks-and-trackers-nov16.md)
- ARM64 Wine/FEX/DXMT external-runtime pattern (no runtime bundled) (src: gptk4-benchmarks-and-trackers-nov16.md)
- Shadow of War (Steam 356190) on M1 base with CrossOver 26.3 engine and DXMT runs at 63 fps auto config with minor texture flicker; D3DMetal black-screens, DXMT required; Wine 11 fixed DualSense support.  (src: https://github.com/gauthierpiarrette/highball-db/issues/1287) (src: fex-smc-battlenet-hadron-nov17b.md)
- DXMT supports D3D12 feature level 12_2, shader model 6.6, and resource binding tier 3. (src: inbox/SPEEDUP-VERIFIED.md)
- Metal lacks geometry shaders and transform feedback. (src: mac-wine-discovery-nov17.md)
- [[dxmt-part]] - Part
- [[dxmt-part-2]] - Part (2)
- [[dxmt-part-3]] - Part (3)
- [[dxmt-part-4]] - Part (4)
- [[dxmt-part-5]] - Part (5)
- CrossOver 26 (released 2026-02) bundles Wine 11, D3DMetal 3.0 and DXMT v0.72 for D3D10/11/12; the Diablo IV / Epic / GOG Galaxy fixes came in 26.3. (src: research-nov17-r3-codeweavers-forum-leads.md) (src: crossover26-baseline.md)
- DXMT probe suite shows OverPass fails, Mullion works, Fiber probe passes, and no FPS decay reproduced. (src: LOCAL-INDEX.md)
- Reentrant ResizeTarget hang in DXMT D3D11 resolved by loading fresh DLLs. (src: LOCAL-INDEX.md)
- macOS 27 crash caused by uninitialized device_ in ClearUAV fixed by updating DXMT. (src: LOCAL-INDEX.md)
- DXMT v2.2+ is the recommended runtime version for stable DX12 translation on Apple Silicon. (src: lab/2322010/SWARM.md)
- DXMT is currently blocked for Satisfactory by issue #230 query bug, making MoltenVK the alternative route. (src: satisfactory-moltenvk-porting-kit-nov17.md)
- DXMT forks (McKack, willfaust, elseform) add D3D12 tiled‑resource support and fix a critical MetalFX DLSS write‑fence bug. (src: LOCAL-INDEX.md)
- OmniTroid/dxmt provides native D3D9 on DXMT, exposing Metal API specifics and Wine conformance failures; testing currently blocked. (src: LOCAL-INDEX.md)
- D3DMetal 4.0b4 adds the  residency‑set capability, fixing the “Unsupported graphics card” check in DD2. "The current 4.0b3 build lacks the  / residency‑set capability that DD2 queries. Newer builds add the missing toggle, allowing the capability check to succeed." (src: lab/2054970/SWARM.md)
- DXMT pull request #251 introduces a new head (commit 8c928226) for DX11 support, but remains open and unmerged. (src: watch-recheck-nov10.md)
- DXMT faults include A9/A10 fixes, A4/B1 issues, and a Wine DLL loading GOTCHA (src: LOCAL-INDEX.md)
- DXMT geometry‑shader vertex crash (vmpal106) fixed by correcting miscompile where the geometry shader incorrectly reads vertex‑shader data (src: LOCAL-INDEX.md)
- DXMT fork for GW2 improves performance by fixing timestamp queries and Map/Unmap overhead in D3D11 (src: LOCAL-INDEX.md)
- Madeira adds DXMT, ARM64EC, and xinput fixes, boosting stability and performance for iPhone and macOS games (src: LOCAL-INDEX.md)
- DXMT playable on M4, 53 min play, rated 5/5 (src: lab/526870/SWARM.md)
- Soju's Steam integration uses a custom Wine 11.0 runtime with DXMT for D3D translation. (src: soju-eval-nov11.md)
- Continued in [[dxmt-part-8]].
- Black Desert on DXMT has a launcher config fix and fps cap quirk (2026-11-17) (src: INDEX.md)
- Unity 6000.3 d3d12 delay-load crash (0xc06d007e) is caused by disabled d3d12 override, not FlsGetValue2 (2026-11-16) (src: INDEX.md)
- DXMT issue #161 (Tahoe): Wine forces EXEC on all memory of a 32-bit process when any loaded module lacks PE NX_COMPAT; Metal on Tahoe stalls on executable CPU-placed buffers (~1.2 s every 6-7 frames; Metal HUD shows 55-76 fps but Present() ~5/s). Maintainer: proper fix = make DXMT placed buffers non-executable on the unix side; NX_COMPAT flag is a hack. Also hits DXVK 32-bit. (src: nx-compat-large-address-aware-nov17.md)
- Measured on Wing Commander III GOG (M3 Pro, 26.6.2): Present avg 170 ms -> 0.07 ms after setting NX_COMPAT on WC3W.EXE/XANLIB.DLL (1 byte each). (src: nx-compat-large-address-aware-nov17.md)
- Env knob  exists only in athei/wine-build patched ntdll; a Gcenx Wine 11.x build once had it as WINE_NX_COMPAT and was removed. "Env knob  exists only in athei/wine-build patched ntdll (cross-ref knowledge/ffxi-32bit-rosetta-x87-notes.md). A Gcenx Wine 11.x build once had it as WINE_NX_COMPAT and was removed (oscarbg comment on dxmt#161)." (src: nx-compat-large-address-aware-nov17.md)
- Rule: do not patch game EXE bytes (fix-the-layer); use the env var in the runner. (src: nx-compat-large-address-aware-nov17.md)
- mach9 capture keys vulkan_capture=true and metal_capture=true have been added to DXMT forks, awaiting game test.  (src: https://github.com/athei/mach9/issues/148) (src: mach9-capture-triton-dxr-nov16.md)
- Metal gputrace can profile per‑pass GPU time, useful for fixing Enshrouded’s ~60 ms/frame cost.  (src: mach9-capture-triton-dxr-nov16.md) (src: mach9-capture-triton-dxr-nov16.md)
- D3DMetal (used by DXMT) forwards DXR to the host, requiring a committed DEFAULT buffer in RAYTRACING_ACCELERATION_STRUCTURE state; DXR is functional on the host side.  (src: https://github.com/utmapp/mesa/pull/7) (src: mach9-capture-triton-dxr-nov16.md)

## Superseded
- DXMT fork releases shader IR, cutting memory use from 13 GB to 4 GB and removing stutter on 16 GB Macs. (src: LOCAL-INDEX.md) - superseded 2026-11-12 by lab/2322010/SWARM.md
- DXMT translates D3D10/11/12 to Metal; UE5 D3D11 timestamp assert bug requires a specific code fix. (src: LOCAL-INDEX.md) - superseded 2026-11-12 by lab/2322010/SWARM.md
- DXMT translates D3D10/11/12 to Metal; UE5 D3D11 timestamp assert bug requires a specific code fix. MetalFX upscaling is ignored on ARM64 Wine, dropping Direct3D-to-Metal translation and causing hangs or very low performance. (src: lab/2322010/SWARM.md) - superseded 2026-11-13 by lab/2322010/SWARM.md
- DXMT translates D3D10/11/12 to Metal; MetalFX upscaling is explicitly ignored on ARM64 Wine, removing a potential performance/quality feature. (src: lab/2322010/SWARM.md) ignored on arm64 Wine: D3DM_ENABLE_METALFX`" (src: lab/2322010/SWARM.md) - superseded 2026-11-17 by mac-wine-discovery-nov17.md
- superseded 2026-11-17 by research-nov17-r3-codeweavers-forum-leads.md: CrossOver 26 supports D3D10/11/12 via DXMT and D3DMetal, fixing Diablo IV and Epic/GOG Galaxy issues. (src: LOCAL-INDEX.md)
- DXMT only supports D3D10/11, not D3D12; Metal lacks geometry shaders and transform feedback. (src: mac-wine-discovery-nov17.md) - superseded 2026-11-17 by satisfactory-moltenvk-porting-kit-nov17.md

## Sources
Related: [[crossover]] [[d3dmetal]] [[dxmt-part]] [[dxmt]] [[moltenvk]] [[mullion]] [[rosetta]]
