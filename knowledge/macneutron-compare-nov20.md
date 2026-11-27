# MacNeutron vs knowledge/notproton-overlay.json (2026-11-20)

Sources (fetched 2026-11-20, HEAD of default branch main, pushed 2026-11-20; latest release v1.0.0 2026-10-27):
- https://raw.githubusercontent.com/Mac-Neutron/MacNeutron/HEAD/wine-arm64/README.md
- https://raw.githubusercontent.com/Mac-Neutron/MacNeutron/HEAD/wine-arm64/deps.pins
- https://raw.githubusercontent.com/Mac-Neutron/MacNeutron/HEAD/wine-arm64/pins
- https://raw.githubusercontent.com/Mac-Neutron/MacNeutron/HEAD/dxmt/pins
- https://api.github.com/repos/Mac-Neutron/MacNeutron/contents/docs (research/, superpowers/, testing/)
- https://github.com/Mac-Neutron/MacNeutron/tree/main/docs/testing (acceptance-*.md, not read in full)

## Runtime env vars MacNeutron documents
- WINEMSYNC=1: set on every run, "as the launcher does" (README). Our overlay already has WINEMSYNC entries: no gap.
- MACNEUTRON_NO_MSYNC=1: opt-out of msync in the launcher. Not needed by us (we keep msync on).
- VALVE_STEAMCLIENT64: test-only path to Valve's steamclient64.dll. Not applicable.
- MACNEUTRON_SIGN_IDENTITY / MACNEUTRON_PROVISIONING_PROFILE: signing for their own build. Not applicable.
- D3DM_ENABLE_METALFX: overlay already has it.
- No other runtime env vars are listed in the README.

## DXMT
- Pin: DXMT_COMMIT=91a0fc4c72236507aa907c136932302a1e887ff2 of Mac-Neutron/DXMTRS (Rust port of DXMT, LGPL), built ARM64X with DXMT's build-arm64ec.txt (dxmt/pins).
- Overlay records our DXMT builds but not this commit: compare before any swap (candidate C1).

## FEX / Wine / build flags
- Wine: Mac-Neutron/wine main @ 2588caa6698ecd0fe661d339b406b9de464f629d (deps.pins/pins).
- FEX: Mac-Neutron/FEX main @ 40f60f5518579a76b3d5080fa4eb81bfbccbaca6, on top of FEX 4ed80fd (0.6.0) plus dappermint/FEX macOS unixlib commit 4efc3abc8a (pins).
- Arm64 PE target flag: -march=armv8.5-a+fp16fml+aes+sha3 (PE_MARCH in build.sh/Makefile, DXMT cross file). Generic tuning only. Apple tuning (-mcpu=apple-m1, -mtune=apple-*, -falign-loops) crashes llvm-mingw's SEH unwind emitter: never add it (README).
- llvm-mingw pinned at 14a17396dfc53d01e82f9125c4da86203aa40a9f (dxmt/pins).
- FEX runs with 4K pages; only the game's x86-64 code is translated (README).
- FEX patch set: 0001 macOS unixlib helpers (dappermint), 0003 Madeira ios-port-2607 fdf361f0e, 0006 EVMD memory ordering (MP reorder test), wine patches 0033 (conformance tests), 0036 (steamclient under FEX). Listed in the README gate table.
- Steam bridge: Proton lsteamclient folder at ef2428a807a79cae65a5e017b8f08d6b88977d6e (deps.pins).

## Candidates (NOT applied; see knowledge/macneutron-overlay-candidates-nov20.json)
C1 DXMTRS 91a0fc4c as a DXMT candidate build (record, A/B first).
C2 PE arm64 flag rule: never -mcpu=apple-m1 for arm64 PE builds (record; only if we build Wine/llvm-mingw ourselves: Mullion builds do).
C3 FEX macOS unixlib 4efc3abc8a: check whether our NotProton fex runner already has the same helpers (record).
C4 FEX patch 0006 EVMD memory-ordering fix: relevant only to our x87/TSO-sensitive games (record).
C5 Steam lsteamclient at ef2428a8: compare with NotProton's Steam bridge (record).

## Not checked
- docs/testing/acceptance-*.md (largest is 305 KB) and docs/research/*: not read in full. docs/research/2026-10-20-mtld3d-winemetal-inventory.md (103 KB) not read.
- dxmt/pins only partly read (DXMT and llvm-mingw lines).
