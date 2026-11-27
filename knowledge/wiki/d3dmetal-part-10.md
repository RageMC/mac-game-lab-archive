---
type: tool
title: D3DMetal / GPTK: Part (10)
aliases: ["d3dmetal-part-10"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "rosetta"]
games: []
status: partial
updated: 2026-11-14
sources: ["knowledge/apple-forum-d3dmetal-bugs-2026.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "knowledge/d3d12-caps-probe.md", "knowledge/d3dmetal-shader-cache.md", "knowledge/d3dmetal-crossover.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/d3dmetal-on-upstream-wine.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "cider-research-docs-sep2026.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "d3dmetal-cmdtab-repro-attempt-oct29.md", "d3dmetal-sync-overhead-apple-forum.md", "ds2-d3dmetal-feature-checks.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "frame-generation-mac.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "layer-bugs-oct2026e.md", "new-wrappers-oct31-2026.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-deadlock-crossprocess-iosurface.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "rdr2-mac-framegen.md", "rosetta-lane-cxcompatdb-gnutls.md", "scout-finds-nov03.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "steam-ui-prefix-winemac-oct29z.md", "uncork-cs2-mouse-pacing.md", "wine-mac.md", "winemac-input-steam-ipc-alloy.md", "witcher3-gggmac-metalfx.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "lab/1040200/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/RESEARCH.md", "lab/2054970/APPROACHES.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "lab/526870/APPROACHES.md", "lab/1771300/RESEARCH.md", "lab/1771300/SWARM.md", "silo-eval-nov11.md", "lab/2322010/APPROACHES.md", "lab/2322010/SWARM.md"]
---
# D3DMetal / GPTK: Part (10)

## Current
- Highball (Wine 11/D3DMetal) fixes L4D2 freezes, Steam hangs, and Forza/Control glitches via engine updates and sync tweaks.  (src: highball-maintainer-findings-oct29.md) (src: LOCAL-INDEX.md)
- M1 shows D3DMetal failures; M3+ prefers DXMT over D3DMetal per Sikarugir 10.0 engine game ratings.  (src: highball-db-reports-oct29.md) (src: LOCAL-INDEX.md)
- CrossOver provides per-bottle config toggles for D3D backends, MSync, and AVX.  (src: cx-launch-contract-decanter.md) (src: LOCAL-INDEX.md)
- DXMT forks (McKack, willfaust, elseform) add D3D12 tiled resource support and fix a critical MetalFX DLSS write fence bug.  (src: dxmt-forks-d3d12.md) (src: LOCAL-INDEX.md)
- "Accept the Steam EULA + SteamDeck=1 (do first). Change: `game-lab.py run 2322010 300` with the patched run loop (auto Accept) and lab/2322010/launch-env `SteamDeck=1` (new per-game file, written into Steam LaunchOptions on the run's Steam restart; already tested on a localconfig copy -> `SteamDeck=1 CX_GRAPHICS_BACKEND=d3dmetal %command%`)." (src: lab/2322010/APPROACHES.md)
- "" "Recommended GPTK args (src: RipperMoonKit gowr.md): ." (src: lab/2322010/APPROACHES.md)
- "Our Rosetta tool defaults ROSETTA_ADVERTISE_AVX=1 (macOS 15+ Rosetta has AVX2/F16C)." (src: lab/2322010/APPROACHES.md)
- MetalFX upscaling/frame-generation path is disabled on ARM64 Wine (), confirmed in God of War Ragnarök logs. "MetalFX upscaling is ignored on ARM64 Wine: " (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- Game processes terminate with exit code ‑1, indicating abnormal termination. (src: lab/2322010/SWARM.md)
- Tracked game processes exit immediately with error code -1, preventing launch. (src: lab/2322010/SWARM.md)
- Wine fails to load Bluetooth driver  with access violation `c00000e5` and auto-start error 1359 "00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" / "0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359" (src: lab/2322010/SWARM.md)
- Game stuck at launcher/settings dialog with no frames presented `"stage": ` — the game never reached playable state. `"stage_note": "no presented frames; check the screenshots for a launcher/settings dialog that needs Play (not measured)"` (src: lab/2322010/SWARM.md)
- DXMT uniquely provides direct DX12‑to‑Metal translation without a Vulkan → MoltenVK hop, allowing God of War Ragnarök to bypass the  check on Apple Silicon. "DXMT is the only mature DX12‑to‑Metal translator that runs without a Vulkan → MoltenVK hop. It has been reported to let God of War Ragnarök pass the  check on Apple Silicon (ProtonDB #2024‑09‑12)." (src: lab/2322010/SWARM.md)
- To activate the D3DMetal backend in a CrossOver bottle, set the environment variables  and `D3DMETAL=1` and install the latest CodeWeavers “D3DMetal” package. "Add to the bottle’s env:<br>`export DXVK_USE_METAL=1`<br>` (src: lab/2322010/SWARM.md)
- D3DMetal translates DX12 calls directly to Metal and is the default path used by CrossOver on Apple Silicon.  (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- God of War Ragnarök logs confirm  on M1 Max. "ignored on arm64 Wine: D3DM_ENABLE_METALFX" (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- Use Mullion's  to test older GPU fallback paths on M1 Max. " ([CODE.md 1.5](CODE.md#1-design)) masks selected capability queries, so the fallback paths an older Mac takes can run on a newer one: `tests/run.py` runs each test as the Mac's own GPU, as Apple9, Apple8 and Apple7, and as those three with Direct3D 12 kept off Metal 4, unless `-`" (src: inbox/SPEEDUP-VERIFIED.md)
- Use PlayHub's D3DMetal shader cache auto-backup watcher to preserve compiled shaders. (src: inbox/SPEEDUP-VERIFIED.md)
- Prefer D3DMetal over DXVK for games that use geometry shaders, as Metal can emulate them correctly. (src: inbox/SPEEDUP-VERIFIED.md)
- Enable detailed Mullion debugging by setting  and `MULLION_TRACE_GPU=1`. "MULLION_TRACE_GPU=1 and the other MULLION_TRACE_ categories log one kind of problem in detail, as docs/tracing.md describes." (src: inbox/SPEEDUP-VERIFIED.md)
- Use a small cross-platform APE installer with a release manifest and install smoke tests to speed up system setup. (src: inbox/SPEEDUP-VERIFIED.md)
- Apply FSR 3.1 Quality or Balanced upscaling for better performance on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- MetalStream routes NVIDIA Streamline DLSS upscaling and frame generation to MetalFX via GPTK nvngx.dll, removing the HAGS requirement that typically disables DLSS under Wine. (src: inbox/SPEEDUP-VERIFIED.md)
- Overpass-runtime enables D3D12, NVAPI, and NGX in DXMT, allowing D3D12 games to use NVIDIA DLSS super-resolution mapped to Apple MetalFX. (src: inbox/SPEEDUP-VERIFIED.md)
- The luma-dlss-metalfx script spoofs the GPU vendor ID to AMD (0x1002) in dxmt.conf to bypass the NGX SDK's vendor check and enable MetalFX on DX11 titles. (src: inbox/SPEEDUP-VERIFIED.md)
- A 2-byte NOP patch to the  branch unblocks Streamline/DLSS features in games that gate them behind Wine detection. "The game blocks this under Wine; one 2-byte patch fixes it." (src: inbox/SPEEDUP-VERIFIED.md)
- Madeira provides a per-game Japanese locale switch (LC_ALL=ja_JP.UTF-8) with bundled code-page tables to fix text rendering in Japanese games. (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-14 REFramework improves performance and enables upscaling in Dragon's Dogma 2 (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-14 DXVK is extremely mature and is the default backend for most modern games despite the two‑hop translation path (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- D3DMetal translates DirectX 12 to Metal via Vulkan and MoltenVK (DXVK + MoltenVK path).  (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md) - superseded 2026-11-19 by swarm echo with no primary source; D3DMetal (Apple GPTK) translates D3D11/12 directly to Metal, no Vulkan/MoltenVK layer (src: https://developer.apple.com/games/game-porting-toolkit/)
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[mullion]] [[rosetta]]
