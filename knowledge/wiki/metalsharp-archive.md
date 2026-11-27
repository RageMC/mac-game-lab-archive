---
type: tool
title: "Archive 1 of metalsharp (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "moltenvk", "mullion", "rosetta"]
games: ["dragons-dogma-2"]
status: working
updated: 2026-11-25
sources: ["https://github.com/metalsharp/MetalSharp", "https://github.com/metalsharp/MetalSharp-Wine", "MetalSharp-Wine README", "patches/ and docs", "https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v6.0", "docs/games-supported.md", "configs/mtsp-rules-fex.toml", "both files", "MetalSharp-Wine docs", "lab/2054970/APPROACHES.md", "gamemode-hardlink-qpc-fex-mullion-nov17c.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# "Archive 1 of metalsharp (superseded and overflow)"

## Current
- Free runtime + GPUI launcher for Windows games on Apple Silicon, AGPL-3.0-or-later (src: https://github.com/metalsharp/MetalSharp).
- Two builds: x86_64 = Wine 11.17 (WineForge port) under Rosetta, macOS 15+; arm64 FEX = Wine 11.20 + FEX-2610 (34 MetalSharp commits), macOS 26.4+, early access (src: https://github.com/metalsharp/MetalSharp-Wine).
- Routes: Mullion (DXMT fork, aaf2tbz/mullion branch metalsharp-2.1-main), D3DMetal, VKD3D-Proton + MetalSharp MoltenVK 1.4.3, DXVK, WineMetalGL (src: MetalSharp-Wine README, patches/ and docs).
- Latest release v6.0 (2026-11-08): metalsharp-wine-6.0-arm64.tar.xz (~963 MB), MetalSharp-Wine-6.0-x86_64.zip, SHA256SUMS (src: https://github.com/metalsharp/MetalSharp-Wine/releases/tag/v6.0). Earlier: v5.0 2026-11-03, v4.0 2026-10-28.
- Dragon's Dogma 2 (2054970): listed as "verified on MetalSharp Wine (Arm64 FEX build)", route Mullion (src: docs/games-supported.md). configs/mtsp-rules-fex.toml sets `[overrides.2054970] pipeline = "dxmt"`, the same route the lab uses (src: configs/mtsp-rules-fex.toml). No fps numbers are published for DD2 (src: both files).
- Env defaults relevant to us: WINEMSYNC on (we set it too); METALSHARP_CONFINE_CURSOR (fullscreen confine, 0 disables; candidate for the cursor problem); FEX_X87REDUCEDPRECISION (FEX-only, probably irrelevant for 64-bit DD2); FEX_TSOENABLED (FEX-only) (src: MetalSharp-Wine docs).
- The lab's A/B vs our CrossOver-27 Mullion runner is queued: tasks/*metalsharp-ab* (not run yet; game was live on 2026-11-09 06:50).
- stack-20261110-applicable.json was replaced by stack-20261110-combo.json, which uses METAL4=0 and WINEMSYNC=1 (source: ) (src: lab/2054970/APPROACHES.md)
- The previous stack had METAL4=1 (= default), causing no tests; the new stack disables METAL4 (source: ). (src: lab/2054970/APPROACHES.md)
- SHA256 checksum in SHA256SUMS fails only because the zip was not downloaded; the arm64 tarball checksum is correct (source: ) (src: lab/2054970/APPROACHES.md)
- MetalSharp-Wine now uses Apple's Metal Shader Converter (MSC) with DirectXShaderCompiler for D3D12→MSL conversion, speeding up shader compilation and first-frame latency. (src: inbox/SPEEDUP-VERIFIED.md)
- Mullion v0.5+ stores compiled Metal pipelines in persistent archives (pipelines_*.metallib) beside the shader cache, allowing second launches to reuse them and cut compile time to 0.1–0.2 ms. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting MULLION_FLIGHT=exit makes Mullion write a flight recorder log on clean exit to ~/Library/Logs/Mullion, useful for diagnosing startup GPU queries. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- none yet
- MetalSharp-Wine issue #32 (open 2026-11-17): on the arm64 FEX build, 32-bit (i386) processes have QueryPerformanceCounter stuck at 0 (NtQueryPerformanceCounter also 0); GetTickCount, QPF (10 MHz), and rdtsc work; x86_64/Rosetta build is correct. Symptom: 2005 D3D9 game shows 70-78 fps but world runs in slow motion. Likely WoW64/i386 code path. Repro script in issue. (src: gamemode-hardlink-qpc-fex-mullion-nov17c.md) - superseded 2026-11-17 by bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md
- FEX_TSOENABLED=0 disables FEX's TSO emulation, speeding up x86_64 games that don't rely on cross-thread plain stores (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-25 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[metalsharp]]
Related: [[crossover]] [[cursor-hiding]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[moltenvk]] [[mullion]] [[rosetta]] [[shader-compile]]
