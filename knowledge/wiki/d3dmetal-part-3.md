---
type: tool
title: D3DMetal / GPTK: Part (3)
aliases: ["d3dmetal-part-3"]
tools: ["crossover", "d3dmetal", "dxmt", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["d3dmetal-cmdtab-repro-attempt-oct29.md", "d3dmetal-sync-overhead-apple-forum.md", "ds2-d3dmetal-feature-checks.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "frame-generation-mac.md", "game-compat-patterns.md", "gptk4-agentic-notes.md"]
---
# D3DMetal / GPTK: Part (3)

## Current
- Oct 2026 repro attempt for Cmd+Tab crash (Apple 842758) on M1 Max macOS 27.2 with D3D11 exclusive fullscreen did not trigger the crash because automated keystrokes failed (osascript error 1002) and focus never left the app, so zero mode‑list rebuilds occurred. open -a Notes`, `set frontmost` of Finder/Notes, `tell Finder to activate` never took focus from fs.exe (stayed frontmost). So no app deactivate/activate happened; 0 mode-list rebuilds." (src: d3dmetal-cmdtab-repro-attempt-oct29.md)
- WINEDEBUG=+display produced no trace lines through the wine wrapper (365 stderr lines, all D3DMetal/fsr4), suggesting the environment variable may not pass; recommends trying via cxstart or the bottle's own wine64 directly. wine` wrapper (365 stderr lines, all D3DMetal/fsr4) - env may not pass; try `WINEDEBUG=+display` via cxstart or the bottle's own wine64 directly." (src: d3dmetal-cmdtab-repro-attempt-oct29.md)
- Manual testing needed: run  (bottle probe, d3dmetal) and press Cmd+Tab 10× by hand; also Mission Control during a D3D12 run for bug 852816. "Needs the user: run  (bottle probe, d3dmetal) and press Cmd+Tab 10x by hand; also Mission Control during a D3D12 run for 852816." (src: d3dmetal-cmdtab-repro-attempt-oct29.md)
- Proxy dxgi.dll was not built because the bug was not reproduced and there is no evidence it is needed. (src: d3dmetal-cmdtab-repro-attempt-oct29.md)
- Prepared test script  logging to out‑*/ but not run due to needing keyboard input; wrapper path to wine unverified. "Later: prepared ~/src/cmdtab-test/run-cmdtab.sh <d3dmetal|dxmt> [w] (logs to out-*/); not run (needs keyboard). Wrapper path to wine unverified." (src: d3dmetal-cmdtab-repro-attempt-oct29.md)
- Death Stranding 2 on M2 Max (CX 26.1 RC, macOS 26.4) spends ~42 % of frame time in D3DMetal synchronisation (Metal System Trace); many D3DMetal titles pace sync ~30 ms. (src: d3dmetal-sync-overhead-apple-forum.md)
- Apple DTS notes DXMT (D3D11) vs D3DMetal (D3D12 explicit barriers/fences) are not comparable; Rosetta + Wine + D3DMetal overhead is mixed and has no workaround. (src: d3dmetal-sync-overhead-apple-forum.md)
- Implication from the report: D3D12 titles are bounded by D3DMetal sync overhead; for D3D11 titles prefer DXMT. (src: d3dmetal-sync-overhead-apple-forum.md)
- Steam black‑window fix is now in four wrappers (Brandy, Carafe, Scotch 1.2.3, Highball #282) using a single‑process steamwebhelper with flags. (src: d3dmetal-sync-overhead-apple-forum.md)
- Wine bug 60034 reports a startup crash regression on Apple Silicon for Wine 11.13+ versus 10.6 (Resource Hacker). (src: d3dmetal-sync-overhead-apple-forum.md)
- Death Stranding 2 fails to initialize on D3DMetal 3.0 (CX 26/Preview) because the Decima engine requires DXGI_FEATURE_PRESENT_ALLOW_TEARING, D3D12_OPTIONS2.DepthBoundsTestSupported and HDR colorspace, which D3DMetal reports as unavailable. (src: ds2-d3dmetal-feature-checks.md)
- DXMT device init-order crash on macOS 27 (2026-10-30) — D3D11 device creation dies with  (garbage receiver 0x9090...). Seen in Yaagl 0.4.0 Genshin CN on macOS 27.0.1 (yaagl #781). (src: dxmt-init-order-macos27-crash.md)
- Cause: ClearUAV ctor calls ArgumentEncodingContext::getComputePipeline() which reads ctx.device_, declared after clear_uav_cmd -> uninitialized. Heap-content dependent, so appears on new macOS. (src: dxmt-init-order-macos27-crash.md)
- Any wrapper bundling old DXMT on macOS 27 may show this; fix = update DXMT. (src: dxmt-init-order-macos27-crash.md)
- GPTK4/CX27 context: CX27 Apple-Silicon-only, no 32-bit bottles; D3DMetal 4 targets Metal 4; no public Wine bump list found. (src: dxmt-init-order-macos27-crash.md)
- DXMT main 10-27 added D3D12 tessellation, GS pointlist fix, double-free fix of sm50_err. (src: dxmt-init-order-macos27-crash.md)
- Arkham Knight on D3DMetal achieves 92 fps at 1800x1169 (High) and 65 fps at native resolution on M4 Max/M2 Pro macOS 26-27. (src: endfield-hadron-steamwine-oct29.md)
- CrossOver 26.3 includes winemac hooks for D3DMetal among 221 changed files vs wine-11.0. (src: endfield-hadron-steamwine-oct29.md)
- Hadron's ntdll patch for ReadProcessMemory uses mincore to skip untouched anonymous pages (MINCORE_ANONYMOUS 0x80) to avoid footprint leak; compiles on arm64 but untested in CrossOver due to architecture mismatch. (src: endfield-hadron-steamwine-oct29.md)
- D3DMetal 3.0 is missing several D3D12 capabilities that D3DMetal 4 provides, leading to blocked games. (src: engine-coverage-oct2026.md)
- RDR2 DLSS‑G to MetalFX mod () tested on M4 MacBook Air, macOS 27, CrossOver with D3DMetal 3 / GPTK 3, 100 Hz display; takes depth and motion data RDR2 sends to DLSS and feeds MetalFX frame generation. "a  that takes the depth and motion data RDR2 already sends to DLSS and feeds MetalFX frame generation. Tested on an M4 MacBook Air, macOS 27, CrossOver with D3DMetal 3 / GPTK 3, 100 Hz display." (src: frame-generation-mac.md)
- Open question whether MetalFX frame generation can be reused for other DLSS‑only titles and whether it works with DXMT rather than D3DMetal. (src: frame-generation-mac.md)
- MetalFX frame interpolator takes two frames + motion vectors + depth; reuses upscaler's MV/depth if already adopted (WWDC25 211); optional  overlay; `depthReversed`, `motionVectorScaleX/Y` in descriptor; units undocumented. "MetalFX frame interpolator takes two frames + motion vectors + depth; reuse the upscaler's MV/depth if already adopted (WWDC25 211). Optional  overlay; `depthReversed`, `motionVectorScaleX/Y` in descriptor. Units undocumented in what we could read." (src: frame-generation-mac.md)
- MetalFX frame interpolator needs macOS 26+ and adds ~1 frame latency (secondhand from Bevy docs). (src: frame-generation-mac.md)
- D3DMetal 3.0 (stable 26.3) lacks fixes present in 4.0b3 for Life is Strange DE freeze and CONTROL Resonant colors; MacGameFix flags these fixes as . (src: game-compat-patterns.md) (src: game-compat-patterns.md)
- Monster Hunter Wilds on CX26 shows false  warning; CX26.1 hits GPU command-buffer timeout before menu, a regression versus January working setup with D3DMetal+MSync. (src: game-compat-patterns.md) (src: game-compat-patterns.md)
- apple/game-porting-toolkit GitHub is for NATIVE ports, not Wine fixes. (src: gptk4-agentic-notes.md)
- macOS 27 includes gpucapture and gpudebug CLI tools for GPU frame capture and analysis. gpucapture` (CLI GPU frame capture), `gpudebug` (analyze capture);" (src: gptk4-agentic-notes.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[rosetta]]
