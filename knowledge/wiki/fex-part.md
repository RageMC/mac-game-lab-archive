---
type: tool
title: FEX-Emu on macOS: Part
aliases: ["fex-part"]
tools: ["d3dmetal", "dxmt", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/shadespire-1022310.md", "witcher3-lab-292030.md", "knowledge/arm64ec-macos-wine-bugs-oct2026.md", "knowledge/fex-darwin-forks.md", "wine-build-lessons-cave-sogen-oct30.md", "knowledge/fex-wow64-darwin-low4gb-sogen.md", "LOCAL-INDEX.md", "knowledge/fex-aot-codemaps-winpad.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/oct29-late-macgamefix-fex-pagesize.md", "knowledge/eac-on-mac-via-fex-vm.md"]
---
# FEX-Emu on macOS: Part

## Current
- D3DMetal does not work on the native FEX runner because the NotProton script strips the backend env var on aarch64-unix. (src: knowledge/shadespire-1022310.md)
- Switching between FEX and Rosetta runners requires matching the prefix ntdll architecture (aa64 vs 8664), otherwise NotProton triggers a rebuild alert. ("Switching FEX<->Rosetta: the prefix ntdll arch (aa64 vs 8664) must match or NotProton pops a "rebuild the prefix (src: knowledge/shadespire-1022310.md)
- Unattended prefix switching requires moving the old prefix aside to a non-recovery-triggering name so the runner can build a fresh one. (src: knowledge/shadespire-1022310.md)
- Using a fresh x86_64 prefix with NotProton‑FEX Rosetta 41073 + D3DMetal works after the cxcompatdb fix, rendering at 56 fps. (src: witcher3-lab-292030.md)
- Environment variables like `CX_GRAPHICS_BACKEND` must be passed via Steam launch options, as `launchctl setenv` does not reach the game. (src: knowledge/shadespire-1022310.md)
- Without a graphics backend override, FEX 41073 defaults to wined3d/Vulkan and crashes Unity with a D3D11 device creation error. ("With NO CX_GRAPHICS_BACKEND set the runner falls to wined3d/Vulkan and Unity fails: "d3d11: failed to create device and context (80004005) (src: knowledge/shadespire-1022310.md)
- ARM64EC Wine on macOS has six UNCONFIRMED bugs (60568–60573) filed 2026-10-24 affecting ARM64EC modules, command streams, and ntdll memory/feature detection. (src: knowledge/arm64ec-macos-wine-bugs-oct2026.md)
- Bug 60569 causes wined3d command-stream queue head/tail to use plain loads, leading to crashes in wined3d_cs_exec_unmap (NULL+0xc8) on ARM64. (src: knowledge/arm64ec-macos-wine-bugs-oct2026.md)
- Bug 60571 causes 16K host page guard-page faults in the lowest host page of thread stacks to be treated as stack overflows rather than EXCEPTION_GUARD_PAGE. (src: knowledge/arm64ec-macos-wine-bugs-oct2026.md)
- Bug 60572 causes MEM_DECOMMIT of 4K pages sharing a host page with committed ones to keep stale data, causing FEX translation cache stale entries and random JIT/Java failures. (src: knowledge/arm64ec-macos-wine-bugs-oct2026.md)
- Bug 60573 stubs get_core_id_regs_arm64() on macOS, making FEX see ARMv8.0 (no LSE/RCPC, no SSE4.2/AES/AVX2); however, the athei tree already implements this via sysctl hw.optional.arm.FEAT_*. (src: knowledge/arm64ec-macos-wine-bugs-oct2026.md)
- The fork’s code is AI‑assisted and **rejected by FEX‑Emu**, but it is released under the MIT licence. (src: knowledge/fex-darwin-forks.md)
- **Xcode 27** changed the Metal compiler signature for `__metal_atomic_fetch_add_explicit`; the fix is to use `atomic_fetch_add_explicit` to match DXMT. (src: knowledge/fex-darwin-forks.md)
- Wine modules built with Intel Homebrew retain an **LC_RPATH** to `/usr/local/lib`, causing a stale `libgnutls` to break TLS (e.g., Battle.net error BLZBNTBTS0000004A). (src: knowledge/fex-darwin-forks.md)
- FEX on Darwin cannot map the low 4GB (__PAGEZERO), so 32-bit/WoW64 guests need a separate host window with FEX rebasing guest addrs <4GB; same idea needed for 32-bit games under FEX on macOS (CX27/NotProton FEX path). (src: wine-build-lessons-cave-sogen-oct30.md)
- Fixed host claim lost race issue in #1683 (merged 2026-10-30) (src: knowledge/fex-wow64-darwin-low4gb-sogen.md)
- sogen's WoW64 fixes do not apply to NotProton due to architectural differences; NotProton remains untested with sogen. (src: LOCAL-INDEX.md)
- Test for 32-bit FEX on Darwin is pending (src: knowledge/fex-wow64-darwin-low4gb-sogen.md)
- FEX uses a standalone Windows user-mode emulator (src: knowledge/fex-wow64-darwin-low4gb-sogen.md)
- Darwin __PAGEZERO makes low 4GB unmappable at own host address (src: knowledge/fex-wow64-darwin-low4gb-sogen.md)
- WinPad PR #97 adds offline pre‑compilation to eliminate JIT warm‑up cost. (src: knowledge/fex-aot-codemaps-winpad.md)
- This technique could let FEX‑under‑Wine on macOS skip JIT‑induced stutter, but it has not been verified for macOS. (src: knowledge/fex-aot-codemaps-winpad.md)
- It is currently unknown whether macOS builds of NotProton/FEX expose a code‑cache option; the relevant setting would be under the `FEX_...CACHE` variables. (src: knowledge/fex-aot-codemaps-winpad.md)
- FEX on macOS exhibits a POP double-consume bug on SMC-tracked pages. (src: knowledge/fex-darwin-double-pop-smc.md)
- This bug affects Themida-packed DLLs causing initialization failures. (src: knowledge/fex-darwin-double-pop-smc.md)
- A local fix exists but is not upstream-ready. (src: knowledge/fex-darwin-double-pop-smc.md)
- NotProton 1.2.1's FEX implementation has been confirmed to have the same bug. (src: knowledge/fex-darwin-double-pop-smc.md)
- To reproduce the bug, a synthetic test was created and run within NotProton, confirming the double-consume issue. (src: knowledge/fex-darwin-double-pop-smc.md)
- Running the test requires specific setup including using the correctly signed loader and setting environment variables. (src: knowledge/fex-darwin-double-pop-smc.md)
- D3DMetal 3 vtable hooks fail silently causing T-pose characters because "D3DMetal 3 keeps D3D12 vtables in memory Wine doesn't manage, so VirtualProtect-based vtable hooks fail silently" (PR#29, Spider-Man 2, CX26.3). (src: knowledge/oct29-late-macgamefix-fex-pagesize.md)
- The fix for D3DMetal 3 is to use a "private copy of device vtable (128 slots + 2 words before)" to handle non-writable vtables. (src: knowledge/oct29-late-macgamefix-fex-pagesize.md)
- D3DMetal 4 vtables are "writable -> normal hook path" but this is currently "(untested)". (src: knowledge/oct29-late-macgamefix-fex-pagesize.md)
- FEX self-modifying-code tracking requires host "16K page size" on M-series chips to prevent stale translations running old code, relevant for "Wine x86 games with SMC/packers" (hadron PR#94). (src: knowledge/oct29-late-macgamefix-fex-pagesize.md)
- Bloody Spell on M1 with d3dmetal requires "Microsoft core fonts installed in bottle" to fix title-screen fonts (highball-db#316). (src: knowledge/oct29-late-macgamefix-fex-pagesize.md)
- MoltenVK has "WIP ray tracing via Metal, env-gated" (PR#2771). (src: knowledge/oct29-late-macgamefix-fex-pagesize.md)
- "StonkGuy/eac-arm64-emulation-poc: 50+ FEX patches (tag eac-2610.3 in StonkGuy/FEX) fix this" ("StonkGuy/eac-arm64-emulation-poc: 50+ FEX patches (tag eac-2610.3 in StonkGuy/FEX) fix this; tests in eac-tests/. Only VRChat (EAC 301 "loaded in-game (src: knowledge/eac-on-mac-via-fex-vm.md)

## Superseded
- (none yet)

## Sources
- Parent: [[fex]]
Related: [[d3dmetal]] [[dxmt]] [[moltenvk]] [[notproton]] [[rosetta]]
