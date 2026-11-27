---
type: tool
title: DXMT (D3D10/11 -> Metal): Part (4)
aliases: ["dxmt-part-4"]
tools: ["crossover", "d3dmetal", "dxmt", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["oct29-launcher-wave-cpuid-framegen.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "scout-finds-nov03.md", "software-tso-cost-titanfall2-mac.md", "LOCAL-INDEX.md", "uncork-cs2-mouse-pacing.md", "underlords-1046930.md", "wine-mac.md", "winemac-bugzilla-oct2026.md", "wrapper-fixes-oct2026b.md", "lab/1040200/APPROACHES.md"]
---
# DXMT (D3D10/11 -> Metal): Part (4)

## Current
- MacNeutron fork DXMTRS (Mac-Neutron/DXMTRS) is a Rust port plus mtld3d providing D3D9-12 on Metal with D3D12 adaptive frame generation via MACNEUTRON_FRAMEGEN=1 (always keeps every frame) added 2026-10-28, reporting SM6.8/FL12_1 but not translating tessellation, mesh/RT shaders, append/consume buffers, UAV counters; Palworld and SMITE 2 (UE5) reported playable; changes AI-assisted and never upstreamed per DXMT policy. adaptive frame generation" env MACNEUTRON_FRAMEGEN=1 (=always keeps every frame) added 2026-10-28; SM6.8/FL12_1 reported; not translated: tessellation, mesh/RT shaders, append/consume buffers, UAV counters. Palworld, SMITE 2 (UE5) reported playable. Changes AI-assisted, never upstreamed (DXMT policy)." (src: oct29-launcher-wave-cpuid-framegen.md)
- Fable Doctor heuristic: identical crash on DXMT and D3DMetal backends indicates game anti-tamper, not translation bug; stop switching backends. (src: oct29-launcher-wave-cpuid-framegen.md)
- New per-game launchers (Pear, Daeva, MacGacha, Arknights client, Fable, MacNeutron) commonly use Wine (CX/winecx-gptk or arm64 Wine+FEX) plus DXMT or D3DMetal and many now require macOS 27. (src: oct29-launcher-wave-cpuid-framegen.md)
- CX Preview 20261015 bundled DXMT returns 0x80004002 for D3D12CreateDevice, indicating no D3D12 support in this build (src: oct30-utm-d3dmetal-findings.md)
- DXMT uses  to enable NVIDIA extensions like DLSS via MetalFX "DXMT: DXMT_ENABLE_NVEXT=1" (src: positron-bridgeplay-presets.md)
- Positron profile sets  for loading scenes "dxmt-fps-cap 120 for loading scenes" (src: positron-bridgeplay-presets.md)
- Where Winds Meet hits a random  in `newComputePipelineState` with a garbage MTLDevice receiver in DXMT, cache not the cause "Where Winds Meet DXMT random NSInvalidArgumentException in newComputePipelineState (garbage MTLDevice receiver), cache not the cause" (src: positron-bridgeplay-presets.md)
- Runeon’s DXMT fork rebases onto upstream main as version 0.80‑runeon.6 (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- Shader cache format version AIRCONV_VERSION is now 26 (previously 18), causing caches to be rebuilt (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- The Runeon fork documents 23 safe D3D11/DXGI fixes including sampler anisotropy clamp and Map NULL handling (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- Remaining unimplemented behavior: Map() of a default resource with NULL pMappedResource aborts via UNIMPLEMENTED (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- Enabling MTL_DEBUG_LAYER=1 mitigates a D3DMetal 3.0 startup race in Planet Coaster 2 at ~7 % performance cost (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- Setting MTL_HUD_LOG_ENABLED=1 enables per‑frame Metal HUD logging for scripted FPS measurement (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- DXMT binaries include the NX_COMPAT DllCharacteristic, unlike bundled DXVK which lacks it, avoiding Wine’s executable‑memory slowdown (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- piwas-21/cs2-apple-silicon provides a CLI for reproducible setup of CS2 on Wine with DXMT and MSync. (src: scout-finds-nov03.md)
- Apple Silicon HW TSO mode needs entitlement com.apple.developer.cross-architecture-support for native speed (src: software-tso-cost-titanfall2-mac.md) (src: software-tso-cost-titanfall2-mac.md)
- Software ordering without TSO entitlement measures ~2.5x slower CPU-side in DXMT tests (src: software-tso-cost-titanfall2-mac.md) (src: software-tso-cost-titanfall2-mac.md)
- CrossOver 26 includes DXMT backend for D3D10/11/12 and resolves issues in Diablo IV and Epic/GOG Galaxy. (src: LOCAL-INDEX.md)
- Certain DXMT forks add D3D12 tiled‑resource support and fix a critical MetalFX DLSS write‑fence bug. (src: LOCAL-INDEX.md)
- OmniTroid branch implements native D3D9 on DXMT, exposing Metal API specifics and current Wine conformance failures. (src: LOCAL-INDEX.md)
- DXMT fix for Revit 2027 DX11 geometry‑shader miscompile where vertex data was read incorrectly. (src: LOCAL-INDEX.md)
- macOS 27 crash caused by uninitialized device_ in ClearUAV was fixed by updating DXMT. (src: LOCAL-INDEX.md)
- Uncork 0.16.3 (closed, arm64, macOS14+) uses DXMT per bottle. (src: uncork-cs2-mouse-pacing.md)
- CS2 on Uncork 0.16.3 achieved 69‑72% of frame intervals within 1 ms of the mean, with Metal HUD showing Direct mode bypassing the compositor. (src: uncork-cs2-mouse-pacing.md)
- Uncork CS2 testing measured macOS NSEvent mouse event rate at ~119 Hz on a 120 Hz display, while EventTap/GCMouse delivered ~843 Hz, indicating raw input can improve latency for DXMT games. (src: uncork-cs2-mouse-pacing.md)
- Setting the per‑exe Windows version to Windows 7 or 8 in winecfg fixes blank context menus in CrossOver/Uncork games. (src: uncork-cs2-mouse-pacing.md)
- dxmt via launchctl env can boot Dota Underlords on NotProton and keep the process alive for 300 seconds, though visual output was unverified. (src: underlords-1046930.md)
- PearSilicon does not pin a DXMT version and uses an optional per‑engine overlay from the 3Shain/dxmt repository. 3Shain/dxmt`." (src: wine-mac.md)
- DXMT requires a Wine build that exports winemac's Metal view symbols; Gcenx release builds hide those symbols, causing PearSilicon's launch plan to refuse DXMT rather than abort. (src: wine-mac.md)
- The CX26 baseline includes DXMT version 0.72. (src: wine-mac.md)
- PearSilicon routes D3D10/11 calls to DXMT and D3D11/12 calls to D3DMetal. (src: wine-mac.md)
- winemac.drv regression commit 1a1d1f3f (Wine 11.16+, MR !11567) causes Deep Rock Galactic to hang forever on the layered splash, with all 6 launches stalling until a debugger attaches — (src: winemac-bugzilla-oct2026.md)
- Fallout Shelter runs correctly under DXMT on M1 Air using Freequay Wine CX 26.3.  (src: wrapper-fixes-oct2026b.md) (src: wrapper-fixes-oct2026b.md)
- Final Fantasy XIV Dawntrail benchmark D3D11 scores 2679 points on M1 Air with DXMT.  (src: wrapper-fixes-oct2026b.md) (src: wrapper-fixes-oct2026b.md)
- DXMT's HUD reports presentation mode ( or "Direct") and macOS Game Mode status (On/Off), plus real-time fps, GPU ms, feature level, and version (e.g., "DXMT D3D11 FL_11_1 v0.80-279-g8f06be3, about 42 fps, 15 ms GPU, \"Composited\", Game Mode Off") "HUD shows DXMT D3D11 FL_11_1 v0.80-279-g8f06be3, about 42 fps, 15 ms GPU, \"Composited\", Game Mode Off." (src: lab/1040200/APPROACHES.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[notproton]] [[rosetta]]
