---
type: tool
title: "Archive 2 of moltenvk (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk"]
games: []
status: partial
updated: 2026-11-23
sources: ["vkd3d-crossover-and-detroit-fixes-nov17.md", "round-nov17-1300-saturation.md", "kosmickrisp-mach9-limits-nov17.md", "inbox/SPEEDUP-VERIFIED.md", "research-mac-repos-nov20.md", "https://github.com/utmapp/UTM/issues/8016", "https://github.com/abduzeedo/mapc-engine/issues/29", "https://github.com/prasys/RunnerRecompiled/issues/21", "https://github.com/KhronosGroup/MoltenVK/issues/2841", "watch-recheck-nov21.md"]
---
# "Archive 2 of moltenvk (superseded and overflow)"

## Current
- M1 GPU family 7 lacks 64-bit atomics, causing SM6.6 games to fail under D3DMetal. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- vkd3d-crossover implements atomic emulation on 32-bit halves, 64-bit wave ops, tiled resource emulation (FL 12_0), and robust buffer access. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- vkd3d-crossover fixes indirect-count draws to no longer split render passes, gaining ~25% FPS. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- vkd3d-crossover adds recovery from the Metal 0.5 s watchdog timeout. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- Detroit fork MSL disk cache names include MTLDevice.registryID which changes each boot; workaround is renaming to zeros. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- Detroit fork sets MVK_CONFIG_SHADER_COMPRESSION_ALGORITHM=3 and MVK_CONFIG_SHOULD_MAXIMIZE_CONCURRENT_COMPILATION=1. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- Steam must be launched from its own script, not the CrossOver app, because CrossOver's MoltenVK is 1.2. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- MoltenVK PR #2054 is the only new MoltenVK-related issue found in the saturation check, with no new merged functionality. (src: round-nov17-1300-saturation.md)
- bmy/bbport-mac (PS4 port) on M4 is GPU-bound by per-draw cost at 650-740 draws/frame, achieving ~23 fps with FSR3.1, serving as a KosmicKrisp per-draw-overhead datapoint. (src: round-nov17-1300-saturation.md)
- CrossOver 27 (June 2026) is Apple-Silicon-only and requires 64-bit bottles. (src: round-nov17-1300-saturation.md)
- No independent benchmark exists for KosmicKrisp combined with DXVK under Wine, leaving performance comparisons open. (src: round-nov17-1300-saturation.md)
- Metal allows only 32 timestamp MTLCounterHeaps per process; KK exceeded this causing UE5 OOM, fixed in athei/mesa. (src: kosmickrisp-mach9-limits-nov17.md)
- vkd3d-proton crashes on KosmicKrisp when using D3D12_HEAP_FLAG_SHARED. (src: kosmickrisp-mach9-limits-nov17.md)
- For UE5 DX12 games on KK, disable Nanite or switch to D3DMetal to avoid stalls. (src: kosmickrisp-mach9-limits-nov17.md)
- Detroit Become Human on MoltenVK-Detroit fails to show window after reboot while MSL cache grows. (src: kosmickrisp-mach9-limits-nov17.md)
- VeRantyx provides a native‑to‑Metal runtime (VXRuntime) that replaces Wine/D3DMetal overhead, bypassing the need for complex Wine/DXVK/MoltenVK configuration and doubling performance in some games. (src: inbox/SPEEDUP-VERIFIED.md)
- The icetear/x4-crossover-moltenvk-fix repository provides a ready‑made fix that lets X4: Foundations launch under CrossOver on macOS by resolving the  MoltenVK error. "Make X4: Foundations launch under CrossOver on macOS when it dies with: ." (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK can improve game performance on Apple Silicon Macs. (src: inbox/SPEEDUP-VERIFIED.md)
- Fallout: New Vegas runs via DXVK with MoltenVK on macOS, achieving ~60 fps at 2880×1864 high settings on a MacBook Air M3. (src: research-mac-repos-nov20.md)
- Adopt DXMT (Metal‑based Direct3D 10/11 translation for macOS Wine) reduces GPU driver overhead on the M1 Max for D3D 10/11 games (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt Apple’s Game Porting Toolkit 4, which provides the latest evaluation environment and Metal Shader Converter, avoiding runtime Metal shader compilation stutter on the M1 Max (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt MoltenVK‑via‑Vulkan‑SDK‑at‑runtime packaging to use a newer MoltenVK without rebuilding the stack, by copying the SDK‑provided MoltenVK into the .app (src: inbox/SPEEDUP-VERIFIED.md)
- L4D2-launcher bundles a pre‑optimized Wine + DXVK/MoltenVK stack with a Steam‑API bridge for Apple Silicon (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK generates invalid MSL when a struct with four uint members is initialized using a scalar constructor ; replacing with aggregate initialization `SomeStruct{}` lets the shader compile, reproduced on M4 Max and fixing compilation in UTM Venus/wgpu guests. "Replacing only the struct-zero initializer expressions with empty aggregate initialization ( SomeStruct{} ) allowed that extracted compute shader to compile as a Metal library." (src: https://github.com/utmapp/UTM/issues/8016) (src: inbox/SPEEDUP-VERIFIED.md)
- Metal's system shader cache at  persists files between launches when using DXVK/MoltenVK (observed ~7.6 MB on M3 Max, macOS 26), but reuse is unconfirmed; verifying hits could avoid shipping a custom cache. "On my Mac (M3 Max, macOS 26): engine 1.0.1 (DXVK/MoltenVK): $(getconf DARWIN_USER_CACHE_DIR)/org.winehq.wine/com.apple.metal/…/functions*.data , about 7.6 MB, and the files stay on disk between launches (I haven't measured whether they are actually reused)" (src: https://github.com/abduzeedo/mapc-engine/issues/29) (src: inbox/SPEEDUP-VERIFIED.md)
- Measure cold vs warm pipeline compilation with , then build a persistent `MTLBinaryArchive`/VkPipelineCache for AOT compilation; on-demand compiles cause 150–300 ms micro-stutters per frame, while a warm cache covering the map yields 0 compiles and no frame over 25 ms. "With a warm file that covers the map: 0 compiles, no frame over 25 ms." (src: https://github.com/prasys/RunnerRecompiled/issues/21) (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK VK_SEMAPHORE_SUPPORT_STYLE=2 + specialized queue families | Enshrouded issue #2841 shows that setting MVK_CONFIG with VK_SEMAPHORE_SUPPORT_STYLE=2 + SPECIALIZED_QUEUE_FAMILIES=1 reduces GPU frame time from ~140ms to ~60-70ms, and further to ~60ms with minimal resolution.  (src: https://github.com/KhronosGroup/MoltenVK/issues/2841) (src: inbox/SPEEDUP-VERIFIED.md)
- Dynamically allocate MoltenVK presentation semaphores to match swapchain present mode image count, indexing by vkAcquireNextImageKHR result, reducing GPU stalls and improving frame pacing on M1 Max | (src: inbox/SPEEDUP-VERIFIED.md)
- Add present mode selection API/environment variable to switch between FIFO and mailbox present modes at runtime for the MoltenVK backend, reducing tearing and latency on M1 Max | (src: inbox/SPEEDUP-VERIFIED.md)
- Six new open MoltenVK PRs (#2910, #2912-#2916) address memory/robustness (null-handle guards, descriptor pool coalescing, worker-thread autorelease pools, command-pool trimming, VRAM clamp) but none affect game FPS. (src: watch-recheck-nov21.md)
- DXVK via MoltenVK stays smoothest overall for D3D11 games on M1; D3DMetal starts faster but suffers massive stutter in heavy fights, DXMT stutters first few rounds per illgaming CS2 test.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK+MoltenVK cannot compile D3D9FixedFunctionPS shaders causing black screen; wined3d backend (CX_GRAPHICS_BACKEND=wined3d) handles fixed-function natively.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- vkd3d-proton with MoltenVK 1.4 and DXVK enables D3D12 games on M1 by emulating 64-bit atomics on 32-bit halves in the shader translator, bypassing D3DMetal's hardware 64-bit atomic requirement.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- D3DMetal translates DX12 calls directly to Metal, avoiding the Vulkan-to-Metal layer of MoltenVK and reducing overhead.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[moltenvk]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[i64-atomics-apple7]] [[kosmickrisp]] [[moltenvk]] [[shader-compile]]
