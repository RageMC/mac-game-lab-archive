---
type: concept
title: x87sidecar on NotProton fex runner (Nov 20)
aliases: ["x87sidecar on notproton fex runner (nov 20)"]
tools: ["notproton", "rosetta"]
games: []
status: unknown
origin: fileback
updated: 2026-11-20
sources: ["https://github.com/athei/x87sidecar", "https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md"]
---
# x87sidecar on NotProton fex runner (Nov 20)

## Current
- `x87sidecar --probe`: supported on macOS 27.2 (libRosettaRuntime version 0x16f0200000000). (src: query 2026-11-20)
- Native x86_64 Mach-O via cooperative handshake: 9.72 s -> 0.65 s. (src: query 2026-11-20)
- 64-bit PE under wine + wrapper (WINE_X87_SIDECAR=name.exe; the name needs the .exe): 10.06 s -> 0.59 s (17x). (src: query 2026-11-20)
- 32-bit PE under the same wrapper: 10.4 s -> 10.4 s, no gain, although "x87 acceleration on" prints. A "block translated again, resetting cache" line appears in all runs. (src: query 2026-11-20)
- No effect on the 32-bit case: ROSETTA_DISABLE_AOT=1, X87_SMC_SPLIT=0, NX_COMPAT flag (the exe already had it), DEP-on-load (DLL calling NtSetInformationProcess ProcessExecuteFlags DISABLE|PERMANENT before main). (src: query 2026-11-20)
- nvmac's DEP-on-load fixes DXVK page-fault stalls (exe without NX_COMPAT -> RWX maps -> Rosetta exception server), not x87 speed; it is a separate fix. (src: query 2026-11-20)
- Caveat: synthetic loop, not FFXI/any game; reason for the 32-bit miss not found. Candidates: athei's cx-*-patched wine (wow64cpu/LDT setup) vs CodeWeavers' wow64cpu in this runner; FFXI numbers (11 -> 38-51 fps) come from athei/wine-build, not this runner. (src: query 2026-11-20)
- Nothing installed or changed in runners, bottles or Steam. Recorded in notproton-overlay.json (id x87sidecar-rosetta-32bit, owner record, cxp_everything n/a). (src: query 2026-11-20)
- FPS before/after for a real game: not done (no 32-bit x87 lab game installed; FFXI needs an account sign-in). (src: query 2026-11-20)

## Superseded
- (none yet)

## Sources
- https://github.com/athei/x87sidecar
- https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md
Related: [[notproton]] [[rosetta]]
