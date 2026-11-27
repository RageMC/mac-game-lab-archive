# FEX 32-bit (WoW64) on Darwin: sogen #1690/#1683 vs NotProton (2026-10-30)
- RESULT: no NotProton test run - game was running (pgrep wineserver 28327/28334), Wine untouched. No address-claim failure observed or reported. Not comparable by diff: NotProton FEX is binaries only (see fex-darwin-double-pop-smc.md).
- sogen = standalone Windows user-mode emulator using FEX as a backend lib, guest shares host address space. NOT Wine/CX; different problem.
- #1690 (JackTYM): backend used to throw for WoW64 on macOS. Now backs guest low 4GB with a separate host window (as Linux/Android already did) because Darwin __PAGEZERO makes low 4GB unmappable at own host address; Apple paths keep per-4KB page shadow, window base host-page(16KB) aligned; reserved_host_ranges stops reporting low 4GB as PAGEZERO.
- #1683 (merged 2026-10-30): host claim (mach_vm_allocate no-overwrite, KERN_NO_SPACE) lost race -> new host_memory_collision, allocator re-picks base / rolls back fixed addr.
- Why it likely doesn't apply to NotProton: CX Wine WoW64 runs 32-bit code via xtajit64/libwow64fex inside a 64-bit Wine process; Wine (not FEX) owns address-space layout, so sogen's window/re-pick logic has no counterpart. Whether CX's Wine mac loader shrinks __PAGEZERO is unverified here.
- To test later (game closed): build 32-bit mingw exe that VirtualAllocs at fixed <4GB addresses + prints pointers; run via runner crossover-27.0.0.41073-fex (see fex-popsmc-run.sh for launch method); then a known 32-bit game.
- Sources: https://github.com/momo5502/sogen/pull/1690 https://github.com/momo5502/sogen/pull/1683
- 2026-10-30 04:16 re-attempt: still skipped, wineserver running (28327 28334 ). Test remains pending; run when game closed.
