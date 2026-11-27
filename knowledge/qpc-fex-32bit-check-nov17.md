# QPC=0 in 32-bit FEX processes: lab check (2026-11-17)

## Upstream state (MetalSharp-Wine #32, open; read 2026-11-17)
- Symptom: i386 process on the arm64/FEX build gets QueryPerformanceCounter = 0 (NtQueryPerformanceCounter too). GetTickCount, QPF and rdtsc fine. x86_64 build correct.
- Maintainer root cause: (1) Wine write-protect fault on code/data sharing a page, fixed by Wine PR #53 (patch 0173); (2) FEX did not record a fault resume point for mov to/from absolute address (A0-A3), so it resumed too early and re-ran cpuid. Fixed by FEX PR #52 (patch 0036).
- Both merged to main, pins in PR #55. Planned for MetalSharp Wine 8.0. Also fixed: NtQueryPerformanceCounter/NtQuerySystemTime output, and cpuid leaf results in 32-bit code.
- Src: https://github.com/metalsharp/MetalSharp-Wine/issues/32

## Lab check
- Repro qpc_repro.py extracted from the issue (gh api body, not run from the issue text blindly).
- /Applications/MetalSharp-Wine.app is NOT installed, so the MetalSharp build was not tested.
- Lab FEX runner: ~/Library/Application Support/notproton/runners/crossover-27.0.0.41073-fex (CrossOver 27 build, FEX).
- Ran: `WINEPREFIX=<scratch> python3 -I qpc_repro.py .../CrossOver/bin/wine` with no game running (pgrep: no Wine game; only unrelated processes).
- Result: INCONCLUSIVE. Output was GetTickCount delta 1342309866 ms and QPC values ~8e18 that jump backwards, so the test is not measuring anything. bin/wine is a Perl wrapper script, not the loader; the lab's runs use the loader under lib/wine/x86_64-unix/wine with CrossOver's env. Not a valid QPC=0 result either way.
- Next step to settle it: rerun with the real loader and env the lab uses (see tools/game-lab.py), or run on MetalSharp-Wine 8.0 once released. Until then the lab should assume a FEX build older than the PR #52/#53 fixes can return QPC=0 for 32-bit games.

## Game Mode (overlay)
- CrossOver/Preview runners do not have NotProton 1.2.6's per-game runner clone with wine.app (LSSupportsGameMode). Not ported, so no cxp_everything decision added (nothing to record yet).
- Src: https://github.com/raymondchins/Bridgeplay/issues/3795 ; knowledge/gamemode-hardlink-qpc-fex-mullion-nov17c.md

## Conclusive re-run (2026-11-17, later)
- Correct loader: CrossOver/lib/wine/aarch64-unix/wine.app/Contents/MacOS/wine with WINESERVER=CrossOver/bin/wineserver-arm64 (the bin/wine Perl wrapper gave the garbage above).
- Scratch prefix /tmp/qpc-repro/pfx, no game running. Result: QueryPerformanceCounter 0 -> 0, GetTickCount 3019 ms. Bug PRESENT on the NotProton FEX runner.
- Upstream fix PRs #52, #53, #55 merged to main; no release contains them yet (releases seen: v6.5, v7.0).
- Repro script saved as tools/qpc-repro.py (overlay entry fex-32bit-qpc-zero-page, record-only, runner-only).
- Dark Souls III (374320) is not in lab/, so the DXMT maxTessFactor step was skipped.
