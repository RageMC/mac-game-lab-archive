---
type: tool
title: DXMT (D3D10/11 -> Metal): Part (3)
aliases: ["dxmt-part-3"]
tools: ["crossover", "d3dmetal", "dxmt", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "hadron-findings.md", "highball-db-reports-oct29.md", "highball-maintainer-findings-oct29.md", "ios-wine-port.md", "madeira-ios-dxmt-fixes.md", "measured-results-pipelines.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md"]
---
# DXMT (D3D10/11 -> Metal): Part (3)

## Current
- Cause: ClearUAV ctor calls ArgumentEncodingContext::getComputePipeline() which reads ctx.device_, declared after clear_uav_cmd -> uninitialized. Heap-content dependent, so appears on new macOS. (src: dxmt-init-order-macos27-crash.md)
- Any wrapper bundling old DXMT on macOS 27 may show this; fix = update DXMT. (src: dxmt-init-order-macos27-crash.md)
- Related VMPal #106 crash in convert_dxbc_vertex_for_geometry_shader (GS pipeline vertex variant, Revit DX11); DXMT main 10-27 added D3D12 tessellation, GS pointlist fix, double-free fix of sm50_err. (src: dxmt-init-order-macos27-crash.md)
- GPTK4/CX27 context: CX27 Apple-Silicon-only, no 32-bit bottles; D3DMetal 4 targets Metal 4; no public Wine bump list found. (src: dxmt-init-order-macos27-crash.md)
- DXMT issue #141: Steam black window caused by cross-process surface; workaround is webhelper --in-process-gpu + -noverifyfiles (src: endfield-hadron-steamwine-oct29.md)
- GTA V Enhanced via Rockstar launcher reports  on DXMT, likely a D3D12 feature-level/caps check "highball#540: GTA V Enhanced via Rockstar launcher says  on DXMT & D3DMetal -> likely D3D12 feature-level/caps check; compare d3d12-caps-probe." (src: endfield-hadron-steamwine-oct29.md)
- CrossOver 26.3 exports macdrv functions required by DXMT; plain Wine requires -fvisibility=default and DXMT patches to provide them (src: endfield-hadron-steamwine-oct29.md)
- DXMT D3D11 query order issues include PR#251 and issues #246, #228, #229, #141 alongside #230 (src: engine-coverage-oct2026.md)
- A validation task for DXMT UE DX11 with a real game is queued as 20261029-1310-dxmt-ue-dx11-realgame-validate (src: engine-coverage-oct2026.md)
- Unity 6 ID3D11Fence requirement is reported only in a single itch.io post (src: engine-coverage-oct2026.md)
- DXMT 0.80 crashes in Halo MCC Reach campaign (Nightport matrix), making it a repro candidate for a DXMT issue. (src: game-compat-patterns.md)
- Lumines Remastered runs on DXMT 0.80 but fails to launch on D3DMetal (CodeWeavers review snippet). (src: game-compat-patterns.md)
- Halo MCC Reach DXMT crash has no upstream issue filed as of 2026-10-28. (src: game-compat-patterns.md)
- Open DXMT engine bugs affecting D3D11 titles include issues #246, #244, #228, #229, #141 (per dxmt.md). (src: game-compat-patterns.md)
- MetalFX jitter must be applied in pixel space for DXMT; using normalized jitter disables temporal accumulation. (src: gptk4-agentic-notes.md)
- DXMT frame interpolation requires a dedicated present thread to maintain even pacing. (src: gptk4-agentic-notes.md)
- CDPR found that live shader translation in DXMT causes frame‑time oscillation and stutter, which disappears in native builds; a shader cache mitigates this. (src: gptk4-agentic-notes.md)
- Heroic's Wine‑Staging + DXMT Steam installation has been broken since 2026‑04‑19 due to Steam updates; using CX/Sikarugir is the recommended workaround. (src: gptk4-agentic-notes.md)
- Hadron’s arm64‑only stack uses DXMT for D3D11, enabling native Wine without Rosetta on macOS 27 (src: hadron-findings.md)
- Honkai: Star Rail experiences a windowed black screen on M1 when using DXMT. (src: highball-db-reports-oct29.md)
- Hellblade Senua's Sacrifice runs correctly on DXMT after adding the Steam launch option -dx11, matching the UE4 -dx11 fix pattern. (src: highball-db-reports-oct29.md)
- Skyrim Special Edition’s resolution does not fit the screen when run with DXMT on an M4 Mac. (src: highball-db-reports-oct29.md)
- Botany Manor starts at 1024×768 with DXMT (better than the 960×1080 squished window with d3dmetal), indicating per‑game renderer choice can improve default resolution. (src: highball-db-reports-oct29.md)
- DXMT shows flickering in Resident Evil 2 Remake on RPD station (M3 Pro, 4/5) while Master Duel runs perfectly on M5.  (src: highball-maintainer-findings-oct29.md)
- DXMT iOS fork targets iOS 18 (src: ios-wine-port.md)
- D3DMetal is unavailable on iOS, macOS‑only (src: ios-wine-port.md)
- DXMT SRV GetDesc must return resolved MipLevels when created with -1 to fix DS3 crash c0000005 at alloc NULL; upstream 3Shain main lacks this fix as of 2026-10-30 (src: madeira-ios-dxmt-fixes.md)
- DXMT opt-in performance flags DXMT_CMDLIST_KEEP_BLOCK and DXMT_DYN_KEEP exist (willfaust/dxmt #42/#43) but are untested ideas (src: madeira-ios-dxmt-fixes.md)
- Measured DXMT performance: Megabonk (CX Preview DXMT) menu/prewarm ~27 s, 2646 frames: present interval 8.35 ms (120 Hz vsync-bound), GPU 5.15 ms/frame. (src: measured-results-pipelines.md)
- Nightforge launcher stack uses DXMT 0.80 for DX10/11 alongside winecx 4.7.3 and D3DMetal 4.0b3 for DX12. (src: nightforge-profiles.md)
- Measured on M5: Palworld DXMT -dx11 60fps (DXVK = black world); 7 Days to Die DXMT 63fps vs DXVK 30fps (DXVK sees 128MB VRAM); OxyRail DXMT 75fps vs 45-50fps. (src: nightforge-profiles.md)
- BO2 (plutonium-mac-aio) with saved 8x MSAA profile crashes in DXMT with CreateTexture2D E_INVALIDARG; DXMT reports 0 quality levels at 8x. Generic hazard for any game with saved 8x MSAA. (src: nightforge-profiles.md)
- Mullion #32: Starfield on M1 Max dies with E_INVALIDARG when NVIDIA Streamline wrappers are present; Mullion 0.4 supports M1/M2 and logs refused calls. (src: nightforge-profiles.md)
- In this setup DXMT is selected by runner (CX Preview/NotProton CX_GRAPHICS_BACKEND=dxmt), not by exe depth, so Nightforge's UE depth-4 gap (exe at Binaries/Win64/*-Shipping.exe) does not apply. UE5 -dx11 still hits dxmt#230 unless coherentEventCompletion or *-Win64-Shipping executable name is used. (src: nightforge-profiles.md)
- DXMT/GPTK shares a geometry shader + stream output weakness: GS stream-out (EmitStream) crash in libmetalirconverter on Witcher 3 DX12. (src: oct29-late-dxmt-copysub-winemac-bugs.md)
- Rocket League + EAC online works on M5 Pro via StonkGuy steamac (libkrun VM + patched FEX + Proton + DXMT), Linux EAC mode enabled by Psyonix; ban risk, use alt. (src: oct29-late-repo-finds.md)
- CS2 macgameport uses Wine 11+DXMT 10 patches; alt-tab freeze fixed by stock wine 11.16. (src: oct29-late-repo-finds.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[mullion]] [[notproton]] [[rosetta]]
