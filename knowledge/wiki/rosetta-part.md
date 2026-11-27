---
type: tool
title: Rosetta 2 (x86_64 on Apple Silicon): Part
aliases: ["rosetta-part"]
tools: ["crossover", "dxmt", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/rosetta-bound-finals-and-pacing-oct31.md", "knowledge/rosetta-macos27-game-subset.md", "knowledge/satoru-packs-aoe4-rosetta-anticheat.md", "knowledge/macos28-rosetta-arm64-wine.md", "knowledge/ffxi-32bit-rosetta-x87-notes.md", "knowledge/arc-raiders-finals-zzoko.md", "knowledge/rosetta-x87-hwbreakpoints.md"]
---
# Rosetta 2 (x86_64 on Apple Silicon): Part

## Current
- Rosetta 2 has a rendered fps ceiling of ~34. (src: knowledge/rosetta-bound-finals-and-pacing-oct31.md)
- The GPU is only busy for 10-11 ms of 26-31 ms. (src: knowledge/rosetta-bound-finals-and-pacing-oct31.md)
- The Rosetta exception server is pegged at 100%. (src: knowledge/rosetta-bound-finals-and-pacing-oct31.md)
- For UE5/anticheat games under Rosetta, checking Metal HUD GPU ms vs frame ms is recommended. (src: knowledge/rosetta-bound-finals-and-pacing-oct31.md)
- The DXMT backend does not work with wined3d. (src: knowledge/rosetta-bound-finals-and-pacing-oct31.md)
- FEX is considered as an alternative to Rosetta. (src: knowledge/rosetta-bound-finals-and-pacing-oct31.md)
- Rosetta will be partially supported in macOS 27 for "a subset of Rosetta functionality for older unmaintained gaming titles that rely on Intel-based frameworks". (src: knowledge/rosetta-macos27-game-subset.md)
- The `ROSETTA_ADVERTISE_AVX=1` environment variable makes Rosetta report AVX/AVX2/F16C/BMI in CPUID. (src: knowledge/rosetta-macos27-game-subset.md)
- CrossOver 27's `bin/wine` perl wrapper already sets `ROSETTA_ADVERTISE_AVX=1` by default under Rosetta. (src: knowledge/rosetta-macos27-game-subset.md)
- Enabling `game-test-tool` previews legacy Intel-based games mode but disables general Rosetta support. (src: knowledge/rosetta-macos27-game-subset.md)
- Whether Wine/CrossOver is covered under the new Rosetta policy remains an open question; relevant because CX 26 stable still ships x86 Wine via Rosetta. (src: knowledge/rosetta-macos27-game-subset.md)
- The exact coverage of Rosetta in macOS 28 is unclear, with sources disagreeing on the removal date. (src: knowledge/rosetta-macos27-game-subset.md)
- Rosetta 2 exception-server traps can be reduced with Marc Ibrahim's Wine patch. (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- The `x87sidecar` tool can verify Rosetta compatibility. (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- FEX JIT can avoid lock op faults on ARM. (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- Rosetta 2 translation can be improved with a fixed cache for generated code fragments. (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- The Rosetta in-process #UD patch may not apply to CX27 Wine used by NotProton/CX Preview. (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- macOS 28 (2027) removes most Rosetta 2 support, keeping only "certain older, unmaintained games". (src: knowledge/macos28-rosetta-arm64-wine.md)
- CodeWeavers CrossOver 27 (CX27) is an Apple silicon only, macOS Sonoma+ build that runs Intel apps without Rosetta. (src: knowledge/macos28-rosetta-arm64-wine.md)
- Upstream Wine arm64 on macOS is blocked by Apple allowing mapping USER_SHARED_DATA at 0x7ffe0000 and preserving x18. (src: knowledge/macos28-rosetta-arm64-wine.md)
- Highball engine-arm64-wine-11.18 works only via Highball's signed loader and has no DXMT support. (src: knowledge/macos28-rosetta-arm64-wine.md)
- Bridgeplay proposal uses athei's forks for arm64 patches but requires Apple cross-architecture entitlement for 4K pages + hardware TSO. (src: knowledge/macos28-rosetta-arm64-wine.md)
- The `WINE_DISABLE_NX_COMPAT=1` environment variable does not work in CrossOver Preview 20261015 because the string is absent from ntdll. (src: knowledge/ffxi-32bit-rosetta-x87-notes.md)
- Disabling no-execute protection under Rosetta causes ~90,000 page faults/s leading to stutter and freezes on macOS 27.0.1, but is fixed in launcher 3.10. (src: knowledge/ffxi-32bit-rosetta-x87-notes.md)
- Stock Rosetta 4.26 on macOS 27 severely bottlenecks x87 floating-point performance, dropping 32-bit games like FFXI to 11 fps versus 38–51 fps with x87sidecar. (src: knowledge/ffxi-32bit-rosetta-x87-notes.md)
- Stock Wine hangs or crashes most 32-bit D3D games under Rosetta 2, but CrossOver/PortKit includes a workaround that detects Rosetta via "VirtualApple" and uses a longer far-call thunk ("stock Wine hangs/crashes most 32-bit D3D games on Apple Silicon (Rosetta 2). PortKit ships CodeWeavers' fix `WinePatches/wow64cpu-rosetta2-workaround.patch` ... detects Rosetta via NtQuerySystemInformation(SystemProcessorBrandString) containing "VirtualApple", then uses a longer far-call thunk"). (src: knowledge/ffxi-32bit-rosetta-x87-notes.md)
- Synthetic allocation tests under Rosetta show no page fault storm or performance difference when toggling NX flags, suggesting the fault issue may be game-specific. (src: knowledge/ffxi-32bit-rosetta-x87-notes.md)
- Rosetta 2 currently uses ABI version 0x16f0200000000 for x86_64 translation, and execution blocks if the ABI changes. (src: knowledge/arc-raiders-finals-zzoko.md)
- An x87 JIT correction shim is required to fix CPU instruction translation, preserving x86 NT flag semantics and detaching before Windows code runs. (src: knowledge/arc-raiders-finals-zzoko.md)
- Executable memory mappings must be explicitly registered with Rosetta to bypass translation restrictions, controlled via an environment variable. (src: knowledge/arc-raiders-finals-zzoko.md)
- Older Mac chips face a specific Rosetta offset pinning issue that must be resolved for compatibility. (src: knowledge/arc-raiders-finals-zzoko.md)
- Rosetta runtime compatibility can be verified read-only by inspecting the host runtime libraries. (src: knowledge/arc-raiders-finals-zzoko.md)
- The ROSETTA_X87_PATH Wine integration is deprecated, while ROSETTA_X87_DISABLE_SIP remains a usable flag for macOS 15+. (src: knowledge/arc-raiders-finals-zzoko.md)
- As of macOS 27.2 (Darwin 27.2) on an M1 Max, the x87sidecar probe reports full support for the current Rosetta runtime (“`--probe` on M1 Max / macOS 27 (Darwin 27.2): **supported**”). (src: knowledge/rosetta-x87-hwbreakpoints.md)
- The Timewalker compatibility test fails because the Rosetta UUID does not match the expected build, making Timewalker unusable; sidecar is the viable solution (“Rosetta UUID does not match build 367.8”; “sidecar is the viable one on 27.2”). (src: knowledge/rosetta-x87-hwbreakpoints.md)
- Rosetta still lacks or mis‑emulates several x87 opcodes and hardware breakpoints, causing crashes or severe slow‑downs in old 32‑bit games (“Rosetta lacks/mis-emulates: ARPL, DC D8 and ~9 undocumented x87 opcodes … x86 debug registers (hardware breakpoints → Plutonium/anti-debug hang); x87 is slow software path (Miles MP3 decode 65 s; WoW 20 fps)”). (src: knowledge/rosetta-x87-hwbreakpoints.md)

## Superseded
- (none yet)

## Sources
- Parent: [[rosetta]]
Related: [[anti-cheat]] [[crossover]] [[dxmt]] [[notproton]] [[rosetta]]
