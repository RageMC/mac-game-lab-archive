# x87sidecar 32-bit follow-up: profile, Sikarugir Wine 10.0, athei build (2026-11-20)

Scope: lab scratch only (/tmp/x87build, /tmp/x87-athei, /tmp/x87-sikar). No game running at start or end, no runner, bottle, Steam or CrossOver file changed. Follow-up to [[x87sidecar-rosetta-test-nov20]].

## Test
- `bl.c` (MinGW, -static): 20M iterations of long double x87 add/mul/div. Print changed to `%.12g` with `(double)y` (the earlier `%Lf` was dropped).
- Same wrapper as before: `WINE_X87_SIDECAR=<exe>` + `X87_PROFILE=<path>`, sidecar v1.9.1 binary, x87-handshake.dylib.
- Wall time is from the exe's own QPC (external clock not used).

## Results
| Build | exe | plain | sidecar | profile counter max |
|---|---|---|---|---|
| CX 27 fex runner (x86_64 + Rosetta) | bl64 | 10.17 s | 0.59 s | 19,999,999 |
| CX 27 fex runner | bl32 | 10.49 s | 10.48 s | 353 |
| Sikarugir Wine 10.0 (WS12WineSikarugir10.0-battle.net, x86_64) | bl64 | 10.06 s | 0.59 s | 19,999,999 |
| Sikarugir Wine 10.0 | bl32 | 10.36 s | 10.40 s | 351 |
| athei/wine-build v0.4.0 (arm64, FEX) | bl64 | 1.97 s | n/a | n/a |
| athei/wine-build v0.4.0 | bl32 | 2.86 s | n/a | n/a |

All runs print y = 113538.27 (sidecar results agree with plain to 8 digits).

## Findings
1. Step 1 (profile): the 64-bit hot block reaches the hook (counter 20M). The 32-bit hot block never reaches it (counter max about 350 in 20M iterations). The 32-bit loop is one basic block with the same x87 opcodes as the 64-bit loop (fldt/fdiv/faddp/fxch/fmulp/fstpt, `jne` back-edge), so the instruction mix is not the difference. The block runs through a path the hook does not count. Not decoded further: profile_analyze needs the rosetta_core build, not done.
2. Step 2 (other builds): the miss is not specific to the CX runner. Sikarugir Wine 10.0 behaves the same. So "athei's wow64cpu vs CX's" is not the explanation for the synthetic test. The wow64cpu.dll files differ (CX 36 KB, Sikarugir 40 KB) but both fail the same way.
3. athei/wine-build v0.4.0 is an arm64 build with `libwow64fex.so` (FEX runs 32-bit guests). Rosetta's sidecar cannot hook it. Its 32-bit speed (2.9 s) is FEX speed, not a sidecar result.
4. The CX runner's `ntdll.dll` and Sikarugir's `ntdll.so` have no `ROSETTA_X87_PATH` string. The Gcenx 10.0 build notes list a `HACK: ntdll: recognize ROSETTA_X87_PATH` patch. That is a candidate for the missing 32-bit hook, not verified.
5. Step 3 (diff): done only as a file comparison (wow64cpu sizes). Not a decision basis, since both builds fail.
6. Step 4 (real game fps): not done. No owned, lab-installed 32-bit x87 game exists. Installed Steam games are the user's own (Terraria, Enshrouded, Geometry Dash, God of War Ragnarök, appid_1169040, appid_1281930) and are off limits. Installing a new lab candidate needs lane G and a long run; not started.

## Setup notes for the next run
- Sikarugir engine is in Sikarugir-App/Engines release v1.0, asset `WS12WineSikarugir10.0-battle.net.tar.xz`. Its bundle lacks `libinotify.0.dylib`: copy the x86_64 one from `CrossOver Preview.app/Contents/SharedSupport/CrossOver/lib/x86_64/`.
- Wrapper placement: `bin/wine64` = nvmac wrapper, `bin/wine64-real` = original `bin/wine`, plus `x87sidecar` and `x87-handshake.dylib` beside them.
- Gcenx/macOS_Wine_builds tags are now 11.x; no 10.0 release was found through `gh`.

## Next
- Find the 32-bit path the hook misses: decode the profile struct (sidecar.cpp dumpBlockIfNew, main.cpp:2186) or compare the ROSETTA_X87_PATH patch on a Gcenx 10.0 build.
- Only then measure a real owned 32-bit x87 lab game.

## Sources
- https://github.com/athei/x87sidecar/releases
- https://github.com/athei/wine-build/releases/tag/v0.4.0
- https://github.com/Sikarugir-App/Engines/releases/tag/v1.0
- https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md
- https://developer.apple.com/forums/thread/813845 (Rosetta x87 fast path discussion)

Caveat: the nov20 note records nvmac's 32-bit FalloutNV.exe going 20 -> 45 fps on Sikarugir Wine 10.0. The synthetic 32-bit loop may therefore be a bad proxy for real game code. A real game measurement is the decider.
