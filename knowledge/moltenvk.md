# MoltenVK (updated 2026-10-28)
Vulkan-on-Metal layer; local Enshrouded-tuned build = nivogli `enshrouded-v19` + cherry-picked upstream fixes + own fixes, installed into CrossOver Preview and NotProton runners.

## Current state
- Upstream KhronosGroup/MoltenVK: latest release v1.4.2 (2026-07-24); main 5189f8de (10-27); nothing merged since 10-13; maintenance mode (deprecation notice PR #2874 merged 10-13). Issues seen up to #2893.
- nivogli/MoltenVK `enshrouded-v19` @ 96793f1d (unchanged 10-28). Local HEAD seen 1759aaea; local commit 4c9e0d08 (#2886) swept ~17 already-modified files (split if wanted). Nothing pushed (user declined sharing).
- Env switches: MVK_PERF_OPTIMIZE_PRECISE_MATH (3bf6ffe6, on), MVK_CONFIG_FAST_MATH_ENABLED, MVK_PERF_FAST_TRANSCENDENTALS, MVK_PERF_ICOUNT_MAX_DRAWS=128, MVK_PERF_TESS_INDIRECT_VERTS=262144, MVK_PERF_ICOUNT_NO_RAISE (test), MVK_CONFIG_USE_RESIDENCY_SETS (new, default 1). Per-game gating `mvkPerfIsEnshrouded()` (SteamAppId 1203620 / enshrouded.exe) in Utility/MVKEnvironment.h.
- In nivogli branch already: #2891 (71bf4b4e), #2892 (a6289be3 "Tessellation C7"), C2 compute barriers in encoder (49a7b097, fix 2babf427), 72a4ac8a barrier merge (merged 10-27).

## Known bugs and fixes
Status key: FL=fixed-locally, M=merged upstream commits locally, O=open.
- Oversized textures aborting Metal (2D/cube >16384, 3D >2048, layers >2048): FL; clamp + view/copy/clear bounds. Test limits: stock 7/7 crash, new 0.
- #2873 (clear-attachments leaves descriptor sets unbound; black textures) M (2 commits); #2889 (descriptor buffer index) M; #2887 (2D view of 3D image recreated MTLTexture; also #2885) M.
- #2860 (retain refs after timeline/VkEvent wait) applied uncommitted; CPU cost small.
- #2822 skipped (bindMetalResources already rebinds); #2871 skipped (review flagged High issue; only if DEVICE_LOST); #2875 emulator-only.
- #2892 tess scratch 28 GB in Blueprints menu: already in branch. #2891: in branch.
- #2893 proposal (+33% FPS 27.5->36.6 with #2891, opt-in env MVK_CONFIG_COMPUTE_BARRIERS_IN_ENCODER/CONCURRENT_DISPATCH): O, no patch posted. C2 partial equivalent in branch; risk = occasional flicker.
- #2890 (residency set eviction cliff ~13.7 GiB on 24 GB, 2.3-2.9 vs 8.7 fps) + #2884 (residency lock hang under vkd3d, D2R): switch MVK_CONFIG_USE_RESIDENCY_SETS=0 added (struct padding const set 4->0); info log (MVK_CONFIG_LOG_LEVEL=3) prints "Residency set allocated size passed N GiB" (untested). Lock not changed. Alt: VKD3D_CONFIG=virtual_heaps.
- #2879: query pools already safe (c0af3a56); command pool UAF in getTempMTLBuffer FL (retain pool until handler).
- #2876 (device lost freeing SHADER_DEVICE_ADDRESS buffer in flight): FL in encodeGPUAddressableBuffers; repro NOT run (no glslangValidator).
- #2886 (tess gl_PrimitiveID not per-instance): FL; SPIRV-Cross patch ~/src/spirv-cross-instance-primid.patch (option instance_relative_patch_id) + tessParams.patchesPerInstance; `run.sh tess` 2/2 (stock 1/2). Indirect tess draws untested. Do NOT run fetchDependencies for SPIRV-Cross without re-applying patch.
- #2883 (pass-through tess draws nothing, D2R): not reproduced; vkd3d patch 0002 bypasses HS/DS.
- #2864 (query reset marks later queries available) FL; #2881 (MSAA depth<->color copy sizes x samples) FL; neither reproduced by test (stock passes msaa.c). #2880 (D32S8 one-aspect copy) O, needs aspect-aware path. #2882 robustBufferAccess O, no patch.
- #2878 (debug callback overwrites VkDevice loader word): FL via getVkHandleForReport(); test dbgmagic.c stock CLOBBERED/new intact.
- #2573 (vkGetDescriptorSetLayoutSupport ignores update-after-bind): FL; dsl.c UAB 262144 images now supported.
- allquixotic 90d09291 (adaptive indirect cap sticks on reused cmd buffers): ported uncommitted; reuse.c old stuck at 128, new recovers in ~4 submits.
- Not fixed (from allquixotic audit): shader-cache UUID ignores math flags (C12/C15; stale cache after toggling); stats buffers process-global; max-draw stat measured after cap; tess budget truncation permanent; no GPU repro for secondary-cb hoisting.
- Harmless logs: "Metal does not support disabling primitive restart" (11x/session); "Could not allocate 513,802,240 bytes" (Wine reservation retry); tests print "Could not compile command shaders"/MTLCompilerService unreachable on every build incl. stock.
- #2840 shader compile crash: fixed upstream/closed. Skipped nivogli 7a292cce, df4014be (tess sizing; conflicts with MVKPerfTess.h).

## Local setup
- Source ~/src/MoltenVK-enshrouded. Build: `cd ~/src/MoltenVK-enshrouded && DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer make macos` (incremental 2-5 min) -> Package/Release/MoltenVK/dynamic/dylib/macOS/libMoltenVK.dylib (universal).
- Tests ~/src/mvk-tests: `./run.sh limits` (8/8), `xfer` (12-15 OK, stock 5/9), `tess` (2/2), plus msaa, dbgmagic (needs MVK_CONFIG_PERFORMANCE_LOGGING_INLINE=1 MVK_CONFIG_LOG_LEVEL=4), reuse, dsl. Compile: `clang -arch arm64 -I MoltenVK/include -I External/Vulkan-Headers/include test.c libMoltenVK.dylib`; shaders via ~/fsr4-mac/tools/bin/dxc.
- Deploy: copy dylib to ~/Library/Application Support/mvk-perf/libMoltenVK.dylib then `~/mvk-perf-install.sh` (skips if wineserver running; `--restore` = stock; log mvk-perf/install.log). Covers CX 26.3 lib64/, Preview lib/{x86_64,aarch64}/, all NotProton runners. LaunchAgent local.mvk-perf-reapply reruns it.
- Backups ~/src/libMoltenVK.prev-*.dylib (prev-night, -night2, -pre-upstream-fixes, -pre-2860, -pre-residency-switch, -pre-cmdpool-retain, -pre-psb-retain, -pre-primid, -pre-2864-2881, -pre-2878, -pre-reuse-fix, -pre-uab-support). Patch ~/src/enshrouded-local-fixes.patch (= git diff 08e692dc^); upstream picks in ~/src/upstream-fixes-*/. Notes ~/src/NIGHT-REPORT.md.
- Perf logging env via launchctl (MVK_CONFIG_PERFORMANCE_TRACKING etc.); off: `launchctl unsetenv MVK_CONFIG_PERFORMANCE_TRACKING`.

## Open questions
- No in-game play test of any build since 10-27 (user must play ~5 min; look for flicker, black textures, crashes, Metal "texture destroyed while in use").
- Does residency set approach 13.7 GiB on 64 GB? #2893 patch posted? KosmicKrisp vs MoltenVK long term.

## Key links
https://github.com/KhronosGroup/MoltenVK/issues/2841 Enshrouded perf thread
https://github.com/KhronosGroup/MoltenVK/pulls upstream PR list
https://github.com/nivogli/MoltenVK/commits/enshrouded-v19 base branch
https://github.com/allquixotic/MoltenVK/blob/enshrouded-v19-audited/Docs/Enshrouded-v19-audit.txt audit of v19
https://github.com/allquixotic/MoltenVK/commit/90d09291a422 reuse fix

## metalsharp VKD3D-Proton-MacOS MoltenVK (tested 2026-10-28, v4.5)
- Base KhronosGroup main 5189f8de + dttdrv branches + ~120 own commits (log: patches/moltenvk/metalsharp-vkmt.log in github.com/metalsharp/VKD3D-Proton-MacOS). Not nivogli/allquixotic. Probe d3dprobe64.exe: D3D12 device + D3D11 FL11.0 OK on M1 Max in scratch prefix ~/sandbox/vkd3d-metalsharp-test. Has residency-set count fix (f799fa19), open-ended variable-count arg buffers (7189d350), concurrent dispatch (0824f472); no residency toggle, no #2890 fix. Details in ~/src/GAME-COMPAT.md.
- Running x86_64 CX Preview wine on a custom prefix: call lib/wine/x86_64-unix/wine directly with WINESERVER=bin/wineserver-x86 exported.

## highball-engine patch port (2026-10-31)
- 0014 (round up dstExtent /= srcBlockExtent, compressed->uncompressed copy, MVKCmdTransfer.mm ~193): ported uncommitted, built in ~/src/MoltenVK-build-0014, limits/xfer/tess/msaa/reuse/dsl pass; no BC non-multiple-size test exists. Deployed; backup ~/src/libMoltenVK.prev-pre-0014.dylib.
- 0001 (descriptor rebind after helper cmds bind buffers idx 0-5): judged covered by #2873/#2822 analysis (bindMetalResources rebinds, state tracker invalidates implicit buffers); not verified against patch text (not available locally).
