# x87sidecar + nvmac wrapper test on NotProton fex runner (2026-11-20)
Setup: scratch prefix /tmp/x87build/pfx (lab only, no game), runner crossover-27.0.0.41073-fex (x86_64 wine under Rosetta, wow64cpu), macOS 27.2, M1 Max. x87sidecar v1.9.1 flat binary (no entitlements, no password), nvmac wine-x87-wrapper.sh as lib/wine/x86_64-unix/wine64 over a symlink farm of the runner (runner files untouched; wineserver = runner's wineserver-x86). Test loop: 20M iterations of x87 add/mul/div.
- `x87sidecar --probe`: supported on macOS 27.2 (libRosettaRuntime version 0x16f0200000000).
- Native x86_64 Mach-O via cooperative handshake: 9.72 s -> 0.65 s.
- 64-bit PE under wine + wrapper (WINE_X87_SIDECAR=name.exe; the name needs the .exe): 10.06 s -> 0.59 s (17x).
- 32-bit PE under the same wrapper: 10.4 s -> 10.4 s, no gain, although "x87 acceleration on" prints. A "block translated again, resetting cache" line appears in all runs.
- Wrong earlier claim fixed: 32-bit is NOT shown to be unsupported; nvmac gets 20->45 fps on 32-bit FalloutNV.exe with Sikarugir Wine 10.0. Only this CX 27 fex runner showed no gain.
- No effect on the 32-bit case: ROSETTA_DISABLE_AOT=1, X87_SMC_SPLIT=0, NX_COMPAT flag (the exe already had it), DEP-on-load (tested also on an exe built --disable-nxcompat with tests/nx/nxtest.c: ~600 ms in all 4 combos sidecar/dep, no fault storm; DLL calling NtSetInformationProcess ProcessExecuteFlags DISABLE|PERMANENT before main).
- nvmac's DEP-on-load fixes DXVK page-fault stalls (exe without NX_COMPAT -> RWX maps -> Rosetta exception server), not x87 speed; it is a separate fix.
- Caveat: synthetic loop, not FFXI/any game; reason for the 32-bit miss not found. Candidates: athei's cx-*-patched wine (wow64cpu/LDT setup) vs CodeWeavers' wow64cpu in this runner; FFXI numbers (11 -> 38-51 fps) come from athei/wine-build, not this runner.
- Nothing installed or changed in runners, bottles or Steam. Recorded in notproton-overlay.json (id x87sidecar-rosetta-32bit, owner record, cxp_everything n/a).
- FPS before/after for a real game: not done (no 32-bit x87 lab game installed; FFXI needs an account sign-in).
Next if wanted: install athei/wine-build in /tmp scratch and run bl32 there; if it speeds up, diff its wow64cpu against CX's.
Sources: https://github.com/athei/x87sidecar , https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md
