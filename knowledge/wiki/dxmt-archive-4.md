---
type: tool
title: "Archive 4 of dxmt (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-24
sources: ["inbox/SPEEDUP-VERIFIED.md", "knowledge/wiki/dxmt-archive-3.md", "knowledge/wiki/dxmt-archive-4.md"]
---
# "Archive 4 of dxmt (superseded and overflow)"

## Current
- Use native ARM64 Wine + FEX + DXMT runtime to avoid Rosetta for launcher/helpers, as demonstrated by YAAGL PR #775 which runs Genshin Impact on M1 Max with all 24 Mach-O sidecars in ARM64.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT_METALFX_SPATIAL_SWAPCHAIN=1 enables MetalFX spatial upscaling: game renders at lower internal resolution, GPU upscales. Biggest FPS win on heavy (Unreal Engine) titles. Falls back gracefully if GPU can't do it. ${DXMT_METALFX :- 1}"" (src: inbox/SPEEDUP-VERIFIED.md)
- Use isolated meson venv (pinned 1.7.2–1.10.x) for DXMT cross-builds to avoid system meson 1.11+ crashes (cpp_importstd KeyError) and version skew; enables reproducible 64/32-bit builds  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Use ARM-native Wine + box86/box64 instead of x86_64 Wine under qemu emulation; box86/box64 does on-the-fly x86→ARM translation with far less overhead than qemu  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Use async DXVK + MoltenVK for D3D11 titles to improve performance on M1 Pro/Max, as demonstrated by an unofficial FFXIV client beating the official Wine wrapper.  (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- Disable diagnostics/instrumentation in production builds by default (PERF_DIAGNOSTICS=0) to remove per-entry timing branches, trace formatting, and stderr writes from JIT/vCPU/translation-cache hot paths in D3DMetal, DXMT, MoltenVK, FEX.  (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- Disable OpenMP on macOS builds to avoid libomp.dylib runtime dependency, cutting launch-time dylib resolution and version skew.  (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- Prefer Rosetta 2 + binfmt_misc for x86_64 translation on Apple Silicon, achieving 3–5× faster workloads than QEMU.  (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT's frame rate limiter (d3d11.preferredMaxFrameRate) uses Metal/CoreAnimation pacing for smoother frame timing than Wine's sleep-based limiter (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- Binary-patching DXMT's d3d11.dll to relax OMSetRenderTargets depth-stencil view size check fixes black 3D world with mods that bind mismatched render target/depth-stencil sizes (2026-11-21) OMSetRenderTargets` and `OMSetRenderTargetsAndUnorderedAccessViews`), the scene renders correctly and the game plays normally." (src: inbox/SPEEDUP-VERIFIED.md)
- MetalFX frame interpolation (MTLFXFrameInterpolator) via PresentThread can double display framerate (60fps render → 120fps display) using dedicated present thread with kevent64 pacing (2026-11-21) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[dxmt-archive-3]] (src: knowledge/wiki/dxmt-archive-3.md)
- zzzz465/homebrew-wine-dxmt provides pre-compiled DXMT-enabled Wine builds for macOS that bypass manual patching and boost DirectX 12 performance (src: inbox/SPEEDUP-VERIFIED.md)
- kageroumado/dormison adds native D3DMetal support and a Swift Mac driver to Wine with resizable game windows, presentation-time upscaling, and macOS menu-bar/Dock integration (src: inbox/SPEEDUP-VERIFIED.md)
- Madeira's FEX‑Emu + Wine 11.4 + DXMT stack (2026‑11‑21) runs Windows PC games on an iPhone with no jailbreak, achieving impressive Apple‑Silicon performance. (src: inbox/SPEEDUP-VERIFIED.md)
- YT‑JXL‑EXP isolated FFmpeg benchmarking tool (2026‑11‑21) provides precise codec and fps measurements on M1 hardware, enabling fine‑tuned Wine/D3DMetal settings to reach PC‑class performance. (src: inbox/SPEEDUP-VERIFIED.md)
- Direct YUV‑to‑layer frame texture conversion (CapSoftware PR #3248, 2026‑11‑21) eliminates the intermediate RGBA copy, increasing GPU throughput and fps to PC‑class levels. (src: inbox/SPEEDUP-VERIFIED.md)
- ": Disables the internal shader cache." (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT_ENABLE_NVEXT=1 enables NVIDIA vendor extensions (DLSS SuperResolution → MetalFX Temporal, HDR) but DXMT docs warn always-on makes games take NVIDIA-only code paths that are  on non-NVIDIA hardware; gate it per game only when beneficial. "Use it when it's actually beneficial." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Build DXMT with MACOSX_DEPLOYMENT_TARGET=15.0 for macOS 26 compatibility (2026-11-21); prevents minos 27.0 binaries that won't load on macOS 26; required for CrossOver 26 on Tahoe. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT only supports DirectX 10 and 11; DirectX 12 games need D3DMetal, the sole working DX12→Metal translator. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT shader pre-compilation at bottle setup eliminates in-game stutter for Counter-Strike 2, as used in the MacGames profile. (src: inbox/SPEEDUP-VERIFIED.md)
- KickBack's games.conf lets users select DXMT as the DirectX translation backend per game (alongside Automatic/D3DMetal/DXVK/WineD3D) to avoid trial-and-error. (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[dxmt-archive-4]] (src: knowledge/wiki/dxmt-archive-4.md)
- DXMT translates DirectX 10/11 to Metal in a single step, avoiding the DXVK→Vulkan→MoltenVK two-step path; Portnaut benchmarks Assassin's Creed III Remastered at ~60 fps on M4 Pro via DXMT (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- DXMT MetalFX spatial upscaling (DXMT_METALFX_SPATIAL_SWAPCHAIN=1) tested and rejected: no gain measured (19.6 vs base 20.1 fps)  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-21 by inbox/SPEEDUP-VERIFIED.md
- DXMT's DX12 backend is unfinished; for DirectX 12 games, prefer D3DMetal (the sole working DX12→Metal translator) and only fall back to DXMT/DXVK for DX11 titles with glitches. (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-22 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[rosetta]]
