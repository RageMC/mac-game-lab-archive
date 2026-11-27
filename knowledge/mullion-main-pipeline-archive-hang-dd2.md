# Mullion main: pipeline-archive hang (DD2, M1 Max) + local build recipe — 2026-11-06

## Finding
- Mullion main 78509d7 (2026-11-05) on M1 Max / macOS 27.2 / Rosetta: Dragon's Dogma 2 froze on "Compiling shaders..."
  for 25 min (progress bar still; shader DB stopped growing after 2 min; DD2 ~50% of one core; HUD GPU 0 ms).
- `sample <pid>`: 6 threads stuck for 44/44 samples in _MTLDevice_newRenderPipelineState (winemetal.so) ->
  AGX createRenderPipeline -> MTLCompiler compileFunctionRequest -> MultiLevelBinaryCache::getElement ->
  -[_MTLBinaryArchive getBinaryDataForKey:] -> dispatch_sync waiting for the archive's queue. No thread owned it;
  no mullion-archive-thread alive.
- Source: Mullion PR #154 "d3d12: keep pipelines across launches in a per-program archive" (MTLBinaryArchive at
  <cache>/mullion/<exe>/pipelines_<metal>.metallib; lookup with fail_on_binary_archive_miss, then add + serialize).
- Local fix: archive off unless MULLION_PIPELINE_ARCHIVE=1 (patch: lab/2054970/mullion-local-archive-off.patch).
  With it DD2 compiles (cache 187->281 MB), reaches title, main menu, save-slot screen; 25 min, no crash, 25.8 fps avg.
  Test: tests/mullion-archive-off-test.sh. Root cause of the queue deadlock still open (APPROACHES D).

## Not a bug
- "GetResourceAllocationInfo: texture ... is refused" / "PopulateWMTTextureInfo: E_INVALIDARG": the game asks 4 KB
  alignment for textures whose top mip is >64 KB. D3D12 forbids it; vkd3d-proton refuses the same way
  (libs/vkd3d/resource.c d3d12_resource_validate_texture_alignment). Apps re-ask at 64 KB. Log noise only.

## Build Mullion locally (x86_64, for the Rosetta runner)
- ~/src/mullion-main; PATH+=~/src/scratch-arm64ec/llvm-mingw/bin;
  `meson setup build64 --cross-file build-win64.txt -Dnative_llvm_path=~/scratch-d9mt/src/toolchains/llvm-x86_64
  -Dwine_install_path=~/dxmt230/dxmt-src/toolchains/wine --buildtype release --prefix $PWD/install; meson install -C build64`
  (~10 min first time). Outputs install/x86_64-windows/{d3d10core,d3d11,d3d12,d3d12core,dxgi,winemetal}.dll +
  install/x86_64-unix/winemetal.so. Copy into runners/crossover-27.0.0.41073-mullion/CrossOver/lib/dxmt/ (nvapi64/nvngx
  stay from v0.5a2). v0.5a2 backup: ~/claude-queue/backups/mullion-v0.5a2-x86_64-20261106.
- Debug: README Settings (MULLION_LOG_PATH, MULLION_TRACE_*), docs/DEBUGGING.md (hang = winedbg + sample;
  flight recorder ~/Library/Logs/Mullion/<exe>.flight; MULLION_DIAG=profile + tools/mullion-diag).

## Likely root cause + fix candidate (2026-11-07)
- Mullion PR #175 (open, 2026-11-06, head ab5dad1, https://github.com/dttdrv/mullion/pull/175): Metal's in-memory copy of a
  loaded MTLBinaryArchive grows with the square of its pipelines (4,000: 6 s load, 13.9 GB; God of War Ragnarok sat >30 min
  in Metal's loader); Metal also refuses to serialize an archive again once a new pipeline reuses a vertex function it
  holds. Fix: shards of 32 pipelines, each written once (pipelines_<metal>_<N>.metallib); lookup count uint8 -> uint16
  (winemetal.h struct change: rebuild BOTH x86_64-windows dlls and x86_64-unix/winemetal.so).
- Installed 2026-11-07 03:37 on the DD2 Mullion runner: main 78509d7 + PR #175 + local switch (archive ON unless
  MULLION_PIPELINE_ARCHIVE=0; lab/2054970/mullion-local-archive-switch-pr175.patch). Build gotcha: put llvm-mingw first in
  PATH or ninja picks Homebrew x86_64-w64-mingw32-gcc ("unrecognized option -fblocks"). Incremental ninja -C build64: 72 s.
- Mullion config without Steam launch options: $PWD/mullion.conf (game dir) or MULLION_CONFIG_FILE (src/util/config/config.cpp).

## ROOT CAUSE PROVEN (2026-11-07 04:15): serialize faults inside a unix call; Wine unwinds past dispatch_sync
- PR #175 (shards) did NOT fix DD2: hang reproduced twice (40 and 498 shards, then frozen).
- Release winemetal.dll ignored unix-call status. Local patch (lab/2054970/mullion-local-unixcall-fault-log.patch) logs
  each non-zero status to /tmp/mullion-unixcall-faults.log: unix call 0x71 _MTLBinaryArchive_serialize -> c0000005 on
  the archive writer thread, the exact minute shards froze. Wine's handle_syscall_fault (ntdll/unix/signal_x86_64.c)
  returns the code from the syscall and drops the unix frames, so Metal's dispatch_sync on the archive's serial queue
  never unlocks; every later pipeline lookup (-[_MTLBinaryArchive getBinaryDataForKey:]) blocks forever.
- General lesson: ANY Metal fault inside a winemetal unix call can leave a GCD queue/lock held -> later hangs, not crashes.
  Keep the fault log in lab builds. Unix call numbers = index in __wine_unix_call_funcs (winemetal_unix.c).
- Debugging DD2 under Rosetta: winedbg attach terminated the game; lldb attach left a Rosetta debugserver and new
  Rosetta translations hung (state U) until restart. Use `sample` + flight dumps + the fault log instead.
- Rosetta-hung workaround for building Mullion: arm64 winebuild (~/src/scratch-arm64ec/build-base/tools/winebuild) swapped
  into build64/build.ninja.

Sources: https://github.com/dttdrv/mullion (PR #154, PR #175, src/d3d12/d3d12_device.cpp, docs/DEBUGGING.md),
https://github.com/HansKristian-Work/vkd3d-proton/blob/master/libs/vkd3d/resource.c,
https://www.dragonsdogma.com/2/en-us/topics/update/ , https://game8.co/games/Dragons-Dogma-2/archives/448553
