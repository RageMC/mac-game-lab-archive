# DD2 hot shader 054f6c09 = single i64 UMax (2026-11-08)
- Traced with MULLION_TRACE_SHADER=heavy (set via launchctl setenv; MULLION_* in Steam launch options is dropped) and disassembled with ~/fsr4-mac/tools/bin/dxc -dumpbin: one `dx.op.atomicBinOp.i64` op 7 (UMax), result unused, value (hi<<32)|lo.
- Mullion patch: high-half pre-check skips the lock (lab/2054970/mullion-local-atomic64-fastpath-full.diff). Menu run 27.1 fps vs 15.7 (noisy baseline). Unverified in gameplay.
