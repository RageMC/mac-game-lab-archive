---
type: tool
title: DXMT (D3D10/11 -> Metal): Part
aliases: ["dxmt-part"]
tools: ["crossover", "dxmt", "mullion", "notproton"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/dxmt.md", "knowledge/crime-scene-cleaner-1040200.md", "knowledge/game-lab-preflight.md", "knowledge/dxmt-probe-tests.md", "knowledge/dxmt-runeon-backports-resizetarget.md", "knowledge/jdrly-dxmt-gw2-perf-fork.md", "knowledge/dxmt-shader-ir-memory-ow2-fork.md", "knowledge/dxmt-forks-d3d12.md"]
---
# DXMT (D3D10/11 -> Metal): Part

## Current
- PR #255 (DXIL part 6, "SM 6.0 mostly done") still OPEN as of 2026-11-04, head 21ee46e3 ("PR #255 (DXIL part 6, "SM 6.0 mostly done (src: knowledge/dxmt.md)
- Issue #230 UE5 -dx11 assert (~18 s in, `FD3D11DynamicRHI::PollQueryResults` "GetValue() on an unset TOptional"): DXMT lets later EVENT query finish while earlier TIMESTAMP is S_FALSE, GPU clock calibration fails 10/10 ("#230 UE5 -dx11 assert (~18 s in, `FD3D11DynamicRHI::PollQueryResults` "GetValue() on an unset TOptional (src: knowledge/dxmt.md)
- Deadlock with `CX_GRAPHICS_BACKEND=dxmt` gives audio but black screen (NotProton #264) (src: knowledge/dxmt.md)
- DXMT's default `kSwapchainLatency = 1` serializes CPU and GPU by forcing the render thread to wait for the previous GPU frame to complete. (src: knowledge/crime-scene-cleaner-1040200.md)
- Upstream 3Shain/dxmt main still contains `kSwapchainLatency = 1` in its swapchain source files with no upstream commit changing it. (src: knowledge/crime-scene-cleaner-1040200.md)
- D3D11 device creation failures are fixed in DXMT by setting the `CX_GRAPHICS_BACKEND=dxmt` launch option. (src: knowledge/crime-scene-cleaner-1040200.md)
- DXMT's detailed performance HUD showing Commit/Sync/Encode metrics is only compiled when built with the `DXMT_DEBUG` flag. (src: knowledge/crime-scene-cleaner-1040200.md)
- DXMT shader cache `DXMT_SHADER_CACHE_PATH` did not take effect in a 2026-11-03 17:12 re-check (default-path DB opened instead), so per-game cache reset remains unimplemented pending proof the env var reaches the game (src: knowledge/game-lab-preflight.md)
- A 2026-11-03 16:22 probe setting `DXMT_SHADER_CACHE_PATH=/tmp/dxmt-probe-dir` produced no `shaders_*.db` and logged a Metal cache path failure; cause unresolved ("Probe (2026-11-03 16:22, 1022310, one 150 s run, DXMT_SHADER_CACHE_PATH=/tmp/dxmt-probe-dir set through the Steam launch option): no shaders_*.db appeared in that dir, in DARWIN C/dxmt, or in any new file under the DARWIN cache. ... The run log has \"Failed to set Metal cache path, fallback to system default\ (src: knowledge/game-lab-preflight.md)
- DXMT shader cache location and controls (3Shain/dxmt @495e7f0): disabled by `DXMT_SHADER_CACHE=0`, defaults to `$(getconf DARWIN_USER_CACHE_DIR)/dxmt/<exe name with ext>/shaders_<metalver>.db` (sqlite, WAL), and `DXMT_SHADER_CACHE_PATH` must be absolute (used as a directory, not in the bottle) (src: knowledge/game-lab-preflight.md)
- Mullion v0.4 on M1 Max: "Works on M1 Max: D3D12 device creation (FL via d3dprobe64 `12`) and D3D11 device (adapter "Apple M1 Max (src: knowledge/dxmt-probe-tests.md)
- Mullion v0.4 d3d12caps shows DXMT max feature level 12_0 on M1 Max: (src: knowledge/dxmt-probe-tests.md)
- Mullion v0.4 conformance: (src: knowledge/dxmt-probe-tests.md)
- CX Preview bundled DXMT version used in testing: "Backend: CX Preview bundled DXMT (v0.80-279-g8f06be3, not plain v0.80)". (src: knowledge/dxmt-probe-tests.md)
- Reentrant ResizeTarget hang is resolved in the custom fork build. (src: knowledge/dxmt-runeon-backports-resizetarget.md)
- Bundled CrossOver DXMT still fails the reentrant ResizeTarget test. (src: knowledge/dxmt-runeon-backports-resizetarget.md)
- Previous hang reports were caused by using outdated DLL files. ("The earlier "ours (src: knowledge/dxmt-runeon-backports-resizetarget.md)
- The custom fork is synchronized with upstream main commit 3b252590. (src: knowledge/dxmt-runeon-backports-resizetarget.md)
- D3D11 probe survives invalid draws without crashing on both builds. (src: knowledge/dxmt-runeon-backports-resizetarget.md)
- A hand-port of jdrly/dxmt performance patches (#26 timestamp, #27 MAP_FAST) onto OmniTroid/dxmt main (021c928) was built but not yet A/B tested in a game on 2026-10-30. (src: knowledge/jdrly-dxmt-gw2-perf-fork.md)
- `DXMT_TIMESTAMP_MODE` controls GPU timestamp query handling to avoid render-pass splits (e.g., ~34 timestamp queries/frame in GW2 at 3840x2160 on M-series); in the 2026-10-30 hand-port, (src: knowledge/jdrly-dxmt-gw2-perf-fork.md)
- `DXMT_MAP_FAST` reduces Map/Unmap overhead (GW2 measured at 14,400 Map calls/frame via UpdateSubresource on default buffers); in the 2026-10-30 hand-port, (src: knowledge/jdrly-dxmt-gw2-perf-fork.md)
- Frame latency and command chunk tuning can affect wait behavior in DXMT: (src: knowledge/jdrly-dxmt-gw2-perf-fork.md)
- The same fork also introduces `dxgi.customVideoMemory` to cap reported VRAM, `DXMT_FRAME_LOG` for CSV frame-time logging, MetalFX spatial upscale, and `preferredMaxFrameRate` pacing in its example config (src: knowledge/dxmt-shader-ir-memory-ow2-fork.md)
- A separate elseform/dxmt fork tagged "gamma-2026.09.30" targets macOS 26, making vsync follow the D3D11 present interval and reducing DLSS overhead ("Other fork activity: elseform/dxmt "gamma-2026.09.30 (src: knowledge/dxmt-shader-ir-memory-ow2-fork.md)
- Stutter on 16–32 GB Macs often stems from translation-layer memory pressure, not the GPU; check `footprint` before blaming shaders (src: knowledge/dxmt-shader-ir-memory-ow2-fork.md)
- The local ~/dxmt230/dxmt-src tree (commit 495e7f0) lacked releaseShaderIR; 7 fork commits were cherry-picked cleanly (customVideoMemory dbcc231, IR-release ad95248 a3b4470 41a90a0 8285892 68f423f, frame log 9cfc88a) into worktree ~/dxmt230/wt-ir with zero conflicts (src: knowledge/dxmt-shader-ir-memory-ow2-fork.md)
- Building only d3d11.dll via `ninja -C build src/d3d11/d3d11.dll` succeeds (full ninja fails because airconv needs real LLVM; the worktree requires copies of include/native/directx, external/nvapi, toolchains/wine from dxmt-src), producing ~/dxmt230/scratch/ir-out/d3d11-ir.dll with patches in scratch/ir-out/patches; strings confirm releaseShaderIR and DXMT_FRAME_LOG (src: knowledge/dxmt-shader-ir-memory-ow2-fork.md)
- McKack/overpass-runtime D3D12 query fixes: 0015 avoids UE D3D12 fatal `E_NOTIMPL` on timestamp frequency and 0018 implements real occlusion/timestamp queries (pipeline/SO stats still zero); bundled DXMT 8f06be3 has neither. (src: knowledge/dxmt-forks-d3d12.md)
- willfaust/dxmt "Madeira" (pushed 2026-10-29) merged 172 upstream commits (Apr-Oct 2026) including D3D12, adds a D3D9 front-end (ARM64EC x64 d3d9.dll), MetalFX/DLSS via vkd3d-proton swapchain/Vulkan and PSO warm-up with binary archives. (src: knowledge/dxmt-forks-d3d12.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dxmt]]
Related: [[crossover]] [[dxmt]] [[mullion]] [[notproton]] [[shader-compile]]
