---
type: tool
title: "Archive 1 of fex (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "fex-part", "metalsharp", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-17
sources: ["knowledge/fex-wow64-darwin-low4gb-sogen.md", "knowledge/oct29-late-macgamefix-fex-pagesize.md", "knowledge/shadespire-1022310.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/wine-builds-kosmickrisp.md", "knowledge/arm64ec-macos-wine-bugs-oct2026.md", "knowledge/eac-on-mac-via-fex-vm.md", "knowledge/fex-aot-codemaps-winpad.md", "knowledge/fex-darwin-forks.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "endfield-hadron-steamwine-oct29.md", "madeira-ios-dxmt-fixes.md", "oct29-winemac-surface-metalsharp.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "wine-build-lessons-cave-sogen-oct30.md", "witcher3-gggmac-metalfx.md", "witcher3-lab-292030.md", "lab/1022310/APPROACHES.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SWARM-SELF.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/APPROACHES.md", "fex-lto-build-test-nov10.md", "lab/1771300/SWARM.md", "kcd2-eula-window-layer-nov12.md", "lab/2322010/SWARM.md", "nx-compat-large-address-aware-nov17.md", "macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md", "INDEX.md", "fex-smc-battlenet-hadron-nov17b.md", "gamemode-hardlink-qpc-fex-mullion-nov17c.md", "bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md", "bfme2-fex-match-check-nov17.md", "qpc-fex-32bit-check-nov17.md"]
---
# "Archive 1 of fex (superseded and overflow)"

## Current
- Apple Silicon implements a hardware TSO mode toggle that lets x86 loads/stores behave like x86, eliminating most x86-emulation overhead; enabling TSO mode is the single biggest x86-on-ARM speedup for FEX on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- FEX bug 6135 – guest write to a reserved uncommitted page retries forever when DEP is disabled . (src: nx-compat-large-address-aware-nov17.md)
- The environment variable WINE_DISABLE_NX_COMPAT exists only in athei/wine‑build patched ntdll; a Gcenx Wine 11.x build once exposed it as WINE_NX_COMPAT but it was later removed . (src: nx-compat-large-address-aware-nov17.md)
- macOS 26 prefix initialization (wineboot) hangs under both FEX and Rosetta; a workaround is to disable winemac.drv via WINEDLLOVERRIDES winemac.drv=d until the prefix creates .update‑timestamp. (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- Building a self‑contained x86_64 Wine.app on macOS 27 requires explicit --build/--host flags because arch -x86_64 does not propagate to configure children. arch -x86_64` doesn't propagate to configure children on macOS 27 -> pass --build/--host." (src: macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md)
- FEX SMC/code-page pitfalls, Battle.net arm64 flags, hadron cursor DPI, mtld3d fullscreen (2026-11-17b) (src: INDEX.md)
- Game Mode hard-link cause, FEX QPC=0, Mullion DXR/DLSS (2026-11-17) (src: INDEX.md)
- Under FEX, a store to the page of code being executed makes the emulator re-run part of a block; SAGE-Unlocked (BFME II) saw game logic run 3x too fast (15 vs 5 ticks/s) because per-frame stub variables lived on the executing code page; fix = put variables on a separate RW page. (src: fex-smc-battlenet-hadron-nov17b.md)
- WriteProcessMemory with only VM_WRITE|VM_OPERATION|QUERY rights (no PROCESS_ALL_ACCESS) left the target's FEX running stale code; fixed in athei/wine arm64-patched (), smoke test cross_process_smc; matters for injectors/overlays/DRM-free mod loaders on FEX path. "WriteProcessMemory with only VM_WRITE|VM_OPERATION|QUERY rights (no PROCESS_ALL_ACCESS) left the target's FEX running stale code; fixed in athei/wine arm64-patched (), smoke test cross_process_smc. Matters for injectors/overlays/DRM-free mod loaders on FEX path." (src: fex-smc-battlenet-hadron-nov17b.md)
- On arm64 Wine built with FEX, 32-bit (i386) processes return 0 from QueryPerformanceCounter and NtQueryPerformanceCounter while GetTickCount, QueryPerformanceFrequency (10 MHz), and rdtsc work correctly; x86_64/Rosetta builds are unaffected.  (src: https://github.com/metalsharp/MetalSharp-Wine/issues/32) (src: gamemode-hardlink-qpc-fex-mullion-nov17c.md)
- FEX QPC=0 setting documented for macOS (2026-11-17) (src: INDEX.md)
- d3d9 proxy keeps desktop mode (letterbox) so no display mode change. (src: bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md)
- SAGE Unlocked ran 3× too fast under FEX (timing) – patched. (src: bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md)
- Replacing D3DX filter cuts mip‑map generation from 32 ms to 0.13 ms per tile, removing scroll freezes. (src: bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md)
- heapkeep keeps reserved heap ranges accessible; noglcheck adds +12 % performance, fixing freezes in long matches. (src: bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md)
- Notebookcheck/Andrew Tsai benchmark shows M1 Max 32c native Cyberpunk 2077 High 1080p 60‑90 fps indoors, >40 fps open world. (src: bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md)
- QPC=0 in 32-bit FEX check (Nov 17) status is linked to MetalSharp #32 fixes, though lab reproduction was inconclusive. (src: INDEX.md)
- NotProton FEX runner tested with CrossOver 27 preview build 41073 on M1 Max and M5 macOS 27. (src: bfme2-fex-match-check-nov17.md)
- heapkeep d3d9.dll proxy keeps reserved heap ranges accessible, preventing crashes from writes into uncommitted heap pages under FEX. letterbox/d3d9.dll`; keeps reserved heap ranges accessible so writes into uncommitted heap land in unused memory instead of looping under FEX." (src: bfme2-fex-match-check-nov17.md)
- The heap-range check (write into uncommitted heap page crashing under FEX) can be used as a diagnostic for any 32‑bit FEX game with long‑session freezes. (src: bfme2-fex-match-check-nov17.md)
- 32-bit FEX processes can return QueryPerformanceCounter = 0 due to a Wine write‑protect fault and missing fault‑resume handling. (src: qpc-fex-32bit-check-nov17.md)
- The issue is fixed by Wine PR #53 and FEX PR #52, merged in upstream PR #55. (src: qpc-fex-32bit-check-nov17.md)
- Current NotProton FEX runner (CrossOver 27.0.0.41073‑fex) still shows the QPC=0 bug because releases v6.5 and v7.0 lack the fixes. (src: qpc-fex-32bit-check-nov17.md)
- A reproducible script tools/qpc-repro.py has been added to the lab overlay to detect this bug. (src: qpc-fex-32bit-check-nov17.md)
- [[fex-part]] - Part
- [[fex-part-2]] - Part (2)
- [[fex-part-3]] - Part (3)
- [[fex-part-4]] - Part (4)
- Voile/Obelisk enables EAC Linux games on Mac via FEXCore translation, marking the first no-VM anti-cheat solution. (src: LOCAL-INDEX.md)
- FEX AOT code maps precompile x86 blocks to avoid JIT costs; key finding: this could eliminate stutter in FEX-under-Wine games on Mac. (src: LOCAL-INDEX.md)
- Covers FEXCore on Darwin and Madeira; key finding: the commit fixes JIT protection and memory ordering, not POP/SMC crashes. (src: LOCAL-INDEX.md)
- AoE IV pack fixes Arxan anti-tamper stalls via x87sidecar; NotProton/FEX avoids this Rosetta-specific issue. (src: LOCAL-INDEX.md)
- Enabling FEX's experimental code cache reduces emulation overhead and minimizes in‑game stuttering, improving frame rates for x86 games on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Building FEX with LTO enabled (‑DENABLE_LTO=True) produces tighter binaries, decreasing launch time and CPU usage. (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling LTO in a release build improves performance. (src: inbox/SPEEDUP-VERIFIED.md)
- FEX is designed for ARM64 Linux devices, not macOS directly, and functions similarly to qemu-user and box64. (src: inbox/SPEEDUP-VERIFIED.md)
- FEX can be tuned on macOS with a TOML config (e.g., MaxBlockInst = 200, EnableTSO = true) and the environment variable FEX_JIT=off to improve compatibility.  "FEX_JIT=off" (src: lab/1771300/SWARM.md)
- Setting FEX_DEBUG=1 enables verbose logging for diagnosing FEX‑Emu issues on macOS. (src: lab/1771300/SWARM.md)
- WoW64 fixes in FEX on macOS low memory; NotProton remains untested due to architectural differences. (src: LOCAL-INDEX.md)

## Superseded
- FEX 32-bit (WoW64) on Darwin now backs guest low 4GB with a separate host window (src: knowledge/fex-wow64-darwin-low4gb-sogen.md) - superseded 2026-11-08 by wine-build-lessons-cave-sogen-oct30.md
- Fresh-prefix Rosetta+DXMT runs currently fail to load DXMT, falling back to wined3d/Vulkan with a device creation error. ("Every run since 17:29 (FEX 172946/174325, Rosetta 175048/175750/180436/181902) fails: Player.log "d3d11: failed to create device and context (80004005)", wine log "Using the Vulkan renderer for d3d10/11 (src: knowledge/shadespire-1022310.md) - superseded 2026-11-08 by witcher3-lab-292030.md
- sogen does not apply to NotProton (src: knowledge/fex-wow64-darwin-low4gb-sogen.md) - superseded 2026-11-09 by LOCAL-INDEX.md
- FEX tuning on macOS adds threaddb Enable = true to TOML config alongside MaxBlockInst = 200 and EnableTSO = true; launch with FEX_CONFIG=~/fex_kc2.toml notproton-fex-41073 steam.  (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md) - superseded 2026-11-12 by lab/1771300/SWARM.md
- FEX‑Emu on macOS targets Linux x86_64→ARM; Windows PE execution is experimental. (src: lab/1771300/SWARM.md) - superseded 2026-11-13 by inbox/SPEEDUP-VERIFIED.md

## Sources
Related: [[crossover]] [[d3dmetal]] [[fex-part]] [[metalsharp]] [[mullion]] [[notproton]] [[rosetta]]
