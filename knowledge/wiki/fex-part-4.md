---
type: tool
title: FEX-Emu on macOS: Part (4)
aliases: ["fex-part-4"]
tools: ["crossover", "d3dmetal", "dxmt", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["LOCAL-INDEX.md", "fex-lto-build-test-nov10.md"]
---
# FEX-Emu on macOS: Part (4)

## Current
- Voile/Obelisk enables EAC-protected Linux games on Mac via FEXCore translation, marking the first no-VM anti-cheat solution. (src: LOCAL-INDEX.md)
- Madeira fork fixes DXMT, ARM64EC, and xinput issues, improving stability and performance for iPhone and macOS games. (src: LOCAL-INDEX.md)
- NotProton/FEX avoids the Rosetta-specific Arxan anti-tamper stall that affects AoE IV (fixed on Rosetta via x87sidecar). (src: LOCAL-INDEX.md)
- Missing WINE_RESERVE segments in Wine 11/NotProton on macOS 27 cause child-process crashes and GPU faults that trigger infinite SIGSEGV loops. (src: LOCAL-INDEX.md)
- FEX fixes for D3DMetal UAV hangs, EAC faults, and black windows were validated; reserved UAV bugs are UTM-specific, not general. (src: LOCAL-INDEX.md)
- EAC on FEX has no fixes applied because CrossOver uses mixed prologues and no video tests have run. (src: LOCAL-INDEX.md)
- The commit in fex-darwin-forks.md fixes JIT protection and memory ordering, not POP/SMC crashes. (src: LOCAL-INDEX.md)
- Commit in FEXCore on Darwin (and Madeira) fixes JIT protection and memory ordering, but does not address POP/SMC crashes. (src: LOCAL-INDEX.md)
- A recent commit in the FEX‑Darwin fork fixes JIT protection and memory ordering issues, but does not address the POP/SMC double‑consume bug. (src: LOCAL-INDEX.md)
- LTO-enabled FEX builds cannot be tested on macOS because they require a Linux x86‑64 cross‑toolchain and no runtime change is observed. (src: fex-lto-build-test-nov10.md)
- The macOS FEX binary used by NotProton is a prebuilt binary packaged inside the CrossOver runner crossover‑27.0.0.41073‑fex; there is no source tree on the Mac. (src: fex-lto-build-test-nov10.md)
- Testing an LTO build would require a Linux x86‑64 build host and the Darwin FEX source, which are currently unavailable, so LTO remains a non‑candidate for macOS. (src: fex-lto-build-test-nov10.md)

## Superseded
- (none yet)

## Sources
- Parent: [[fex]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[notproton]] [[rosetta]]
