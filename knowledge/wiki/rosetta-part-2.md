---
type: tool
title: Rosetta 2 (x86_64 on Apple Silicon): Part (2)
aliases: ["rosetta-part-2"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/rosetta-x87-hwbreakpoints.md", "knowledge/rosetta-x87-opengl-batching.md", "core-keeper-save-fix.md", "escapp-wine-patches.md", "hadron-findings.md", "macos-wine-sync-and-rosetta-traps.md", "oct29-launcher-wave-cpuid-framegen.md", "positron-bridgeplay-presets.md", "rosetta-lane-cxcompatdb-gnutls.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "varco-vellblue-settings-compare.md", "wine-macos-rosetta-perf-fixes-fh2.md"]
---
# Rosetta 2 (x86_64 on Apple Silicon): Part (2)

## Current
- The athei/x87sidecar project provides a JIT that translates x87 to ARM64 and can be enabled via ROSETTA_X87_PATH (“Fixes: athei/x87sidecar (JIT x87 → ARM64, ROSETTA_X87_PATH, --probe; replaces winerosetta.dll);”). (src: knowledge/rosetta-x87-hwbreakpoints.md)
- Rosetta stays after end-of-support for "older unmaintained gaming titles". (src: knowledge/rosetta-x87-opengl-batching.md)
- x87 is the top perf killer for old 32-bit D3D9/GL games under Rosetta. (src: knowledge/rosetta-x87-opengl-batching.md)
- Compile own helper DLLs with -msse2 -mfpmath=sse. (src: knowledge/rosetta-x87-opengl-batching.md)
- Replacement opengl32.dll batching cuts WoW64 thunk cost. (src: knowledge/rosetta-x87-opengl-batching.md)
- CX26.3 OSS Wine runs protected 32-bit clients in wow64. (src: knowledge/rosetta-x87-opengl-batching.md)
- GTA V Enhanced fails with d3d12 adapter error, fix loads Wine's d3d12core.dll. (src: knowledge/rosetta-x87-opengl-batching.md)
- Mono/.NET GetLastError via Rosetta thread state can return 0 () instead of the real Win32 error (e.g., ERROR_FILE_NOT_FOUND), causing silent save failures in Unity games; check Player.log for  error text. "General pattern: Mono/.NET last-error (GetLastError) via Rosetta thread state can be wrong → silent save failures in Unity games; check Player.log for  error text." (src: core-keeper-save-fix.md)
- CX Preview 20261006 (27.0.0.41069, Wine 11.17, FEX) does not exhibit the Mono GetLastError bug; requires bottle graphics = DXVK (wined3d crashed on new character); unknown whether fix is Wine 11.17 or FEX; Rosetta-Preview bottle and NotProton untested. (src: core-keeper-save-fix.md)
- osync synchronization on M1 Max under Rosetta 2 is 9-23x faster than stock wineserver sync in synthetic tests. (src: escapp-wine-patches.md)
- Hadron provides an arm64‑only stack (no Rosetta) using Wine arm64 + FEX for Windows games on macOS 27.  (src: hadron-findings.md) (src: hadron-findings.md)
- Wine 11 vanilla on macOS lacks ntsync, falling back to wineserver for sync primitives; Hadron#148 measured 55% of game-thread time in server round trips, server sync ~11 us/op vs 0.5 us in-process, wineserver at 53% CPU. (src: macos-wine-sync-and-rosetta-traps.md)
- CrossOver provides WINEMSYNC=1 (Mach-semaphore based) avoiding the wineserver sync bottleneck; vanilla Wine 11 builds (Hadron, Brandy, Calimocho, Gcenx) do not have this. (src: macos-wine-sync-and-rosetta-traps.md)
- Rosetta trap cost measured at ~41 us per deliberate illegal-instruction exception (25 us kernel Mach exception + 16 us handler) vs few us native; Calimocho#10 observed ~12k exceptions/s in FH6 on M5 Max. (src: macos-wine-sync-and-rosetta-traps.md)
- Single process-wide Rosetta exception-server thread (com.apple.rosetta.exceptionserver, priority 31) services all traps; starves when threads exceed cores; boosting its priority did NOT fix FH6 hitches (~1.1 s period, 100-500 ms frames). (src: macos-wine-sync-and-rosetta-traps.md)
- Hypothesis for periodic Rosetta hitches: serial fault-heavy job from self-modifying-code faults; probe with XODUS_TRAPCOUNT=1 to count SIGILL/SEGV/BUS. (src: macos-wine-sync-and-rosetta-traps.md)
- CrossOver custom bottle folder via CX_BOTTLE_PATH; launchd kills wine children of short-lived launchers. (src: macos-wine-sync-and-rosetta-traps.md)
- Rosetta 2 has a 32-bit CPUID gap where NC Guard (AION 2) hangs at splash due to 32-bit CPUID/VM checks; aion2-wine-compat works around it by injecting compat_cpuid.dylib, a pattern applicable to other protectors doing 32-bit CPUID/VM checks under Rosetta. (src: oct29-launcher-wave-cpuid-framegen.md)
- Positron's per-game profile rule for DX12 titles is  meaning use Rosetta translation with D3DMetal backend and ROSETTA_ADVERTISE_AVX=1. (src: positron-bridgeplay-presets.md)
- Fallout 76 overflows its stack when run under FEX, so the workaround is to pin CrossOver 26.3 which uses Rosetta instead. (src: positron-bridgeplay-presets.md)
- In NotProton's Rosetta flavour,  fails to load due to missing rpath libraries. "warn:module:start_main_thread error loading cxcompatdb.so ... Library not loaded: @rpath/libgnutls.30.dylib" (src: rosetta-lane-cxcompatdb-gnutls.md)
- Without , D3DMetal is not active, causing D3D12 games to fail device checks. "Without it, D3D12 games get Wine's vkd3d->MoltenVK and fail device checks" (src: rosetta-lane-cxcompatdb-gnutls.md)
- This loading failure is likely responsible for Dragon's Dogma 2's  error. "probably DD2's " (src: rosetta-lane-cxcompatdb-gnutls.md)
- Rosetta general support ends macOS 28 (fall 2027); gaming subset stays. (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- Under Rosetta, MSVC CRT functions like wcsstr use PCMPISTRI (SSE4.2) which is very slow translated; patching the CRT CPU check to SSE2‑only raises FPS from ~4 to ~30. (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- DLLs lacking NX_COMPAT cause Wine to mark all process memory executable, slowing Rosetta; CX’s bundled DXVK DLLs lack NX_COMPAT while DXMT includes it. (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- Enabling MTL_DEBUG_LAYER=1 avoids the D3DMetal 3.0 startup race (e.g., Planet Coaster 2 fast‑fail 0xC0000409) with only ~7 % performance cost. (src: runeon-cellar-rosetta-slowpaths-oct31.md)
- Varco sets  to suppress Mono/Gecko prompts. "WINEDLLOVERRIDES=mscoree,mshtml= (no Mono/Gecko prompts)" (src: varco-vellblue-settings-compare.md)
- Varco spoofs an RTX 3080 via  and `D3DM_DEVICE_ID=0x2206` for MetalFX. "spoof RTX 3080 (D3DM_VENDOR_ID=0x10de D3DM_DEVICE_ID=0x2206 D3DM_DEVICE_DESCRIPTION)" (src: varco-vellblue-settings-compare.md)
- Varco uses  to suppress Mono/Gecko prompts. "WINEDLLOVERRIDES=mscoree,mshtml= (no Mono/Gecko prompts)" (src: varco-vellblue-settings-compare.md)
- Under Rosetta, NtFlushProcessWriteBuffers can deadlock when multiple threads call it simultaneously; serializing calls or using an mprotect trick reduces call latency from ~1.8 ms to ~17 µs. (src: wine-macos-rosetta-perf-fixes-fh2.md)
- Wine's default thread priority under Rosetta maps to Mach priority 26, while native apps run at 31; raising worker threads to Mach 31 cuts late frames >30 ms from 230/min to 145/min. (src: wine-macos-rosetta-perf-fixes-fh2.md)
- VirtualAlloc2 calls scanning the 4 GB–1 TB address range under Rosetta incur 40–170 ms latency per call due to many failures; requesting a high address reduces latency to 0–34 ms. (src: wine-macos-rosetta-perf-fixes-fh2.md)

## Superseded
- (none yet)

## Sources
- Parent: [[rosetta]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[notproton]] [[rosetta]]
