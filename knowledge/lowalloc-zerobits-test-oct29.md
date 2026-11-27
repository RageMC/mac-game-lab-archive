# Low-address (ZeroBits=1) alloc after top-down reservations — 2026-10-29
Test: tools/lowalloc-test/lowalloc.c (8x VirtualAlloc 512MB RESERVE|TOP_DOWN, then NtAllocateVirtualMemory ZeroBits=1 128MB). Motivation: hadron#105/#108 (BELOW, LuaJIT needs <2GiB; top-down reservations exhaust low space).
- Result: PASS on both NotProton runner (crossover-27.0.0.41073-fex) and CrossOver Preview.app wine. Top-down goes 0x1E0000000 downward; 7th/8th alloc land <4GB (0xE0000000, 0xC0000000) but low alloc still succeeds at 0x7E0000 (status 0).
- So no repro of the hadron failure with 4GB of top-down reservations. Not tested: heavier reservations that fill <2GB (e.g. 16+ allocs) or real BELOW/LuaJIT; hadron PR #108 patch not applied/needed on this evidence. Extend the test (more allocs) only if a LuaJIT game fails with "not enough memory".
- Sources: https://github.com/Broyojo/hadron/issues/105

## Underlords vaalloc-fail (run 20261029-100711) — decision
- 12 `allocate_virtual_memory out of memory ... base 0x0` sizes halve 0x80000000 -> 0x00800000 (2GB..8MB): an allocator size-probe stepping down until a reserve fits (Source 2 / tcmalloc style). Game stayed alive (wine_started=True, no early exit) => informational, not a blocker. No FEX/VA limit change tested (no free game slot; a limit change would risk the working launch). Reopen only if Source 2 titles die with "out of memory" after the probe.
- Run 20261029-133503 (wine_started=False, logs={}, classes=[]) was a launch that never reached wine. game-lab.py now adds class `no-launch`, writes launch-tail-<stamp>.log + `log_tail` in the result, and retries once. Test: tests/game-lab-nolaunch-test.sh.
