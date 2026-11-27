# rkutyna/titanfall2-mac: DXMT fault list vs our fork (2026-10-31)
Source: github.com/rkutyna/titanfall2-mac docs/findings/dxmt-faults.md (fork tf2 @ upstream e94c312). Their rule: note, don't report upstream (maintainer refuses AI work). Same for us: nothing is shared.
Most entries (C*, B3, B4, D1-D2, D5-D8) are native-build (no Wine) only -> irrelevant to our Wine bottles.
Still present in our OmniTroid fork (checked by grep 2026-10-31) and relevant on the Wine path:
- A1 unhandled dxbc instruction: release prints to llvm::outs and drops the op (dxbc_instructions.cpp:2105). Silent wrong output.
- A4 Failed to create PSO / shader: ERR logged, draw still recorded (d3d11_pipeline.cpp:102).
- A9 MapOnDefaultBuffers/Textures = TRUE but Map of default usage returns E_INVALIDARG (d3d11_inspection.cpp:82,94). Games trusting the cap break.
- A10 CheckMultisampleQualityLevels ignores format; 8x unsupported.
- B1 UNIMPLEMENTED aborts (20 sites in our fork): deferred ExecuteCommandList, tiled resources, UpdateSubresource into staging, BC<->other copies with staging side.
- D4 swapchain Windowed=FALSE believes fullscreen on failure (d3d11_swapchain.cpp:202 FIXME).
- C6 aligned_malloc arg order wrong (wsi_platform_darwin.cpp:6) - harmless (i386-only callers).
Known upstream: A8 pure virtual call = DXMT #231 (closed). A9/B1/A4 have no open upstream issue found (searched 3Shain/dxmt 2026-10-31); open issues #204 #229 #246 #141 unrelated.
Repro task queued: tasks/20261031-0800-dxmt-fault-repros.md

## Repro results (2026-10-31, fork on M1 Max, scratch bottle `probe`, CX Preview)
Probe: ~/src/dxmt-omnitroid/dxmt/tests/repro/fault_probe.c + run_fault_probe.sh (a9|a10|d4|b1). Test line: dxmt-fault-probe in tests/tests.list. Nothing shared upstream.
- **GOTCHA**: the fork's build/src/d3d11/d3d11.dll carries the "Wine builtin DLL" DOS-header marker, so Wine silently loads CX's bundled DXMT instead of the file even with d3d11=n,b (module path still prints the override path; mapped SizeOfImage reveals it). run_fault_probe.sh blanks the marker. Earlier "override loaded" claims that never checked the module size may have tested the bundled DXMT.
- A9 CONFIRMED: caps MapOnDefaultBuffers/Textures=1, Map(WRITE) on DEFAULT buffer/texture -> E_INVALIDARG. FIX applied (uncommitted): both caps FALSE in d3d11_inspection.cpp; probe now "ok/consistent". Not A/B'd in a game (Map-on-default path in games is rare; honest cap = they fall back to UpdateSubresource/staging).
- A10 CONFIRMED + worse: BC1/RGB9E5 report 4x quality=1 and creating BC1 4x aborts the process (Metal descriptor validation: compressed format with sample count>1). FIX applied (uncommitted): d3d11_device.cpp CheckMultisampleQualityLevels1 returns 0 levels for BC1-7 and R9G9B9E5.
- A4 (source-confirmed, no runtime repro): on newRenderPipelineState failure the set-PSO is skipped (d3d11_context_impl.cpp:4734/4780/4836), draw still encoded with last_pso (stale; if none set, Metal asserts). A bad shader fails at CreateXShader (garbage bytecode) before PSO, so a PSO-only failure cannot be forced from a small test. Skip-draw patch NOT made: the draw is emitted separately from the PSO lambda; needs a flag on the encoder. Queue item if a game logs "Failed to create PSO".
- A1 (source-confirmed): dxbc_instructions.cpp:2105 default case: assert compiled out (-DNDEBUG), prints to llvm::outs, returns InstNop. Needs hand-built DXBC with valid checksum to repro; not done.
- D4: Windowed=FALSE under Wine -> GetFullscreenState hr=0 fullscreen=1, GetDesc.Windowed=0. Consistent here; the bug (believes fullscreen after a failed switch) needs a failing mode switch, not reproducible headless.
- B1: deferred CreateDeferredContext/FinishCommandList/ExecuteCommandList IMPLEMENTED in our fork (survived). UpdateSubresource into a STAGING buffer still aborts (UNIMPLEMENTED "update buffer: staging", d3d11_context_impl.cpp:1242, rc=3). Not patched (needs GPU-fence-safe CPU copy). UNIMPLEMENTED counts: impl 12, device 4, def 2, imm 1.
