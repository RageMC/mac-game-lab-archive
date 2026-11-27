# DXMT shader-IR memory release (NerRobDog fork) — 2026-10-30
- DXMT upstream (v0.80) keeps parsed shader IR resident forever. Fork `NerRobDog/dxmt` adds `d3d11.releaseShaderIR` (default on): IR freed after compile drain, rematerialized from DXBC on pipeline cache miss. OW2 on 16GB M1 Pro: footprint 13GB -> ~4GB, MALLOC_SMALL 9.4GB -> ~80MB, zero swap growth, killcam 22-28 -> ~60 fps.
- Also `dxgi.customVideoMemory` (cap reported VRAM), `DXMT_FRAME_LOG` CSV frame-time logger, MetalFX spatial upscale + `preferredMaxFrameRate` pacing in example config.
- Other fork activity: elseform/dxmt "gamma-2026.09.30" targets macOS 26 (vsync follows D3D11 present interval, reduced DLSS overhead).
- Lesson: stutter on 16-32GB Macs can be memory pressure from the translation layer, not GPU. Check `footprint` before blaming shaders.
- Open: does our ~/dxmt230 tree already free IR? Rebase of 13 commits vs 166 upstream behind. Task queued.

## 2026-10-30 port result
- Our tree (~/dxmt230/dxmt-src @495e7f0) had no releaseShaderIR. Cherry-picked 7 fork commits cleanly (customVideoMemory dbcc231, IR-release ad95248 a3b4470 41a90a0 8285892 68f423f, frame log 9cfc88a) in worktree ~/dxmt230/wt-ir (no rebase needed; cherry-pick onto our base had zero conflicts).
- Built d3d11.dll only: `ninja -C build src/d3d11/d3d11.dll` (full ninja fails: airconv needs real LLVM; worktree needs copies of include/native/directx, external/nvapi, toolchains/wine from dxmt-src). Output: ~/dxmt230/scratch/ir-out/d3d11-ir.dll, patches in scratch/ir-out/patches. Strings confirm releaseShaderIR + DXMT_FRAME_LOG.
- run-all.sh: 47 pass, 2 fail (hidraw-toggle skipped because a game wineserver was running; coverage-measured-vs-paper empty log) - neither touches DXMT.
- NOT verified: in-game footprint with/without (game was running, runner untouched).
