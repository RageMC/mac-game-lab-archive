---
type: tool
title: "Archive 2 of fex (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "fex", "kosmickrisp", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-21
sources: ["lab/1771300/SWARM.md", "kcd2-eula-window-layer-nov12.md", "nvmac-fallout-nv-review-nov20.md", "LOCAL-INDEX.md", "lab/2322010/SWARM.md", "crossfree-mach9-launcher-nov17.md", "crossfree-mach9-rules-mined-nov17.md", "arclume-macrunner-nov17.md", "x87sidecar-rosetta-test-nov20.md", "maclauncher-kosmickrisp-vkd3d-nov21.md", "knowledge/wiki/fex-archive-2.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# "Archive 2 of fex (superseded and overflow)"

## Current
- FEX tuning for UE5 on macOS uses TOML config with MaxBlockInst=200, EnableTSO=true, threaddb.Enable=true (dot notation), launched via FEX_CONFIG=~/fex_kc2.toml notproton-fex-41073. , `EnableTSO=true`, `threaddb.Enable=true` + `FEX_JIT=off` for testing" (src: lab/1771300/SWARM.md)
- FEX-Intel UE5 threads document that smaller MaxBlockInst (200), EnableTSO=true, and threaddb Enable=true reduce stutter for UE5 titles under FEX on macOS.  (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- FEX_JIT=off isolates translation crashes during testing, not just improves compatibility. " isolates translation crashes." (src: lab/1771300/SWARM.md)
- FEX-Emu on macOS is highly experimental for Windows PE executables and is likely the cause of wine_started=False errors.  (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- The FEX backend might fail at binary translation or DLL loading stages.  (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- GPU spoofing via Wine's Direct3D can be enabled to bypass GPU checks in Windows games on macOS. (src: lab/1771300/SWARM.md)
- The FEX‑Intel repository provides Intel‑specific optimizations and UE5 tuning guidance for FEXCore on macOS. (src: lab/1771300/SWARM.md)
- Wine GPU spoofing documentation URL for Direct3D is https://wiki.winehq.org/Direct3D#GPU_Spoofing (src: lab/1771300/SWARM.md)
- FEX configuration guide is hosted at https://github.com/FEX-Emu/FEX/wiki/Configuration (src: lab/1771300/SWARM.md)
- ProtonDB compatibility page for Dragon's Dogma 2 (app 1771300) is https://www.protondb.com/app/1771300 (src: lab/1771300/SWARM.md)
- notproton-fex-41073 uses FEX-based x86_64→ARM64 translation for Kingdom Come: Deliverance II, with no backend configured yet. notproton-fex-41073` (FEX-based x86_64→ARM64 translation). No backend configured yet." (src: lab/1771300/SWARM.md)
- Replace the FEX‑based wrapper with a standard Wine‑GE or CrossOver bottle by creating a clean 64‑bit prefix and installing runtimes via . "Replace the FEX‑based wrapper with a standard Wine‑GE or CrossOver bottle – (src: lab/1771300/SWARM.md)
- winemac raises an active window to CGShieldingWindowLevel()+1 when displays are captured, and to NSStatusWindowLevel+1 (26) when only fullscreen, affecting window detection for FEX‑based games. (src: kcd2-eula-window-layer-nov12.md)
- Do not clear MVK_CONFIG_RESUME_LOST_DEVICE; set it to 1 to improve device resume for D3DMetal games under FEX. (src: nvmac-fallout-nv-review-nov20.md)
- EAC on FEX finds no fixes applied because CrossOver uses mixed prologues and no video tests were run. (src: LOCAL-INDEX.md)
- FEX defaults favor throughput; UE5 is latency-sensitive, so TSO + smaller MaxBlockInst reduce stutter and crashes. (src: lab/1771300/SWARM.md)
- Execution order for Windows games on Mac: try Proton-GE + VKD3D first, then DXMT, GPU spoofing, fullscreen fixes, CrossOver bottle; FEX is last resort. (src: lab/1771300/SWARM.md)
- notproton-fex is the current FEX-based tool used for x86_64→ARM64 translation of Windows games on macOS. (src: lab/1771300/SWARM.md)
- FEX optimizations for God of War Ragnarök include updating RootFS to Ubuntu 24.04 and setting  for better AVX2 translation of heavy CPU workloads. "FEX optimizations: update RootFS to Ubuntu 24.04 + " (src: lab/2322010/SWARM.md)
- Updating FEX RootFS to Ubuntu 24.04 for notproton-fex-41073 provides newer glibc/libstdc++ that reduce instruction faults in x86→ARM translation. (src: lab/2322010/SWARM.md)
- [[fex-part-5]] - Part (5)
- FEX performs x86/x64→arm64 translation without using Rosetta, as used by crossfree on macOS 26.4+. (src: crossfree-mach9-launcher-nov17.md)
- crossfree supports DXMT for D3D10/11, vkd3d-proton for D3D12 via MoltenVK, and mtld3d for D3D9→Metal; DXMT/D3DMetal lack D3D9 support. (src: crossfree-mach9-launcher-nov17.md)
- Per‑game rule can set FEX_HARDWARE_TSO=0, e.g., for Rise of Nations with d3d9=wined3d. (src: crossfree-mach9-launcher-nov17.md)
- crossfree launcher blocks environment variables that duplicate its own settings, such as WINEDLLOVERRIDES. (src: crossfree-mach9-launcher-nov17.md)
- FEX_X87REDUCEDPRECISION=1 (mach9 default) (src: crossfree-mach9-rules-mined-nov17.md)
- Mapping of FEX_HARDWARE_TSO to stock FEX (src: crossfree-mach9-rules-mined-nov17.md)
- GTA IV video memory hint  "GTA IV: `-availablevidmem 2048.0`." (src: crossfree-mach9-rules-mined-nov17.md)
- Prefer mtld3d over wined3d for D3D9 titles (src: crossfree-mach9-rules-mined-nov17.md)
- MacRunner 1.1.2 includes HyperBridge, a FEX-Emu port to macOS with MAP_JIT, W^X scopes, 16K pages. (src: arclume-macrunner-nov17.md) (src: arclume-macrunner-nov17.md)
- MacRunner implements ARM64EC graphics and DX9 via its own DXMT fork. (src: arclume-macrunner-nov17.md) (src: arclume-macrunner-nov17.md)
- Gothic 3 performance claims on MacRunner are owner-reported, unmatched settings, not a benchmark. (src: arclume-macrunner-nov17.md) (src: arclume-macrunner-nov17.md)
- MacRunner/HyperBridge has a known open shutdown failure issue. (src: arclume-macrunner-nov17.md) (src: arclume-macrunner-nov17.md)
- 64-bit PE under Wine + x87sidecar wrapper achieves 17x speedup (10.06 s -> 0.59 s) in synthetic x87 loop. (src: x87sidecar-rosetta-test-nov20.md)
- 32-bit PE under same x87sidecar wrapper shows no speedup (10.4 s -> 10.4 s) despite  printing. "32-bit PE under the same wrapper: 10.4 s -> 10.4 s, no gain, although \"x87 acceleration on\" prints" (src: x87sidecar-rosetta-test-nov20.md)
- nvmac's DEP-on-load fixes DXVK page-fault stalls caused by exe without NX_COMPAT creating RWX maps triggering Rosetta exception server. (src: x87sidecar-rosetta-test-nov20.md)
- 32-bit x87 miss candidates are athei's cx-*-patched wine (wow64cpu/LDT setup) vs CodeWeavers' wow64cpu in this runner. (src: x87sidecar-rosetta-test-nov20.md)
- FEX integration via borealis-fex-fix is limited to CX Preview 27.0.0.41073 ARM64 and NotProton FEX, and is only tested on M4. "Tested only on M4 (Project Borealis Prologue, needs -DP=Windows_Performance; default profile hit a Metal command queue timeout)." (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- FFXI FPS improvement (11 -> 38-51 fps) comes from athei/wine-build, not this NotProton FEX runner. (src: x87sidecar-rosetta-test-nov20.md)
- Using x87sidecar with Wine under Rosetta speeds up 64-bit PE x87 operations ~17×, reducing runtime from 10.06 s to 0.59 s "" (src: x87sidecar-rosetta-test-nov20.md)
- Older facts and superseded claims moved to [[fex-archive-2]] (src: knowledge/wiki/fex-archive-2.md)
- 2026-11-20 VRAM detection fix prevents a 64 MB limit, avoiding silent crashes and allocation failures, allowing sustained performance (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-20 AArchX can be selected per‑bottle as an experimental x86‑64→arm64 translator alternative to Rosetta 2 via MacNCheese bottle settings (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-20 Wine built for ARM64EC runs natively on M1 Max, so only the game's x86‑64 code is translated by FEX‑Emu, halving translation load (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- MVK_CONFIG_* environment variables are now swept (cleared) for D3DMetal games run via FEX, preventing stale MoltenVK settings from interfering with window handling. (src: kcd2-eula-window-layer-nov12.md) - superseded 2026-11-20 by nvmac-fallout-nv-review-nov20.md

## Sources
- Main page: [[fex]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[fex]] [[kosmickrisp]] [[moltenvk]] [[notproton]] [[rosetta]]
