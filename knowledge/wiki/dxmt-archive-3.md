---
type: tool
title: "Archive 3 of dxmt (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-21
sources: ["inbox/SPEEDUP-VERIFIED.md", "mac-wine-new-projects-nov20.md", "macneutron-compare-nov20.md", "knowledge/wiki/dxmt-archive-2.md", "mavrik-deadlock-mac-nov20.md", "knowledge/wiki/dxmt-archive-3.md", "kelter-layers-nov20.md", "lightscale-elite-mac-nov21.md"]
---
# "Archive 3 of dxmt (superseded and overflow)"

## Current
- 2026‑11‑20 – Use WFUSync () as fast sync for D3DMetal games; CrossOver’s Diablo IV guidance requires it | "WineForge has no msync at all … its equivalent is WFUSync ( WINEWFUSYNC=1 ), which Cellar now reads from the runner's ntdll.so and sets." (src: inbox/SPEEDUP-VERIFIED.md)
- Enable MetalFX via the DLSS path on Apple Silicon using nvngx‑on‑metalfx, which translates DLSS (including DLSS‑G) to MetalFX frame interpolation. "nvngx‑on‑metalfx (DLSS to MetalFX, including DLSS‑G to MetalFX frame interpolation)." (src: inbox/SPEEDUP-VERIFIED.md)
- Set d3d11.releaseShaderIR=True in DXMT config to free shader IR memory, reducing RAM usage from ~13 GB to ~3.8 GB and preventing swap. (src: inbox/SPEEDUP-VERIFIED.md)
- Use Mac Gaming Booster to set process priority to Nice -20 on performance cores, improving CPU scheduling latency and frame timing. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT is a Metal‑based translation layer for Direct3D 10/11 on macOS Wine. (src: inbox/SPEEDUP-VERIFIED.md)
- Apple’s Game Porting Toolkit 4 provides the latest evaluation environment and Metal Shader Converter for Windows games. (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK is supplied at runtime from the Vulkan SDK rather than being built, and a packaging script copies it into an .app. (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling Recall's DXMT  change reduces GPU time by ~20% per frame on M1 Pro (same class as M1 Max) and raises FPS in GPU‑bound DXMT games. "Keeping Apple's image compression on. Apple's GPUs compress the images a game draws into, without losing any detail, so there's less data to move." (src: inbox/SPEEDUP-VERIFIED.md)
- Enable DXMT internal shader cache with a stable per-game cache path under ~/Library/Application Support/OriMac/cache/dxmt/ to reduce first-use hitching from shader/PSO compilation across launches. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting PROTON_NO_FSYNC=1 disables futex‑based in‑process synchronization, improving stability on some systems. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting DXVK_HUD=devinfo,fps displays GPU info and framerate for tuning. (src: inbox/SPEEDUP-VERIFIED.md)
- MacNeutron 0.1.0 provides an arm64‑only Wine runtime with FEX for x86‑64 code and DXMT for D3D11, requiring macOS 27+ and Steam for Mac, and does not use Rosetta. (src: mac-wine-new-projects-nov20.md)
- wine‑cx‑mac is a CrossOver LGPL source built by CI that runs under Rosetta, bundles DXMT, and downloads D3DMetal from Apple’s Game Porting Toolkit. (src: mac-wine-new-projects-nov20.md)
- DXMT_COMMIT=91a0fc4c72236507aa907c136932302a1e887ff2 of Mac‑Neutron/DXMTRS (Rust port of DXMT, LGPL), built ARM64X with DXMT's build‑arm64ec.txt (dxmt/pins). (src: macneutron-compare-nov20.md)
- Setting the environment variable D3DM_ENABLE_METALFX enables MetalFX support in DXMT. (src: macneutron-compare-nov20.md)
- Older facts and superseded claims moved to [[dxmt-archive-2]] (src: knowledge/wiki/dxmt-archive-2.md)
- DXMT is available from the camsteinberg/mavrik-engine source with two additional patches, enabling Direct3D 11 translation on macOS.  (src: mavrik-deadlock-mac-nov20.md) (src: mavrik-deadlock-mac-nov20.md)
- The Mavrik engine supports Direct3D 12 rendering through D3DMetal on Apple Silicon.  (src: mavrik-deadlock-mac-nov20.md) (src: mavrik-deadlock-mac-nov20.md)
- DLSS support on macOS requires the signed  from the GPTK dmg; without it DLSS will not function. "DLSS works through MetalFX only if signed nvngx.dll from GPTK dmg is present" (src: mavrik-deadlock-mac-nov20.md) (src: mavrik-deadlock-mac-nov20.md)
- The Valve lsteamclient bridge patch (0004/0005) allows games to use the Mac Steam client without a Windows Steam installation.  (src: mavrik-deadlock-mac-nov20.md) (src: mavrik-deadlock-mac-nov20.md)
- Ori Shader Warmer precompiles D3DMetal shaders ahead of time, eliminating first‑launch shader compilation stutter and matching PC GPU performance. (src: inbox/SPEEDUP-VERIFIED.md)
- 2026‑11‑20 – Adopt D3DMetal (Apple Game Porting Toolkit) as the graphics backend for Direct3D 12 games | Enables MetalFX upscaling and frame generation, giving the M1 Max GPU performance comparable to a high‑end PC GPU at the same settings |  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Build DXMT natively for Apple Silicon using  flag to eliminate Wine translation layer overhead for Direct3D 11 games that can link directly against the native DXMT library "In order to do this run the following commands after cloning the repository ./configure.sh --native meson setup --native-file build-osx.txt -Ddxmt_native=true -Dnative_llvm_path=toolchains/llvm-darwin build meson compile -C build" (src: inbox/SPEEDUP-VERIFIED.md)
- Deploy dxmtbench workload suite (15+ WebGL2 workload families: shader-heavy, vertex-heavy, stencil, state-churn, dynamic buffer) for automated regression testing of the full DXMT→Metal path with JSON/TSV artifacts and baseline comparison (src: inbox/SPEEDUP-VERIFIED.md)
- Managed Wine/DXMT/D3DMetal runtimes with automatic background updates and rollback via MacGacha model — installs updates beside active version, switches after successful 2-min game session, rolls back on failure, no manual version pinning (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt fused multi-kernel Metal pipelines in D3DMetal's shader compilation to keep intermediate IR in compressed form, avoiding full-precision materialization per arXiv:2608.08081's four-kernel fused pipeline on packed 3-bit tensors (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[dxmt-archive-3]] (src: knowledge/wiki/dxmt-archive-3.md)
- Metal Performance HUD (MTL_HUD_ENABLED=1 MTL_HUD_LOG_ENABLED=1 MTL_HUD_HIDDEN=1) provides non-invasive frame-time measurement for DXMT, DXVK, wined3d, and D3DMetal alike; no game or renderer patching required. (src: inbox/SPEEDUP-VERIFIED.md)
- ROSETTA_ADVERTISE_AVX=1 (set to 1, never 0; unset to disable) enables AVX under Rosetta 2; CrossOver sets this by default. (src: inbox/SPEEDUP-VERIFIED.md)
-  (src: inbox/SPEEDUP-VERIFIED.md)
- Kelter's config notes Steam crashes with D3DMetal under Wine 11 due to Apple's dxgi.dll starting a thread in steam.exe that crashes macOS.  (Steam crashes under Wine 11 with D3DMetal; Apple's dxgi.dll starts a thread in steam.exe that crashes macOS). (src: kelter-layers-nov20.md)
- ED-Unofficial-Patch-Mac (ProbabilityEngineer) is a DXMT-only port with MetalFX AA/upscale and no VR/DLSS/XeSS. (src: lightscale-elite-mac-nov21.md)
- CodeWeavers forum reports a DXMT crash at planetary generation on CX25; D3DMetal is safer. (src: lightscale-elite-mac-nov21.md)

## Superseded
- Setting DXMT_SHADER_CACHE=0 disables DXMT's internal shader cache. (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-20 by inbox/SPEEDUP-VERIFIED.md
- DXMT MetalFX spatial upscaling (DXMT_METALFX_SPATIAL_SWAPCHAIN=1) translates DLSS to Apple MetalFX, upscaling on the GPU with near-zero cost by reducing internal render resolution to boost FPS; the variable must be set for it to take effect. " environment variable MUST be set for this to take effect." (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-21 by inbox/SPEEDUP-VERIFIED.md
- Lab's DXMT 0.80 Mullion build is installed at notproton/runners/crossover-27.0.0.41073-mullion/CrossOver/lib/dxmt with file sha256 prefixes: x86_64-unix/winemetal.so ad55b2bc84fb704b, aarch64-unix/winemetal.so 9411114c7ec4460a, x86_64-windows/d3d11.dll 2639e3e7b28d4dec, d3d12core.dll 2daaca5f835babc8, dxgi.dll ae28ede1a58f129e, d3d10core.dll 5da51253a18c84e1. (src: kelter-layers-nov20.md) - superseded 2026-11-21 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[rosetta]] [[shader-compile]]
