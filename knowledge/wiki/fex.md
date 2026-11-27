---
type: tool
title: FEX-Emu on macOS
aliases: ["fex-emu", "fex ", "fex-"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-26
sources: ["knowledge/fex-wow64-darwin-low4gb-sogen.md", "knowledge/oct29-late-macgamefix-fex-pagesize.md", "knowledge/shadespire-1022310.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/wine-builds-kosmickrisp.md", "knowledge/arm64ec-macos-wine-bugs-oct2026.md", "knowledge/eac-on-mac-via-fex-vm.md", "knowledge/fex-aot-codemaps-winpad.md", "knowledge/fex-darwin-forks.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "endfield-hadron-steamwine-oct29.md", "madeira-ios-dxmt-fixes.md", "oct29-winemac-surface-metalsharp.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "wine-build-lessons-cave-sogen-oct30.md", "witcher3-gggmac-metalfx.md", "witcher3-lab-292030.md", "lab/1022310/APPROACHES.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SWARM-SELF.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/APPROACHES.md", "fex-lto-build-test-nov10.md", "lab/1771300/SWARM.md", "kcd2-eula-window-layer-nov12.md", "lab/2322010/SWARM.md", "nx-compat-large-address-aware-nov17.md", "macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md", "INDEX.md", "fex-smc-battlenet-hadron-nov17b.md", "gamemode-hardlink-qpc-fex-mullion-nov17c.md", "bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md", "bfme2-fex-match-check-nov17.md", "qpc-fex-32bit-check-nov17.md", "crossfree-mach9-launcher-nov17.md", "crossfree-mach9-rules-mined-nov17.md", "arclume-macrunner-nov17.md", "x87sidecar-rosetta-test-nov20.md", "nvmac-fallout-nv-review-nov20.md", "rosetta-timeline-cx-arm64-nov20.md", "mavrik-deadlock-mac-nov20.md", "project-6.md", "maclauncher-kosmickrisp-vkd3d-nov21.md"]
---
# FEX-Emu on macOS

## Current
Subtopic pages (moved verbatim, sources unchanged):
Overflow moved verbatim (compaction 2026-11-15):
- 2026-11-23: Learning-based DBT with automatically-learned translation rules cuts QEMU/FEX context-switch overhead dominating Wine/CrossOver/D3DMetal on M1, achieving 1.36× over QEMU 6.1 on SPEC CINT2006 and 1.15× on real apps by eliminating 48.8% of CPU-state coordination ops (src: https://arxiv.org/abs/2402.09688) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-23: Arm2x86's multi-level caching (code cache, translation cache, persistent disk cache with LRU/hot detection), memory-pool arena allocation, hash-based code deduplication, AOT pre-translation of hot paths, and peephole optimizations directly speeds the DBT layer (FEX/DXMT/MoltenVK shaders) by avoiding repeated translation, mmap/mprotect churn, and redundant codegen (src: https://github.com/gbfdhenr/Arm2x86) (src: inbox/SPEEDUP-VERIFIED.md)
- Enable cooperative matrix support in Vulkan backend for Apple Silicon to match or exceed Metal performance on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Use ccache for build caching; FEX’s CMakeLists.txt enables ccache by default (ENABLE_CCACHE=TRUE), reducing rebuild times on the M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt Slang PR #14011: lower Metal DeviceMemoryBarrier/AllMemoryBarrier to a device-scope  instead of `threadgroup_barrier` | Fixes incorrect cross-threadgroup memory ordering in Metal shader compilation (stale reads, undefined execution barrier in divergent control flow) that causes stutter/incorrect rendering in Metal-based translation layers; M4 repro went from 69,062 wrong parents to 0 | https://github.com/shader-slang/slang/pull/14011 | small (src: inbox/SPEEDUP-VERIFIED.md)
- Enable FEX experimental code cache () | The code cache minimizes in-game stuttering by caching compiled blocks; enabling it via env var  reduces frame-time spikes during gameplay. | https://fex-emu.com/ | small (src: inbox/SPEEDUP-VERIFIED.md)
- Ilikemoney74/FEX-for-mac fork translates Windows API calls to macOS Metal instead of Linux, derivative of FEX for Linux gaming. (src: inbox/SPEEDUP-VERIFIED.md)
- ahaan6118-rgb/FEX-for-mac fork uses about 0.75 of a CPU core on M1 for x86 translation. (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[fex-archive-3]] (src: knowledge/wiki/fex-archive-3.md)
- 2026-11-25 02:10 verified  (src: https://github.com/mweinbach/apple-silicon-port-factory) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 CrossTL translates GPU shaders and compute kernels between GLSL, HLSL, Metal, SPIR‑V, Slang, CUDA and HIP, and to WGSL, through the CrossGL IR.  (src: https://github.com/CrossGL/crosstl) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 metal2vulkan compiles Metal shaders to Vulkan pipelines with typed refusals and precision notes; if a game ships Metal shaders that DXMT/D3DMetal handle poorly, this is the documented reverse path to Vulkan.  (src: https://github.com/steelbrain/metal2vulkan) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 FEX defers async signals during JIT code emission instead of masking/unmasking (2 syscalls per section), reducing JIT overhead and stutter when compiling game code on the M1 Max. uninterruptible” sections." (src: https://raw.githubusercontent.com/FEX-Emu/FEX/main/docs/DeferredSignals.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[fex-archive-4]] (src: knowledge/wiki/fex-archive-4.md)
- Set  to disable strict x86 TSO memory ordering barriers for games that don't share data between threads, improving CPU throughput. "FEX_TSOENABLED 0 Disables strict x86 TSO memory ordering barriers for higher throughput under FEX ARM64EC." (src: inbox/SPEEDUP-VERIFIED.md)
- Keep  (msync on) as it is faster than wineserver synchronization. "Sync: msync is on by default and is much faster than going through the wineserver." (src: inbox/SPEEDUP-VERIFIED.md)
- Build Mesa Zink as COFF-ARM64EC with  to preserve Wine's TEB pointer on macOS and keep graphics fast. "Built with llvm-mingw Clang 23 (-O3 -ffixed-x28)" (src: inbox/SPEEDUP-VERIFIED.md)
- Use FEX‑Wine one‑click rootfs + binfmt registration on ARM64 Ubuntu to enable double‑click execution of Windows .exe via FEX+Wine. usable, not fast”; anti‑cheat games will not work." (src: inbox/SPEEDUP-VERIFIED.md)
- FEX-Emu is used in the Yousician‑Asahi project to run the Windows build of Yousician on Asahi Linux via muvm + FEX + Wine + DXVK, cutting CPU overhead and Claude usage.  (src: https://github.com/FiedorPw/yousician-asahi) (src: inbox/SPEEDUP-VERIFIED.md)
- PrimeRecomp recompiles Windows DirectX games to native Metal, allowing them to run directly on the M1 Max GPU without Wine/D3DMetal translation, achieving PC‑class performance and cutting Claude usage.  (src: https://github.com/gminustwo/primerecomp) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 Darling's FEXCore integration enables x86_64 binary translation on macOS via libFEXCore.so and muvm.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 Darling's libsystem_kernel patch reduces syscall overhead from binary translation.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 KyTx replaces Rosetta 2 with native ARM64 FEX and Metal backend, translating RDNA shaders directly to Metal Shading Language and executing PM4 command streams on a native Metal backend.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-26 00:33 verified  (src: https://github.com/aurora-silicon/mesa/issues/457) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Superseded claims moved to [[fex-archive]] (src: knowledge/wiki/fex-archive.md)
- Older current facts and extra sources moved to [[fex-archive]] (src: knowledge/wiki/fex-archive.md) - superseded 2026-11-21 by maclauncher-kosmickrisp-vkd3d-nov21.md

## Sources
- knowledge/fex-wow64-darwin-low4gb-sogen.md
- knowledge/oct29-late-macgamefix-fex-pagesize.md
- knowledge/shadespire-1022310.md
- knowledge/fex-darwin-double-pop-smc.md
- knowledge/wine-builds-kosmickrisp.md
- knowledge/arm64ec-macos-wine-bugs-oct2026.md
- knowledge/eac-on-mac-via-fex-vm.md
- knowledge/fex-aot-codemaps-winpad.md
- knowledge/fex-darwin-forks.md
- LOCAL-INDEX.md
- bg3-launcher-bypass.md
- endfield-hadron-steamwine-oct29.md
- madeira-ios-dxmt-fixes.md
- oct29-winemac-surface-metalsharp.md
- steam-cef-dx12-misdetect-cyder-glpresent.md
- wine-build-lessons-cave-sogen-oct30.md
- witcher3-gggmac-metalfx.md
- witcher3-lab-292030.md
- lab/1022310/APPROACHES.md
- lab/1040200/APPROACHES.md
- lab/1046930/APPROACHES.md
- lab/1086940/APPROACHES.md
- inbox/SWARM-SELF.md
- inbox/SPEEDUP-VERIFIED.md
- lab/2054970/APPROACHES.md
- fex-lto-build-test-nov10.md
- lab/1771300/SWARM.md
- kcd2-eula-window-layer-nov12.md
- lab/2322010/SWARM.md
- nx-compat-large-address-aware-nov17.md
- macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md
- INDEX.md
- fex-smc-battlenet-hadron-nov17b.md
- gamemode-hardlink-qpc-fex-mullion-nov17c.md
- bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md
- bfme2-fex-match-check-nov17.md
- qpc-fex-32bit-check-nov17.md
- crossfree-mach9-launcher-nov17.md
- crossfree-mach9-rules-mined-nov17.md
- arclume-macrunner-nov17.md
- x87sidecar-rosetta-test-nov20.md
- nvmac-fallout-nv-review-nov20.md
- rosetta-timeline-cx-arm64-nov20.md
- mavrik-deadlock-mac-nov20.md
- project-6.md
- maclauncher-kosmickrisp-vkd3d-nov21.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[rosetta]]
