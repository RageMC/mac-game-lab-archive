# macOS Wine sync cost and Rosetta trap cost (found 2026-10-29)
- **No ntsync on macOS.** Wine 11 vanilla falls back to wineserver for SetEvent/ResetEvent/ReleaseSemaphore/waits. Hadron#148 (M4 Pro, Endfield/Unity): 55% of game-thread time in server round trips; server sync ~11 us/op vs 0.5 us in-process; wineserver at 53% CPU. Prototype: sync objects in shared memory + os_sync_wake_by_address_any -> 1.7% / 11.5% CPU, visibly smoother. CrossOver has WINEMSYNC=1 (Mach-semaphore based) so CX/NotProton likely avoid this; vanilla Wine 11 builds (Hadron, Brandy, Calimocho, Gcenx) do not (Brandy: ESync/MSync no effect on Wine 11).
- **Rosetta trap cost.** Calimocho#10 (FH6, M5 Max): game raises ~12k deliberate illegal-instruction exceptions/s; each costs ~41 us under Rosetta (25 us kernel Mach exception, 16 us handler) vs few us native. One process-wide Rosetta exception-server thread (com.apple.rosetta.exceptionserver, prio 31) services all traps; starves when threads > cores. Boosting its priority did NOT fix FH6 hitches (~1.1 s period, 100-500 ms frames). Hypothesis: periodic serial fault-heavy job (self-modifying-code faults). Probe: XODUS_TRAPCOUNT=1 counts SIGILL/SEGV/BUS. Same theme: THE FINALS zzoko#2 exceptions -> low fps.
- **Steam black window on vanilla Wine 11 mac driver**: wrap steamwebhelper.exe with --disable-gpu --in-process-gpu --disable-direct-composition (Brandy, Carafe).
- CX in custom bottle folder: set CX_BOTTLE_PATH; launchd kills wine children of short-lived launchers (FH2 Port PR#2).
- Open: does CX Wine's MSync get used by Enshrouded runs here (check WINEMSYNC env, wineserver CPU during play)?

## Measuring wineserver CPU (note 2026-10-29)
- Use `pgrep -x wineserver`; `pgrep -f '[w]ineserver'` also matches the queue runner's `tail -F ...wineserver-cpu...jsonl` and gives a false positive.
- Measurement not yet done (no game was running); threshold: >40% wineserver CPU with msync off -> test WINEMSYNC=1 and compare fps.
