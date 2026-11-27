---
type: tool
title: "Archive 2 of rosetta (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "rosetta"]
games: []
status: partial
updated: 2026-11-25
sources: ["inbox/SPEEDUP-VERIFIED.md", "nvmac-x87sidecar-metalfx-nov20.md", "x87sidecar-rosetta-test-nov20.md", "INDEX.md", "x87sidecar-32bit-profile-nov20.md", "mac-wine-new-projects-nov20.md", "rosetta-timeline-cx-arm64-nov20.md", "knowledge/wiki/rosetta-archive-2.md"]
---
# "Archive 2 of rosetta (superseded and overflow)"

## Current
- The rosetta2_avx_dive project reports a ~30% performance uplift on the AVX2 code path when running under Rosetta 2. (src: inbox/SPEEDUP-VERIFIED.md)
- d9mt supplies a native Direct3D 9‑to‑Metal translation layer that bypasses Wine’s D3D‑to‑Vulkan path, delivering 50‑90 fps on an M1 Max for draw‑call‑heavy titles. (src: inbox/SPEEDUP-VERIFIED.md)
- x87sidecar can be injected without rebuilding Wine by replacing wine64 with a wrapper that launches listed executables under ; x87-handshake.dylib supplies the task port before Wine starts, requiring no root or SIP changes. "x87sidecar hooks Rosetta's translator (athei/x87sidecar), injected without rebuilding Wine: wine64 replaced by wrapper that launches listed exes under ; x87-handshake.dylib gives task port before Wine starts, no root/SIP change." (src: nvmac-x87sidecar-metalfx-nov20.md)
- Enabling DEP at process load via NtSetInformationProcess under Rosetta reduces initial translation delay from minutes to about 40 seconds. (src: nvmac-x87sidecar-metalfx-nov20.md)
- Apple plans to scale Rosetta back after macOS 27; the x87sidecar hook may break. (src: nvmac-x87sidecar-metalfx-nov20.md)
- ROSETTA_DISABLE_AOT=1, X87_SMC_SPLIT=0, NX_COMPAT flag, and DEP-on-load via NtSetInformationProcess have no effect on the 32-bit x87sidecar miss under this runner. (src: x87sidecar-rosetta-test-nov20.md)
- nvmac's DEP-on-load fixes DXVK page-fault stalls caused by exe without NX_COMPAT creating RWX maps that trigger Rosetta's exception server; this is a separate fix from x87 acceleration. (src: x87sidecar-rosetta-test-nov20.md)
- The 32-bit x87sidecar miss may stem from CodeWeavers' wow64cpu/LDT setup in this runner differing from athei's cx-patched wine-build where FFXI showed 11 -> 38-51 fps. (src: x87sidecar-rosetta-test-nov20.md)
- x87sidecar Rosetta hook, DEP trap, DLSS→MetalFX layer  (src: INDEX.md) (src: INDEX.md)
- <x87sidecar 32-bit hot block never reaches the hook under Rosetta>  (src: x87sidecar-32bit-profile-nov20.md) (src: x87sidecar-32bit-profile-nov20.md)
- AArchX can be selected per bottle as an experimental Rosetta 2 replacement, allowing per‑bottle translation path testing. (src: inbox/SPEEDUP-VERIFIED.md)
- Wine built for ARM64EC runs natively on Apple Silicon, so only the game's x86‑64 code is translated via FEX‑Emu, halving translation load. (src: inbox/SPEEDUP-VERIFIED.md)
- wine-cx-mac runs under Rosetta, using a CrossOver LGPL build with bundled DXMT and Apple‑provided D3DMetal. (src: mac-wine-new-projects-nov20.md)
- macOS 27 (autumn 2026) is the final macOS release with full Rosetta support for general use. (src: rosetta-timeline-cx-arm64-nov20.md)
- macOS 28 (≈autumn 2027) will retain only a limited Rosetta subset for older, unmaintained games. (src: rosetta-timeline-cx-arm64-nov20.md)
- CodeWeavers CrossOver Preview ships a universal build that uses native ARM64 Wine via FEX (requires macOS 26.5+) and falls back to Intel Wine + Rosetta. (src: rosetta-timeline-cx-arm64-nov20.md)
- CrossOver 27 will drop support for Intel Macs and 32‑bit bottles. (src: rosetta-timeline-cx-arm64-nov20.md)
- The claim that CrossOver 27.0 integrates FEX is currently unconfirmed, originating from a forum post. (src: rosetta-timeline-cx-arm64-nov20.md)
- Setting ROSETTA_ADVERTISE_AVX=1 (unset, never 0) enables AVX under Rosetta 2; CrossOver sets it by default; Rosetta treats any value as "on" (src: inbox/SPEEDUP-VERIFIED.md)
- FFX/X-2 fails to launch when ROSETTA_X87_PATH points to the bundled runtime_loader on M3 macOS 15; removing or correctly setting this variable restores launch. (src: inbox/SPEEDUP-VERIFIED.md)
- Fallout requires patching the main executable's non-self-modifying decoder to fix audio, stuttering, and slowdown under Rosetta 2; x87sidecar integration via ROSETTA_X87_PATH may improve performance if correctly integrated. (src: inbox/SPEEDUP-VERIFIED.md)
- ROSETTA_X87_LOG_RUN_BREAKS=1 and ROSETTA_X87_LOG_IR_DECLINES=1 log why Rosetta JIT runs terminate, identifying instruction sequences that defeat run fusion (e.g., Denuvo-virtualized code causing constant re-translation) (src: inbox/SPEEDUP-VERIFIED.md)
- docker-macos-comparison benchmark suite (15 tests, 3 iterations, JSON output, stddev) quantifies Rosetta 2 slowdown per workload class: CPU-bound 1.3-2.5x, syscall-heavy 2-3x, I/O 1.1-1.5x (src: inbox/SPEEDUP-VERIFIED.md)
- winerosetta.dll (x87 instruction emulation shim) works around Rosetta 2's lack of x87 precision/handlers for 32-bit games under Wine/CrossOver (WoW 1.12/2.4.3/3.3.5a) as a drop-in DLL override with no recompile (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-20 20:08 (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 is required for x86_64 Wine applications to run on Apple Silicon, and can be installed via . "Make sure that rosetta is installed by entering:  Now your Mac is able to execute x86_64 code." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Native ARM64 Wine combined with FEX and DXMT allows running Windows games on M1 Max without Rosetta or Intel-only Mac dependencies.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- wine-macos-native provides experimental native arm64 Wine on Apple Silicon using FEX‑Emu ARM64EC for x86‑64→ARM64 translation, eliminating Rosetta 2 dependency and future‑proofing against Rosetta 2 deprecation. (src: inbox/SPEEDUP-VERIFIED.md)
- NFSU2Recomp uses static x86→ARM64 recompilation plus D3D9→Metal translation to eliminate Rosetta 2 and Wine overhead entirely, achieving 119 fps on M1 Pro versus 10–15 fps under Wine. (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[rosetta-archive-2]] (src: knowledge/wiki/rosetta-archive-2.md)
- Rosetta 2 + binfmt_misc for x86_64 translation on Apple Silicon runs 3–5× faster than QEMU emulation, leveraging Apple Silicon’s hardware TSO memory model.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Sikarugir (Wineskin successor) provides a free Wine wrapper with D3DMetal/DXVK/DXMT backend toggles, supporting both Intel and Apple Silicon via Rosetta 2.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Setting ROSETTA_ADVERTISE_AVX=1 in the Wine wrapper allows AVX-requiring games to launch under Rosetta 2 on M1 Max instead of refusing to start.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-20 by inbox/SPEEDUP-VERIFIED.md
- Rosetta-based execution introduces unnecessary overhead and can interfere with precise timing; native ARM64 builds should always be prioritised on Apple Silicon regardless of chip generation.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-21 by inbox/SPEEDUP-VERIFIED.md
- Many modern Windows games need AVX; Rosetta 2 only exposes AVX when ROSETTA_ADVERTISE_AVX=1 is set, otherwise they may hang at launch (e.g., Diablo II: Resurrected). (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-22 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[rosetta]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[rosetta]]
