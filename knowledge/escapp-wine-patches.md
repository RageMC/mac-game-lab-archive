# EscApp-Runtime Wine patches (2026-10-29)
Source: https://github.com/Zig1375/EscApp-Runtime (releases wine-11.20-10..12, 28 Oct 2026). Wine 11.20 x86_64 under Rosetta, new WoW64, MoltenVK 1.4.2, libs from Gcenx 11.18.
Patches worth reusing (patch files in wine/patches/ on GitHub):
- 0003 osync: macOS in-process sync (events/semaphores/mutexes in shared memory, os_sync_wait_on_address, macOS 14.4+). Enable with WINEOSYNC=1 on wineserver. Claims 9-26x faster than stock wineserver sync on their benchmarks. Builds on Wine 11 `inproc_sync` (Linux ntsync interface). Candidate alternative to msync for CPU-bound games.
- 0002 wow64cpu far-return instead of far-jump (random 32-bit crashes ~1 in 4 starts under Rosetta) - same problem as WineHQ 60494, see ffxi-32bit-rosetta-x87-notes.md.
- 0001 export macdrv_functions for DXMT ("Failed to create metal view" otherwise). 0010/0011 let D3DMetal run its macOS code from Windows threads (__wine_unix_call). 0012/0013 xinput first-call and Cocoa handshake races. 0004/0005 stretchable fixed-size windows / multi-display.
- 0006 FSEvents for ReadDirectoryChangesW; 0007 persistent NCrypt keys; 0009 ACLs in xattrs - these make Epic Games Launcher install/sign-in work.
Open: does osync apply to CrossOver's Wine 11 base / NotProton? Is it faster than msync in an owned CPU-bound game?

## Result of test (2026-10-29)
- Release SHA verified. tests/sync/run.sh on M1 Max: osync 9-23x faster than stock wineserver sync, all correctness/stress tests pass. EscApp wine has WINEOSYNC only (no WINEMSYNC), so no direct msync A/B; needs real-game test in a build with both. Needs mingw-w64 (present in /opt/homebrew). NotProton wow64cpu has lretq like 0002; xinput1_3 differs from 0012 (binary-only, unproven). Work dir /tmp/esc-x, /tmp/esc-src, /tmp/esc-out (disposable).
