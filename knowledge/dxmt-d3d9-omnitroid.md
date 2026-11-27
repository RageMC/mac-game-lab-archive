# OmniTroid/dxmt: native D3D9 on DXMT (found 2026-10-30)
- Hard fork of 3Shain/dxmt; adds src/d3d9 (d3d9.dll) on DXMT core (CommandQueue, Presenter, argument buffers) + SM1-3 decoder in airconv + fixed-function IR generator keyed by FF state hash. 8 phases done; D3D8 later via d8vk-style layer.
- Rationale: wined3d poor on macOS GL 4.1; DXVK can't run on upstream MoltenVK/KosmicKrisp (no geometryShader); DXVK-macOS frozen at 1.10.3; D3DMetal has no D3D9.
- Status 10-29: Wine conformance failures visual 6, device 46, d3d9ex 10, stateblock 0. Missing: shared resources, D3DFMT_A1, D3D9On12. NOT yet tested on a real game. Expect first-run PSO stutter (70-100 ms/pipeline).
- Tests: tests/d3d9/run.sh, winetest.sh (Wine's own d3d9 suites vs DXMT), airconv_d3d9 per-pixel GPU vs Python reference. Built on CX26.3 Wine fork OmniTroid/wine.
- Metal findings (METAL_NOTES.md): sample_compare on Depth32Float_Stencil8 returned 0 (shader-side compare used); lodBias sampler property only macOS 26+; gather order (x0,y1),(x1,y1),(x1,y0),(x0,y0); pixel centers +0.5 viewport shift; depthClipMode Clamp for pretransformed draws; float depth-bias rule 2^(e-23) done in PS; fragment inputs with no vertex output fail PSO creation.
- Competing D3D9 paths: d9mt (neo773/jdrly), Mullion D3D9-over-D3D11, wined3d. Worth A/B on 32-bit titles.
- Upstream DXMT forbids AI-written code, so this fork stays separate.

## Local build (2026-10-30)
- Clone: ~/src/dxmt-omnitroid/dxmt (HEAD 021c928, depth 50, submodules). Local only, never share.
- Both builds OK, no source edits: `meson setup --cross-file build-win64.txt -Dnative_llvm_path=~/scratch-d9mt/src/toolchains/llvm-x86_64 -Dwine_install_path=~/dxmt230/dxmt-src/toolchains/wine -Denable_d3d9=true -Denable_tests=true build --buildtype release` (+ build32 with build-win32.txt, no llvm arg). Wine 8.17 install tree is enough (needs lib/wine/{x86_64,i386}-windows/libwinecrt0.a); ~/src/cxsrc/sources/build64 is NOT (no PE libs, winecrt0 not found).
- Outputs: build/src/d3d9/d3d9.dll, build/src/winemetal/{winemetal.dll,unix/winemetal.so}, build32/src/d3d9/d3d9.dll, build32/src/winemetal/winemetal.dll.
- Not run: CK3 wineserver was active (pid 28327, started ~3 h earlier), so tests/d3d9/run.sh (uses OmniTroid/wine CX26.3 fork via toolchains/wine-cx, run.sh rsyncs a wine install) and any bottle/game test were skipped.
- 2026-10-30 later run: still blocked, CK3 wineserver (launcher open -W + wineserver-arm64) running 3h20m. Nothing run. Re-queued as tasks/20261030-1200-dxmt-d3d9-tests-ab.md.
