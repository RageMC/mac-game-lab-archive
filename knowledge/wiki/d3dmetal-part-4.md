---
type: tool
title: D3DMetal / GPTK: Part (4)
aliases: ["d3dmetal-part-4"]
tools: ["crossover", "d3dmetal", "dxmt", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["gptk4-agentic-notes.md", "layer-bugs-oct2026e.md", "new-wrappers-oct31-2026.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-deadlock-crossprocess-iosurface.md", "oct30-utm-d3dmetal-findings.md"]
---
# D3DMetal / GPTK: Part (4)

## Current
- gpucapture requires MTL_CAPTURE_ENABLED=1 in the launch environment to connect to gputoolsserviced. MTL_CAPTURE_ENABLED=1` (loads GPUToolsCapture.framework, connects to gputoolsserviced when an MTLDevice is created)." (src: gptk4-agentic-notes.md)
- gpucapture compatibility with Wine D3DMetal/DXMT is untested; DXMT expected to work, D3DMetal unknown. (src: gptk4-agentic-notes.md)
- D3DMetal 4.0b2 HD2 crash occurs in D3D12GraphicsCommandListMPL::SetRenderState -> SetRenderVertexBuffers looping over 65535 slots due to bound PSO being freed/corrupt. (src: layer-bugs-oct2026e.md)
- D3DMetal lacks OpenExistingHeapFromAddress, requiring translation layers to emulate shared game memory by syncing before ExecuteCommandLists. (src: layer-bugs-oct2026e.md)
- GPTK 4.0 beta 2 libs grafted into old wrappers (fmorrisey/Halo-CE-2026-Mac-GPTK) fix UE 5.5 DX12 RHIThread access violation under D3DMetal 2.1; tested on M5 Pro, macOS 26.6.2, Wine 10 under Rosetta; diagnostic string  in UE crash dump appears only in D3DMetal.framework proving it is the active renderer. "Fixed a UE 5.5 DX12 RHIThread access violation under D3DMetal 2.1 (tested on M5 Pro, macOS 26.6.2, Wine 10 under Rosetta). Diagnostic: the string \"AMD Compatibility Mode\" in a UE crash dump appears only in D3DMetal.framework, so it proves D3DMetal is the active renderer." (src: new-wrappers-oct31-2026.md)
- MetalBridge Heroic engine MetalBridge-Wine11.12-GPTK4b2 beta tested two games on M1 Max, macOS 27.0.1. (src: new-wrappers-oct31-2026.md)
- Watch Dogs 2 on M3 Max required D3DMetal + MSync for speed; a 3024x1964 reported screen resolution caused 4K rendering, fixed by disabling High Resolution Mode. (src: new-wrappers-oct31-2026.md)
- Witcher 3 DLSS/Frame Generation/Ray Tracing unlock requires D3DMetal with DLSS and a specific Steam build (lypiut/macOs-crossover-game-patch). (src: new-wrappers-oct31-2026.md)
- CS2 reached main menu on CrossOver 26.3 D3DMetal bottle using silent Steam install and launch command steam.exe -applaunch 730 (DX11) on M2, macOS 26. (src: new-wrappers-oct31-2026.md)
- Gamekit provides a SwiftUI launcher on GPTK 4 with a community compatibility wiki serving as a source of tested-setup data. (src: new-wrappers-oct31-2026.md)
- GPTK graft scripts for old wrappers are backup-first and dry-run by default (fmorrisey/Halo-CE-2026-Mac-GPTK). (src: new-wrappers-oct31-2026.md)
- NotProton can launch games from an existing CrossOver bottle without patching CrossOver itself (armax9/notproton-bottlepatch). (src: new-wrappers-oct31-2026.md)
- winecx 4.7.3 uses D3DMetal 4.0b3 for DX12 translation on top of Wine 11.18 Gcenx. (src: nightforge-profiles.md)
- Black Myth: Wukong benchmark on D3DMetal achieves 70 fps but crashes when AVX hint is enabled and frame-generation InsertFrame is active. (src: nightforge-profiles.md)
- Mullion 0.4 supports M1/M2 GPUs and logs refused calls; Starfield on M1 Max crashes with E_INVALIDARG when NVIDIA Streamline wrappers are present. (src: nightforge-profiles.md)
- UTM D3DMetal in VM: GS stream-out (EmitStream) crash in libmetalirconverter on Witcher 3 DX12 (same weakness as DXMT/GPTK: geometry shader + stream output). (src: oct29-late-dxmt-copysub-winemac-bugs.md)
- D3DMetal lacks extended resource sharing (D3D11 shared resources), causing crashes in games using DLSS/FSR on a separate D3D12 device via a DX11->DX12 bridge. (src: oct29-late-repo-finds.md)
- D3DMetal stubs cross-process shared textures, fences, and keyed mutex implementations, requiring projects like utmapp/d3dmetal-native to reimplement them. (src: oct29-late-repo-finds.md)
- New per-game/per-family launchers (Pear, Daeva, MacGacha, Arknights client, Fable, MacNeutron) appear weekly using Wine (CX/winecx-gptk or arm64 Wine+FEX) + DXMT or D3DMetal; many now require macOS 27. (src: oct29-launcher-wave-cpuid-framegen.md)
- MacNeutron's DXMTRS fork (Rust port + mtld3d) provides D3D9-12 on Metal with adaptive frame generation via MACNEUTRON_FRAMEGEN=1 (added 2026-10-28), reports SM6.8/FL12_1, but does not translate tessellation, mesh/RT shaders, append/consume buffers, UAV counters; Palworld and SMITE 2 (UE5) reported playable. adaptive frame generation" env MACNEUTRON_FRAMEGEN=1 (=always keeps every frame) added 2026-10-28; SM6.8/FL12_1 reported; not translated: tessellation, mesh/RT shaders, append/consume buffers, UAV counters. Palworld, SMITE 2 (UE5) reported playable." (src: oct29-launcher-wave-cpuid-framegen.md)
- Fable Doctor heuristic: identical crash on both DXMT and D3DMetal backends indicates game anti-tamper, not a translation bug; stop switching backends. (src: oct29-launcher-wave-cpuid-framegen.md)
- Rosetta 32-bit CPUID check in NC Guard (AION 2) hangs splash; aion2-wine-compat injects compat_cpuid.dylib; pattern applies to other protectors doing 32-bit CPUID/VM checks under Rosetta. (src: oct29-launcher-wave-cpuid-framegen.md)
- NotProton #264 Deadlock fix: root cause = game picked its Vulkan path, shader compilation failed; fix = delete game prefix, launch with forced D3DMetal (not DXMT-black-screen path first time); afterwards DXMT also works. Confirmed on M1 Max. (src: oct30-deadlock-crossprocess-iosurface.md)
- Witcher 3 DX12 on M4/macOS 27.2 hangs windowless with Cocoa loop + D3DMetalWineThread waiting – same family as Cmd+Tab/no-window cases. (src: oct30-deadlock-crossprocess-iosurface.md)
- UTM PR #8024 shows D3DMetal placed reserved textures with UAV access on sparse heaps; Metal silently drops shader writes there -> garbage geometry/GPU hangs (Subnautica 2). Fixed in D3DMetal build bundled with UTM. Suggests same class of bug for games using tiled/reserved UAV textures under GPTK; check DXMT/D3DMetal in CX26.3 for same (d3d12caps probe). (src: oct30-utm-d3dmetal-findings.md)
- UTM #7876: D3DMetal aborts in D3DMTexture::GetView (Metal validation rejects texture view) on D3D11 launch after ~20s shader compile (Civ V DX11, macOS 27). (src: oct30-utm-d3dmetal-findings.md)
- Wine macOS GlobalMemoryStatusEx returns only unallocated free pages (1-1.8GB, excludes inactive file cache) while D3DMetal reports big DXGI budget (ReSkate #402): games sizing pools from either can hang/oversubscribe. Workaround: clamp to DXGI card memory. (src: oct30-utm-d3dmetal-findings.md)
- Steam black window: winemac cannot show drawing from another process; fix is steamwebhelper --in-process-gpu --disable-gpu --no-sandbox (kurexi/wine-wrap #4 patch in kernelbase). (src: oct30-utm-d3dmetal-findings.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
