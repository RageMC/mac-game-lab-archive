# BFME2 FEX fixes vs our lab (2026-11-17)

Source: https://github.com/salexpro/bfme2-mac (README, fetched 2026-11-17)

## Result
No lab game matches the BFME2 symptoms. BFME2 is not in the lab (no lab/<id> or task mentions it). Nothing applied; notproton-overlay.json unchanged.

## What the repo does (exact)
- Tested: NotProton FEX runner, CrossOver 27 preview build 41073, M1 Max and M5, macOS 27.
- SAGE 3x-too-fast: fixed by a patched SAGE Unlocked v1.9.6 (`sage-unlocked/bfme2-fex.patch`), which keeps data on its own code page. Game-specific binary/DLL patch, not an env var.
- heapkeep: in `letterbox/d3d9.dll`; keeps reserved heap ranges accessible so writes into uncommitted heap land in unused memory instead of looping under FEX. Our lab has no d3d9 proxy of its own.
- d3d9 letterbox proxy: keeps desktop mode, letterboxes 4:3. Display-mode fix, not a timing fix.
- Scroll freeze: mip-map generation (D3DX filter 32 ms -> 0.13 ms per tile).
- Other: `noglcheck` (+12%, skips GL error query); `spinwait` froze a long test (keep off); `netfps`; `farguard` (clamps units beyond ±100000).

## Comparison with lab
- Our FEX/Rosetta lab games (1022310, 1040200, 2322010, 526870, 1771300) show CPU hitches and msync/osync questions, not SAGE speed-up, scroll freeze or heap crashes.
- heapkeep and the SAGE patch are game-binary/DLL fixes for BFME2 only. Porting them would mean changing a game's own DLL/exe: outside the "fix the layer" rule for our lab.
- Transferable idea only: the heap-range check (a write into an uncommitted heap page crashing under FEX) could be a diagnostic step for any 32-bit FEX game with long-session freezes. Not queued; no game shows it.

## Not tested
No BFME2 install (not owned/pinned, not in lab queue). No game running at check time (pgrep found no Wine/notproton process; lab/PAUSE and PAUSE-LOCAL are on).

## Sources
- https://github.com/salexpro/bfme2-mac
- knowledge/bfme2-fex-fixes-and-m1max-benchmark-refs-nov17.md (earlier dump)
