---
type: tool
title: "Archive 3 of fex (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "fex", "kosmickrisp", "moltenvk", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-25
sources: ["inbox/SPEEDUP-VERIFIED.md", "https://discussions.unity.com/t/apple-rosetta-deprecation-and-your-mac-intel-based-games-what-to-do-and-when/1724774", "rosetta-timeline-cx-arm64-nov20.md", "https://www.codeweavers.com/blog/mjohnson/2026/07/31/crossover-preview-the-right-to-bear-arm64-on-mac", "https://www.codeweavers.com/blog/mjohnson/2026/06/11/whats-in-and-whats-out-for-crossover-27", "mavrik-deadlock-mac-nov20.md", "project-6.md", "maclauncher-kosmickrisp-vkd3d-nov21.md", "knowledge/wiki/fex-archive-2.md", "knowledge/wiki/fex-archive-3.md"]
---
# "Archive 3 of fex (superseded and overflow)"

## Current
- FEX 2508 added Apple Silicon hardware TSO support to its Wine WoW64/ARM64EC libraries. Check the exact fork and build before assuming support or changing memory ordering. (src: https://fex-emu.com/FEX-2508/)
- SHA256 peephole optimization provides ~1.9× performance improvement for heavy SHA code used by some games (src: inbox/SPEEDUP-VERIFIED.md)
- macOS 27 is the last with Rosetta for general use; macOS 28 keeps only a subset for older unmaintained games  (src: https://discussions.unity.com/t/apple-rosetta-deprecation-and-your-mac-intel-based-games-what-to-do-and-when/1724774) (src: rosetta-timeline-cx-arm64-nov20.md)
- CodeWeavers CX Preview ships a universal build with native ARM64 Wine via FEX, falls back to Intel Wine + Rosetta  (src: https://www.codeweavers.com/blog/mjohnson/2026/07/31/crossover-preview-the-right-to-bear-arm64-on-mac) (src: rosetta-timeline-cx-arm64-nov20.md)
- CX27 drops Intel Macs and 32-bit bottles  (src: https://www.codeweavers.com/blog/mjohnson/2026/06/11/whats-in-and-whats-out-for-crossover-27) (src: rosetta-timeline-cx-arm64-nov20.md)
- Lab FEX/x87sidecar 32-bit work matters for the post-Rosetta path  (src: rosetta-timeline-cx-arm64-nov20.md) (src: rosetta-timeline-cx-arm64-nov20.md)
- (src: mavrik-deadlock-mac-nov20.md) (src: mavrik-deadlock-mac-nov20.md)
- FEX's experimental code cache minimizes in-game stuttering by caching translated code blocks, reducing JIT compilation overhead during gameplay.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- FEX_BLOCKJITNAMING enables  to show hot JIT blocks in FEX-emulated games, letting us pinpoint emulation bottlenecks and target fixes "FEX_BLOCKJITNAMING This is likely the one you want if you're profiling your application's code This will give you hot blocks in ." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- M1 Max supports Apple Silicon hardware TSO mode (FEAT_TSO) making regular ARM load/store match x86-TSO semantics; FEX detects this on Asahi Linux and enables it automatically, eliminating the 10× memory-model penalty  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Disabling Vector TSO and Memcpy TSO in FEXConfig cuts memory-model overhead for games that don't need strict vector TSO; Vector TSO has  "If your CPU supports FEAT_LRCPC and FEAT_LRCPC2 then a recommended configuration is to keep the TSO Enabled option enabled, but disable the Vector and Memcpy options." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MangoHud FEX profiling stats overlay exposes high-frequency FEX stats (soft-float ops, JIT compiles) alongside frame times, letting us attribute stutters to emulation overhead vs. game  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- FEX LTO build configuration from fex-lto-build-test-nov10.md is Linux-only and not directly applicable to macOS. (src: project-6.md)
- Wine Native ARM64EC Build targeting Apple Silicon crashes llvm-mingw's SEH unwind emitter when using  or `-mtune=apple-*`; generic tuning must be used instead. "Apple tuning: `-mcpu=apple-m1, -mtune=apple-*` (but crashes llvm-mingw's SEH unwind emitter) - Use generic tuning only" (src: project-6.md)
- Madeira iOS port combines FEX + Wine ARM64EC + DXMT for Windows gaming on iOS. (src: project-6.md)
- athei/mach9 provides arm64-native Wine with FEX for x86_64 code translation. (src: project-6.md)
- NotProton uses FEX-based x86_64→ARM64 translation for running Windows games. (src: project-6.md)
- WindowsiOS implements a native ARM64 JIT via StikDebug (jailed, no jailbreak) with direct ARM64-to-ARM64 dynamic binary translation and a 4 KB stage-1 software MMU. (src: project-6.md)
- winvm runs Windows 11 ARM64 on macOS using QEMU with Apple's Hypervisor.framework, not FEX. (src: project-6.md)
- CrossOver uses Wine 11.x with D3DMetal, DXMT, and Mullion backends on Apple Silicon. (src: project-6.md)
- 2026-11-20 Enable x87 FIP (Floating-point Instruction Pointer) for SecuROM titles via FEX_JITFEATURES=enablex87fip; fixes Split/Second and other SecuROM-protected games (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-20 Library forwarding redirects calls to emulated x86 OpenGL/Vulkan libraries to native ARM64 host libraries, reducing emulation overhead dramatically (src: inbox/SPEEDUP-VERIFIED.md)
- FEX is integrated into NotProton via the borealis-fex-fix, which replaces libMoltenVK.dylib with a shim in CX Preview 27.0.0.41073 ARM64 and NotProton FEX. (src: maclauncher-kosmickrisp-vkd3d-nov21.md)
- Whole-shared-wrapper NODELETE policy (linux-fieldwork #672) keeps the entire shared wrapper resident for process lifetime, preventing teardown SIGSEGV/SIGABRT when games release Direct3D/Vulkan resources through FEX; host function pointer H remains stable and callable after guest DSO unmaps; eight 64-bit product guest thunks ~10.11 MiB ELF, ~1.76 MiB PT_LOAD; NODELETE adds negligible RSS SHARED" ) target_link_options ( ${NAME} -guest PRIVATE "LINKER:-z,nodelete" ) endif ()" (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[fex-archive-2]] (src: knowledge/wiki/fex-archive-2.md)
- 2026-11-21 YAAGL PR #775 confirms Genshin Impact runs on M1 Max using native ARM64 Wine, FEX, and DXMT without Rosetta or Intel-only dependencies  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MacRunner 1.1.3 for Apple Silicon bundles HyperBridge/FEX with Wine and Metal in a signed/notarized Mac app for running Windows games locally (src: inbox/SPEEDUP-VERIFIED.md)
- HB_MVK_DEVICE_MEMORY_PERCENT=40 limits reported GPU memory to 40% of system RAM, preventing texture memory overflow and swap‑induced FPS degradation on 24GB Macs. (src: inbox/SPEEDUP-VERIFIED.md)
- Use D3DMetal for AoE2:DE on Crossover 23+ eliminates 5‑6 second stutter present with DXVK, achieving ~120 FPS on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt Game Porting Toolkit 4 (GPTK 4) beta for D3DMetal translation, yielding 66% FPS increase in GTA V (106→176 fps) and 25% in RDR2 (60→75 fps) on M4 Pro under identical settings. (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt Honeykrisp/Vulkan driver architecture: full dynamic state + prolog/epilog compilation eliminates pipeline‑compile stutter by treating all state as dynamic (AMD‑style prologs/epilogs); achieves 100 M draws/sec on M1. (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt wine‑macos‑native's native arm64 Wine + FEX‑Emu ARM64EC for x86‑64→ARM64 translation, eliminating Rosetta 2 dependency; FEX JIT translates x86‑64 in‑process. (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt NFSU2Recomp's static x86→ARM64 recompilation + D3D9→Metal translation for legacy D3D9 games, achieving 119 fps vs 10‑15 fps under Wine on an M1 Pro. (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[fex-archive-3]] (src: knowledge/wiki/fex-archive-3.md)
- Madeira combines FEX-Emu for x86 translation, Wine 11.4, and DXMT for Metal rendering, achieving impressive performance on Apple Silicon  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Madeira runs Windows PC games on an iPhone, with no jailbreak  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- 2026-11-21: FEX_TSOENABLED=0 turns off FEX's default TSO emulation, which is faster for x86_64 games that don't rely on cross-thread plain stores (src: inbox/SPEEDUP-VERIFIED.md)
- (none yet)

## Sources
- Main page: [[fex]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[fex]] [[kosmickrisp]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
