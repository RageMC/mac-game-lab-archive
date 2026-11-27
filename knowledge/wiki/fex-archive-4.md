---
type: tool
title: "Archive 4 of fex (superseded and overflow)"
aliases: []
tools: ["d3dmetal", "dxmt", "fex", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-25
sources: ["https://github.com/StonkGuy/eac-arm64-emulation-poc", "inbox/SPEEDUP-VERIFIED.md", "https://github.com/DoofusPoofus/FEXMacx", "https://printserver.ink/blog/box64-vs-fex/"]
---
# "Archive 4 of fex (superseded and overflow)"

## Current
- 2026-11-21 FEX-Emu patches make aarch64 emulation faithful enough to run an x86-64 Easy Anti-Cheat game under Proton, potentially unblocking anti-cheat protected Windows games on ARM64 Macs.  (src: https://github.com/StonkGuy/eac-arm64-emulation-poc) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-22 Prefer D3DMetal for all DX12 games on macOS; fall back to DXMT/DXVK only for DX11 titles with glitches because D3DMetal is the sole working DX12→Metal translator while DXMT's DX12 backend is unfinished and DXVK adds MoltenVK overhead (src: inbox/SPEEDUP-VERIFIED.md)
- FEX handles both 32-bit and 64-bit x86 emulation on M1 Max where Box64 only does 64-bit; user reports FEX worked pretty well for emulating both x86 and x64 programs on Apple Silicon (src: inbox/SPEEDUP-VERIFIED.md)
- Enable AFP extension and RPRES for Apple Silicon and newer Cortex CPUs; improves scalar SSE performance by 2-12% on Apple Silicon and newer hardware (2026-11-22, https://fex-emu.com/FEX-2406/) (src: inbox/SPEEDUP-VERIFIED.md)
- FEXMacx is a macOS fork of FEX aiming to run x86_64 Mac apps without Rosetta, implementing JIT memory with macOS W^X, Mach‑O loader, and real threading.  (src: https://github.com/DoofusPoofus/FEXMacx) (src: inbox/SPEEDUP-VERIFIED.md)
- Box64 with BOX64_DYNAREC_FORWARD=512 and BOX64_DYNAREC_CALLRET=1 can outperform FEX for some single‑threaded workloads, achieving 40.5% of native performance versus 38.4% for FEX.  (src: https://printserver.ink/blog/box64-vs-fex/) (src: inbox/SPEEDUP-VERIFIED.md)
- Enable TSO in FEX  preset | Prevents shader cache resets, fixes multi-threaded game performance issues, resolves graphics pipeline library compilation problems | https://github.com/StevenMXZ/Winlator-Ludashi/issues/385 | small (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt FEXCore's tiered recompiler + offline compilation goals | FEXCore Readme states goals:  target, "Use an IR to efficiently translate x86-64 to our host architecture", "Support a tiered recompiler to allow for fast runtime performance", "Support offline compilation and offline tooling for inspection and performance analysis"; targeting AArch64 (ARMv8.1+) which matches the M1 Max | https://raw.githubusercontent.com/FEX-Emu/FEX/main/FEXCore/Readme.md | medium (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-23: First-run interop generation can fail with AccessViolationException in MonoMod JIT hook under FEX (x86-64); it works once BepInEx/interop already exists. (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-23: Build FEX with -DTUNE_CPU=generic -DTUNE_ARCH=generic to avoid illegal-instruction crashes on M1 Max, target baseline armv8.0, and enable per-CPU optimizations (armv8.2/8.4) via separate builds. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[fex]]
Related: [[anti-cheat]] [[d3dmetal]] [[dxmt]] [[fex]] [[moltenvk]] [[rosetta]]
