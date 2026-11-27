---
type: tool
title: FEX-Emu on macOS: Part (3)
aliases: ["fex-part-3"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "moltenvk", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["witcher3-lab-292030.md", "lab/1022310/APPROACHES.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "LOCAL-INDEX.md", "inbox/SWARM-SELF.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/APPROACHES.md"]
---
# FEX-Emu on macOS: Part (3)

## Current
- Using NotProton‑FEX Rosetta build 41073 with D3DMetal requires a fresh x86_64 Wine prefix; after applying the Rosetta‑lane cxcompatdb fix it renders successfully. (src: witcher3-lab-292030.md)
- With the above fix the game renders at ~56 fps on the intro/account screen, confirming functional D3DMetal on the M1 Max. (src: witcher3-lab-292030.md)
- When switching to Rosetta, the FEX prefix must be moved aside because an aa64 prefix cannot be used by x86_64 Wine. (src: lab/1022310/APPROACHES.md)
- D3DMetal backend is only valid with Rosetta; it cannot work on FEX because the FEX run script drops CX_GRAPHICS_BACKEND on aarch64‑unix. (src: lab/1022310/APPROACHES.md)
- DXMT_SHADER_CACHE_PATH can be set as a launch option to control shader cache location for FEX runs. (src: lab/1022310/APPROACHES.md)
- Setting  avoids Unity D3D11 device creation failures. " avoids the Unity D3D11 failure" (src: lab/1040200/APPROACHES.md)
- D3DMetal may be faster than DXMT on Unity's deferred/HDRP-style passes. (src: lab/1040200/APPROACHES.md)
- Rosetta's AOT translation can outperform FEX's JIT for CPU‑bound IL2CPP Unity games. (src: lab/1040200/APPROACHES.md)
- FEX VA layout on macOS (CrossOver build) affects virtual memory allocation; failing 2 GB to 8 MB reserves indicate allocator fallback to smaller pools causing hitches. (src: lab/1046930/APPROACHES.md)
- FEX VA layout can be diagnosed by logging  zero_bits/top_down/limit on failing reserve calls. "if a limit/zero_bits is set, compare FEX VA layout (CrossOver build)" (src: lab/1046930/APPROACHES.md)
- Bypassing the launcher via a wrapper that runs  directly on the FEX (aarch64-unix) runner with DXMT achieves 57.9 fps average, 0.4 fps minimum, p99 33.4 ms frame time in a 300 s test. "2026-11-05 00:08 (result-20261105-000801): approach 1 WORKS. direct-dx11.log proves Steam ran the wrapper; wine log has bg3_dx11.exe only, no LariLauncher. Ran the full 300 s, stage gameplay(=menu), DXMT D3D11 FL11_1, fps_avg 57.9, fps_min 0.4 (load), p99 33.4 ms." (src: lab/1086940/APPROACHES.md)
- On FEX runner with DXMT, GPU frame times just over 16.67 ms cause vsync halving from 60 to 30 fps (observed 37.8 fps avg, p99 50.1 ms, GPU 16.1 ms). (src: lab/1086940/APPROACHES.md)
- LariLauncher SEH invalid frame crash under FEX may stem from FEX/arm64ec unwinding bug affecting CoreCLR stack-limit checks; Rosetta runner comparison needed. WINEDEBUG=+seh,+unwind,+loaddll` on LariLauncher, compare FEX vs Rosetta runner (CoreCLR stack-limit checks under arm64ec emulation); if Rosetta works, the bug is in FEX/arm64ec unwinding -> check FEX and Wine upstream commits." (src: lab/1086940/APPROACHES.md)
- LariLauncher preferences.json load fails with  on the FEX runner; fix via prefix locale or `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1`. "preferences.json load fails with " (src: lab/1086940/APPROACHES.md)
- The recent commit in the FEX‑Core Darwin fork fixes JIT protection and memory ordering issues, but does not address the POP/SMC double‑consume crash.  (src: LOCAL-INDEX.md) (src: LOCAL-INDEX.md)
- FEX AOT code‑maps can pre‑compile x86 blocks to avoid JIT overhead, potentially eliminating stutter in FEX‑under‑Wine games on macOS.  (src: LOCAL-INDEX.md) (src: LOCAL-INDEX.md)
- NotProton's recommended runner uses CrossOver 26.3's Wine 11 with D3DMetal hooks in  and `ntdll` plus msync — this is the most mature DirectX-to-Metal path available for macOS Wine builds (src: inbox/SWARM-SELF.md)
- A recent FEXCore commit on Darwin fixes JIT protection and memory ordering, but does not fix POP/SMC crashes. (src: LOCAL-INDEX.md)
- FEX library forwarding (thunks) redirects emulated x86 library calls to native ARM64 host libraries, dramatically reducing emulation overhead for graphics APIs; essential for Wine game performance. (src: inbox/SPEEDUP-VERIFIED.md)
- FEX per-app configuration (FEXConfig) allows per-game tuning; disabling memory model emulation where safe reduces translation overhead for games that don't require strict x86 memory ordering. (src: inbox/SPEEDUP-VERIFIED.md)
- FEX's tiered recompiler uses a custom IR between x86 and ARM64 with optimization passes like RedundantFlagCalculationElimination, producing more optimized code than splatter-only JIT. (src: inbox/SPEEDUP-VERIFIED.md)
- FEX's deferred signal handling uses cooperative signal deferring with a thread-local ref counter (3 ARM64 instructions) instead of signal masking syscalls, reducing overhead in uninterruptible code sections like JIT emission. uninterruptible" code section, which adds overhead that may exceed the runtime of the section itself." (src: inbox/SPEEDUP-VERIFIED.md)
- Mach9 provides a native arm64 Wine + FEX build that runs without AFP, avoiding the costly floating‑point mode switch at every x86↔native call, yielding a baseline speed boost for games. (src: inbox/SPEEDUP-VERIFIED.md)
- WineForge can spoof GPU vendor/device IDs (e.g., AMD RX 6800 XT or NVIDIA RTX 4080) via D3DMetal, allowing games that block Apple GPUs to launch. (src: inbox/SPEEDUP-VERIFIED.md)
- A recent commit to FEXCore on macOS fixes JIT protection and memory ordering issues, but does not address POP/SMC crashes. (src: LOCAL-INDEX.md)
- Voile/Obelisk enables EAC Linux games on Mac via FEXCore translation, the first no‑VM anti‑cheat solution. (src: LOCAL-INDEX.md)
- 2026-11-09 Implementing FEX support for CrossOver would allow for better performance and compatibility for running Windows games on Apple Silicon Macs, as FEX is designed to run x86_64 Windows software on ARM64 Apple Silicon. (src: inbox/SWARM-SELF.md)
- METALSHARP_CONFINE_CURSOR (0 or 1) can be set to hide cursor on fullscreen, addressing cursor‑hiding issues. (src: lab/2054970/APPROACHES.md)
- MetalSharp's arm64 FEX build requires macOS 26.4 or later; the user's system (27.2) meets this requirement. (src: lab/2054970/APPROACHES.md)
- MetalSharp provides an x86_64 build using Wine 11.17 under Rosetta, comparable to CrossOver‑27 runner. (src: lab/2054970/APPROACHES.md)
- MetalSharp's MoltenVK 1.4.3 pipeline cache and binary‑archive caching only speeds shader compilation, not steady‑state FPS. (src: lab/2054970/APPROACHES.md)
- FEX_X87REDUCEDPRECISION and FEX_TSOENABLED variables apply only to arm64 FEX builds, not to Rosetta paths. (src: lab/2054970/APPROACHES.md)
- MetalSharp's DD2 rule uses pipeline=dxmt on Mullion, identical to current routing, so no performance gain expected. (src: lab/2054970/APPROACHES.md)

## Superseded
- (none yet)

## Sources
- Parent: [[fex]]
Related: [[crossover]] [[cursor-hiding]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
