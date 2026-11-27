# satoru / AoE IV pack / x87sidecar (found 2026-10-30)
- satoru (NerRobDog): launcher + per-game packs with SHA256SUMS; philosophy frametime (p95/p99, stalls >200ms) over avg fps.
- AoE IV (D3D12-only, Arxan anti-tamper): CX26.3 + DXMT d3d12 gave 14-18 fps w/ 300-550ms stalls. Pack: flat 60 on M1 Pro 16GB (p99 18.7ms). Causes + fixes:
  1. Arxan uses invalid-opcode (#UD) as control flow -> ~14k kernel traps/s through Rosetta exception server. Marc Ibrahim's Wine patch (LGPL) delivers them in-process (~200/session).
  2. Generated code fragments de-duplicated into a fixed cache so Rosetta translates each once (also stops 600MB/min memory growth). NerRobDog extends the relocator to near jcc rel32.
  3. Steam sign-in under that engine needed syscall-bool and wbemprox fixes.
  4. x87sidecar (athei) hooks Rosetta decoder per process, cooperative mode, no SIP change; `--probe` verifies Rosetta compat.
- DXMT fork d3d12 extras: tiled-resource probing survives, rect-bounded clears, pass-through GS folded into VS, disk shader cache, Metal encoding off game thread, dxgi.customVideoMemory.
- Pattern: Arxan/#UD-heavy anti-tamper (also other Arxan games) is slow under Rosetta because of exception-server traps, not GPU. Check kernel trap rate before tuning graphics.
- Winvoy (Madeira fork): x86 lock ops crossing 16B boundaries fault on ARM; handling in a Mach exception handler costs ~8us each; inlining split-lock detection in FEX JIT avoids it. Relevant to NotProton FEX on Mac for split-lock games (untested).
- Open: does the Rosetta in-process #UD patch apply to CX27 Wine used by NotProton/CX Preview? Compare wine-aoe4 diff vs our runner.

## Comparison vs our runners (2026-10-30)
- Marc Ibrahim's #UD/fragment-cache code is NOT in the dxmt-aoe4-pack diffs (only relocator [Jcc rel32 on top of aoe_relocate.h], syscall-bool, wbemprox). The base lives in wine-aoe4 commit 438b37c8 (GameToMac 0.1.5-alpha import, CX 26.3 tree); sidecar adoption is 711c6fc7.
- `strings` on aarch64-unix/ntdll.so: CrossOver Preview.app and notproton runner crossover-27.0.0.41073-fex have 0 hits for aoe_/AOELAB/sidecar (only stock "debug registers not supported"). => neither delivers #UD in-process nor caches fragments.
- The notproton "-fex" runner uses FEX, not Rosetta, so the Rosetta exception-server trap problem does not apply there; applies only to Rosetta-path (CX Preview/CX26.3).
- Not done: trap-rate before/after (needs Arxan game + building patched Wine; owned: Terraria, Icarus, Space Eng 2, CK3, BG3, Necesse, Enshrouded, GD, AION 2 — none known Arxan; CK3 was running so no Wine touch). x87sidecar --probe already done 10-28: supported (see rosetta-x87-hwbreakpoints.md); no 32-bit x87 game owned.
- Next if an Arxan game is added: `sudo dtrace`/`spindump` for mach exception rate on Rosetta process, baseline vs wine-aoe4 build.
