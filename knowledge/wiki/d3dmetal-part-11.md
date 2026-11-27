---
type: tool
title: D3DMetal / GPTK (continued: d3dmetal-part-11)
aliases: ["d3dmetal-part-11"]
tools: ["crossover", "d3dmetal-part", "d3dmetal", "dxmt", "moltenvk", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-16
sources: ["knowledge/apple-forum-d3dmetal-bugs-2026.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "knowledge/d3d12-caps-probe.md", "knowledge/d3dmetal-shader-cache.md", "knowledge/d3dmetal-crossover.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/d3dmetal-on-upstream-wine.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "cider-research-docs-sep2026.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "d3dmetal-cmdtab-repro-attempt-oct29.md", "d3dmetal-sync-overhead-apple-forum.md", "ds2-d3dmetal-feature-checks.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "frame-generation-mac.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "layer-bugs-oct2026e.md", "new-wrappers-oct31-2026.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-deadlock-crossprocess-iosurface.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "rdr2-mac-framegen.md", "rosetta-lane-cxcompatdb-gnutls.md", "scout-finds-nov03.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "steam-ui-prefix-winemac-oct29z.md", "uncork-cs2-mouse-pacing.md", "wine-mac.md", "winemac-input-steam-ipc-alloy.md", "witcher3-gggmac-metalfx.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "lab/1040200/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/RESEARCH.md", "lab/2054970/APPROACHES.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "lab/526870/APPROACHES.md", "lab/1771300/RESEARCH.md", "lab/1771300/SWARM.md", "silo-eval-nov11.md", "lab/2322010/APPROACHES.md", "lab/2322010/SWARM.md", "diablo4-nvapi-d3dx9-gather-nov15.md", "wineforge-usync-krun-nov15.md"]
---
# D3DMetal / GPTK (continued: d3dmetal-part-11)

## Current
- Missing Windows.Foundation.UniversalApiContract 14.0.0.0 -> System.TypeLoadException blocks launch; Wine failing to load the Bluetooth driver service terminates the game; critical-section wait timeout = thread deadlock. (src: lab/2054970/SWARM.md)
- Severe stalls: Metal HUD frame-time spikes up to 9025.85 ms. (src: lab/2054970/SWARM.md)

- Subtopic: [[d3dmetal-part-9]] (Highball #843 launch options, Kingdom Come: Deliverance II notes; moved verbatim)
- D3DMetal GPTK 4.0b2 lacks Direct3D 10 support (DXGID3D10CreateDevice/D3D10CreateDevice are stubs returning E_FAIL), requiring D3D10-only games to be routed to DXMT/DXVK. (src: silo-eval-nov11.md)
- Per-exe backend routing via Wine AppDefaults\<exe>\DllOverrides is superseded by WINEDLLOVERRIDES per name form (plain name beats AppDefaults), allowing a launcher exe to use DXVK while Game.exe uses D3DMetal. (src: silo-eval-nov11.md)
- On arm64 Wine the env var  is ignored, so the Direct3D-to-Metal translation flag is dropped; Wine then falls back to a slower software path or may refuse to create a D3D device, causing hangs or very low performance. "ignored on arm64 Wine: D3DM_ENABLE_METALFX" (src: lab/1771300/SWARM.md)
- Set  (or `PROTON_USE_D3DMetal=1`) and disable DXVK with `PROTON_NO_DXVK=1` to enable the D3DMetal backend. "Enable the D3DMetal backend – set  (or `PROTON_USE_D3DMetal=1` if using Proton) and keep DXVK disabled (`PROTON_NO_DXVK=1`)." (src: lab/1771300/SWARM.md)
- Nectarine achieves 1.6–10x performance gains over DXVK on macOS via D3DMetal, though it requires significant patching for socket, audio, and GPU stability.  (src: nectarine-engine.md) (src: LOCAL-INDEX.md)
- Witcher 3 DX12/MetalFX requires LPM off for benchmarks; D3DMetal NGX bridge fixes discovery.  (src: witcher3-gggmac-metalfx.md) (src: LOCAL-INDEX.md)
- D3DMetal UAV hangs fixed; reserved UAV bugs are UTM-specific, not general.  (src: oct30-utm-d3dmetal-findings.md) (src: LOCAL-INDEX.md)
Overflow moved verbatim (compaction 2026-11-15):
- [[d3dmetal-part-10]] - Part (10)
- GPTK version 4.7.4/4.8.1 regressions may break previously working games; pin to 4.7.3 as a workaround. (src: diablo4-nvapi-d3dx9-gather-nov15.md)
- Wine's d3dx9 D3DXGatherFragments functions are abort stubs, causing crashes; Bridgeplay PR #3770 patches them to return E_NOTIMPL. (src: diablo4-nvapi-d3dx9-gather-nov15.md)
- WineForge 0.6.0.9 (Wine 11.22) adds D3DMetal+Rosetta focus, retains CodeWeavers patch IDs, and requires macOS 27 SDK for native fullscreen. (src: wineforge-usync-krun-nov15.md)
- WFDXCompat supplies PE shim DLLs that forward calls to D3DMetal, introducing NV12 (R8+RG8) support, Agility SDK activation, and fixes UE media black video/stalls; its D3D11 companion adds ID3D11DeviceContext1, GDI IDXGISurface, and a D3D10 bridge for Rockstar launcher. (src: wineforge-usync-krun-nov15.md)
- USync 6 provides a shared‑memory synchronization primitive using os_sync_wait_on_address, an alternative to msync, for Wine 11.22 builds, potentially improving D3DMetal performance. (src: wineforge-usync-krun-nov15.md)
- Highball compatibility database reports Cyberpunk 2077 achieves 60–82 fps on Apple M5 using D3DMetal with FSR 2.1, and Red Dead Redemption 2 runs on M1 Pro after a MoltenVK fix. (src: inbox/SPEEDUP-VERIFIED.md)
- Use the D3DMetal backend for modern DX11/DX12 games to avoid the DXVK→MoltenVK translation layer, improving performance. (src: inbox/SPEEDUP-VERIFIED.md)
- Upgrade the bottle's DXVK and MoltenVK to the latest community builds (Gcenx mac‑async DXVK + patched libMoltenVK) for dramatic FPS gains in titles such as God of War (2018), The Witcher 3, and Star Wars: Battlefront II. (src: inbox/SPEEDUP-VERIFIED.md)
- Enable the DLSS→MetalFX bridge by setting  and `WINEMSYNC=1` in the bottle config and copying `nvngx.dll`/`nvapi64.dll` into `windows/system32`. "which emulates NVIDIA DLSS with MetalFX" (src: inbox/SPEEDUP-VERIFIED.md)
- Replace CrossOver’s bundled D3DMetal 3.0 with GPTK 4 (D3DMetal 4) to fix UE 5.6 DX12 crashes and unlock Feature Level 12_2, Shader Model 6.6, and Resource Binding Tier 3. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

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
Related: [[crossover]] [[d3dmetal-part]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]] [[rosetta]]
