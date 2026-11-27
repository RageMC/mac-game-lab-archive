# Everything bottle (CrossOver Preview) – lab changes ported, 2026-11-12

Bottle: ~/Library/Application Support/CrossOver/Bottles/Everything (Preview 27.0.0.41073, holds the user's Steam, Vortex, games). Backup before any write: lab/everything-bottle/backup-20261112/ (README has the rollback). Mechanism: scope `cxp-everything` in knowledge/notproton-overlay.json, handlers bottle-env / bottle-reg / bottle-plist in tools/notproton-overlay.py (file-based --check, writes only with no Wine running, user values never overwritten, registry only via Preview `wine --bottle Everything reg add`). Test: tests/notproton-overlay-everything-test.sh (scratch bottle). Each applied write leaves a `.lab-bak-<time>` copy next to the file.

| Item | Result | Reason / rollback |
|---|---|---|
| WINEMSYNC=1 (lab +28-39% fps on a CPU-bound game, lab/1040200) | already set by user | detect-only now; rollback n/a |
| D3DM_ENABLE_METALFX=1 | already set by user | detect-only now |
| DXMT_ENABLE_NVEXT, D3DM_MTL4 | user's own, untouched | DD2 A/Bs showed no gain (noise), not lab entries |
| CX_GRAPHICS_BACKEND (dxmt / d3dmetal) | skipped | user's bottle default is empty; backend is a per-game choice, changing it bottle-wide would alter the user's games |
| Mullion runner lane, compat tool, archive-off, atomic64, dispatch-parts, ac4b287 runner | runner-only | patched DXMT PE dlls coupled to a matching unix winemetal.so in a custom NotProton runner; Preview's winemetal.so is in CrossOver.app (user's mvk-perf agent owns it) and using them needs patching CrossOver.app / copying CodeWeavers binaries (forbidden). No bottle-level equivalent for the patches |
| cursor-unhide (nocursorhide.dylib) | skipped | lab-only, never verified in a real run, DYLD_INSERT_LIBRARIES may be stripped by hardened Preview binaries; unverified injection into the user's Steam/Vortex is a risk. Retry after a lab verification (`lsof -p <wine pid> \| grep nocursorhide`) |
| mvk-perf, Enshrouded MoltenVK | n/a | user-owned (their agent already installs into Preview) |
| notproton / preview version detectors | n/a | record only |
| REFramework dinput8 loader | skipped | per-game DD2; DD2 not in Everything; loader hung DD2 |
| ROSETTA_ADVERTISE_AVX, DXMT_SHADER_CACHE, METAL4=0, PIPELINE_ARCHIVE etc. | not applicable | DD2/per-game or ruled out in knowledge/dd2-lessons.md; no bottle-level win proven |
| Vortex.app nxm:// URL type (CFBundleURLTypes + lsregister) | APPLIED 2026-11-12 | ~/Applications/CrossOver/Vortex.app/Contents/Info.plist; rollback: copy Info.plist.lab-bak-20261112-015341 back + lsregister -f. CrossOver may regenerate it, overlay re-checks every 30 min |
| Vortex Electron flags in nxm registry command | tried, NOT durable | reg add worked, but Vortex rewrites that key to its plain command on every start (reverted within a minute). Flags must live in the launcher (Vortex.lnk / Vortex.app) – handed to the Vortex task |

Verification 2026-11-12 (no sign-in by the lab): Steam in Everything started with `-silent` and logged on by itself (connection_log: JWT, `RecvMsgClientLogOnResponse 'OK'`), then shut down cleanly with `steam.exe -shutdown`. Vortex 2.10.1 in Everything ran with `--no-sandbox --disable-gpu --in-process-gpu` for 45 s (renderer/network processes up, update check logged). No UI screenshot taken. cxbottle.conf and registry otherwise unchanged (diff vs backup: none).

Mishap: my cleanup `pkill -f Vortex.exe` also hit the parallel lab Vortex task's lab-prefix Vortex (NotProton runner); that task relaunched it. Do not pkill by name; use the bottle's own wineserver.

Also noted: tools/mods.py says its registry writes "only touch the lab's own prefix" – still true; Everything writes go only through the overlay.
Future: each new lab change must add a cxp-everything entry or `cxp_everything` {status, reason}; `--check` fails until it does.
