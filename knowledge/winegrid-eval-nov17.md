# winegrid (GUNNA-at/sc-offline-mac) evaluation, 2026-11-17

Status: source read, NOT tested. No game run, no Wine touched, no overlay change made.

## Sources
- https://github.com/GUNNA-at/sc-offline-mac (repo page; README summary via WebFetch)
- https://raw.githubusercontent.com/GUNNA-at/sc-offline-mac/main/LICENSE (GPL-3.0, Copyright FSF 2007 header)
- https://raw.githubusercontent.com/GUNNA-at/sc-offline-mac/main/winegrid/install.sh (build + install)
- https://raw.githubusercontent.com/GUNNA-at/sc-offline-mac/main/winegrid/grid.c (mechanism)

## Findings
- Licence: GPL-3.0. Code cannot be copied into the public export without GPL terms; reference only.
- Mechanism (grid.c): `#define GRID_CHUNK ((uintptr_t)128 << 20)`; rebinds `_mmap` and `_munmap` imports of ntdll.so only, so reservations become 128 MB named memory objects. Active only when the bottle env has `WINEGRID=1`.
- Generic or game-specific: the logic is generic (any Wine process with WINEGRID=1). "Star Citizen" appears only as an example in a comment. `WINEGRID_ONLY=<text>` filters by command line (user-supplied).
- Build: `clang -O2 -arch x86_64 -dynamiclib -install_name "$LIB" -o libwinegrid.dylib grid.c` then `codesign -s - --force`.
- install.sh installs into `/Applications/CrossOver.app/Contents/SharedSupport/CrossOver/lib64/`. That is CrossOver.app: the lab must NOT patch it (overlay rule). Only a NotProton runner copy would be lab-allowed, and only after a test.
- The sc-offline mod, its launcher and its offline/sandbox setup are NOT to be used: they work around the game's online requirement. Out of scope.
- The repo's own claims (3 to 6 fps to 16 to 56 fps; M4 Pro 24 GB, one machine) are unverified here.

## Decision
- Not applied. lab/PAUSE was on at evaluation time, so no game test ran (a lab test needs the lab slot; never unpause to satisfy a task).
- Test plan when the lab resumes: build libwinegrid.dylib from winegrid/grid.c outside CrossOver (own copy); in a NotProton runner test prefix only, run a high-RAM non-SC game with and without WINEGRID=1; compare peak RSS/commit (ps / Activity Monitor-free: use `vmmap`-less method, e.g. /usr/bin/time -l or the game's own log). Record in knowledge/notproton-overlay.json with a cxp_everything decision (expected: runner-only, reason "CrossOver lib64 install forbidden by overlay rule").
