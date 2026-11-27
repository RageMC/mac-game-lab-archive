# DD2 / Mullion: lock-emulated i64 atomics force tiny dispatch parts (2026-11-09)
- Mullion (main 78509d7) d3d12_pipeline_compute.cpp: a compute pipeline whose 64-bit device atomics take locks
  (Apple7/M1 has no 64-bit atomics) sets groups_work_together; each Dispatch is split into parts of
  GroupsAtOnce(kept=false) = total_lanes_ (4096 on M1 Max) / threads-per-group groups, one dispatch + barrier each.
  Reason in airconv_public.h DeviceAtomics64: Metal promises progress only between SIMD groups of one threadgroup.
- Env MULLION_D3D12_THREADS_AT_ONCE=<threads> overrides the part size (d3d12_device.hpp GroupsAtOnce). MULLION_* env
  must be set with launchctl setenv (NotProton drops it from Steam launch options).
- Offline bench (DD2 054f6c09 shape, lab/2054970/bench): 4096 -> 215.8 ms/dispatch, 16384 -> 54.3, 65536 -> 28.7,
  1048576 -> 17.1; zero wrong words; upstream d3d12_atomic64_pixels / d3d12_atomic64 / d3d12_visibility pass at 1048576.
  Lock table size and lock form make no difference once parts are big.
- The earlier B2 "UMax fast path" patch sat in the groupshared path, not the buffer path DD2 uses: it never ran.
- Offline test recipe: meson setup build64t (same options as build64 + -Denable_tests=true), ninja the test exe,
  copy into bottle mullion-scratch drive_c/ddbench with dxcompiler.dll + dxil.dll, run with the Mullion runner's
  bin/wine --bottle mullion-scratch --cx-app (lab/2054970/bench/run-bench.sh). Needs /opt/homebrew/opt/llvm/bin on PATH
  for llvm-ar; build64's dxgi.dll target fails to link (libc++ regex) but winemetal.so/d3d12core.dll build fine.
Sources: https://github.com/dttdrv/mullion (src/d3d12/d3d12_pipeline_compute.cpp, src/d3d12/d3d12_device.hpp,
src/airconv/airconv_public.h, src/airconv/dxil_converter.cpp), lab/2054970/bench/*.txt

## Correction 2026-11-09 00:25 (same run)
- The numbers above (215.8 -> 17.1 ms) came from Mullion v0.4: the lab bottle mullion-scratch had CX_ROOT =
  ~/Library/Mullion/CrossOver (old v0.4 install). The bottle now points at the DD2 runner (backup
  cxbottle.conf.before-runner-20261109); check the Mullion log shows "atomic64 lock table" to be sure which build ran.
- DD2 runner build (main 78509d7 + lab patches), local AI on CPU only: parts 4096 -> 20.1 ms/dispatch, 1048576 -> 6.3
  (3.2x); 1M parts + lock form: lock 10.4, check 6.3, hibit 4.3 (exact, 0 wrong), racy 2.1 (925 wrong words: unusable).
  Lock table 4096 vs 262144 matters for check (8.8 vs 6.4); hibit needs no table.
- The in-game DD2 A/B used the real runner: title 18.4 -> 25.0 fps, GPU 40.2 -> 21.5 ms (SWEEP-20261109-0000).
- d3d12_atomic64_fallback fails with the lab's 262144-lock table only because the test finds the lock table buffer by
  its expected byte size (TotalLaneCount + 2 words); passes with MULLION_ATOMIC64_LOCKS=4096. Not a runtime bug.
