---
type: concept
title: Everything bottle port
aliases: ["everything bottle port"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "notproton", "rosetta"]
games: []
status: unknown
origin: fileback
updated: 2026-11-12
sources: ["knowledge/dd2-lessons.md"]
---
# Everything bottle port

## Current
- # Everything bottle (CrossOver Preview) – lab changes ported, 2026-11-12 (src: query 2026-11-12)
- Bottle: ~/Library/Application Support/CrossOver/Bottles/Everything (Preview 27.0.0.41073, holds the user's Steam, Vortex, games). Backup before any write: lab/everything-bottle/backup-20261112/ (README has the rollback). Mechanism: scope `cxp-everything` in knowledge/notproton-overlay.json, handlers bottle-env / bottle-reg / bottle-plist in tools/notproton-overlay.py (file-based --check, writes only with no Wine running, user values never overwritten, registry only via Preview `wine --bottle Everything reg add`). Test: tests/notproton-overlay-everything-test.sh (scratch bottle). Each applied write leaves a `.lab-bak-<time>` copy next to the file. (src: query 2026-11-12)
- | Item | Result | Reason / rollback | (src: query 2026-11-12)
- |---|---|---| (src: query 2026-11-12)
- | WINEMSYNC=1 (lab +28-39% fps on a CPU-bound game, lab/1040200) | already set by user | detect-only now; rollback n/a | (src: query 2026-11-12)
- | D3DM_ENABLE_METALFX=1 | already set by user | detect-only now | (src: query 2026-11-12)
- | DXMT_ENABLE_NVEXT, D3DM_MTL4 | user's own, untouched | DD2 A/Bs showed no gain (noise), not lab entries | (src: query 2026-11-12)
- | CX_GRAPHICS_BACKEND (dxmt / d3dmetal) | skipped | user's bottle default is empty; backend is a per-game choice, changing it bottle-wide would alter the user's games | (src: query 2026-11-12)
- | Mullion runner lane, compat tool, archive-off, atomic64, dispatch-parts, ac4b287 runner | runner-only | patched DXMT PE dlls coupled to a matching unix winemetal.so in a custom NotProton runner; Preview's winemetal.so is in CrossOver.app (user's mvk-perf agent owns it) and using them needs patching CrossOver.app / copying CodeWeavers binaries (forbidden). No bottle-level equivalent for the patches | (src: query 2026-11-12)
- | cursor-unhide (nocursorhide.dylib) | skipped | lab-only, never verified in a real run, DYLD_INSERT_LIBRARIES may be stripped by hardened Preview binaries; unverified injection into the user's Steam/Vortex is a risk. Retry after a lab verification (`lsof -p <wine pid> \| grep nocursorhide`) | (src: query 2026-11-12)
- | mvk-perf, Enshrouded MoltenVK | n/a | user-owned (their agent already installs into Preview) | (src: query 2026-11-12)
- | notproton / preview version detectors | n/a | record only | (src: query 2026-11-12)
- | REFramework dinput8 loader | skipped | per-game DD2; DD2 not in Everything; loader hung DD2 | (src: query 2026-11-12)
- | ROSETTA_ADVERTISE_AVX, DXMT_SHADER_CACHE, METAL4=0, PIPELINE_ARCHIVE etc. | not applicable | DD2/per-game or ruled out in knowledge/dd2-lessons.md; no bottle-level win proven | (src: query 2026-11-12)
- | Vortex.app nxm:// URL type (CFBundleURLTypes + lsregister) | APPLIED 2026-11-12 | ~/Applications/CrossOver/Vortex.app/Contents/Info.plist; rollback: copy Info.plist.lab-bak-20261112-015341 back + lsregister -f. CrossOver may regenerate it, overlay re-checks every 30 min | (src: query 2026-11-12)

## Superseded
- (none yet)

## Sources
- knowledge/dd2-lessons.md
Related: [[crossover]] [[cursor-hiding]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
