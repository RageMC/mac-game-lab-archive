# WATCH recheck 2026-11-12 (tools/watch-check changes)

## NotProton v1.2.5 (released 2026-11-11)
Note is one line: "Microscopic update." Adds support for the CrossOver Preview released 2026-11-11 and a toggle for HiDPI issues with some games. No MoltenVK/D3DMetal/DXMT/Mullion/FEX/DD2/Lara Croft mention. Effect for lab: CrossOver Preview version drift -> notproton-overlay.py --check handles it (runs every 30 min). No new task.
v1.2.4 (2026-11-06) for reference: Game Mode, overlay fixes, Games-app launch, custom exe picker, DXMT frame limiter, plugin system preview. (src: https://github.com/NotProtonNot/NotProton/releases)

## MacGameFix (head pushed 2026-11-12T03:32Z, release still v1.6.1)
Recent commits are all Forza Horizon 6 (quiet Rosetta priority plugin, launch-instruction text, sign-in fix). No owned-game / God of War entries. Skip. (src: https://github.com/MathiasKowoll/MacGameFix/commits)

## Mullion main (head 1593fd62, 2026-11-12T01:01Z; latest release still v0.5-alpha.3)
New since 8302542b: d3d12 4KB texture alignment/placement (#206), capture test fixes (#205, #203), ray-tracing-off level test (#202), refused feature level written to flight record (#201), install verdict/messages, LLVM CI, winemetal native lib links IOKit (ce9e16e4). None touch atomics/dispatch/archive; #206 (texture placement) is the only runtime change, unrelated to the DD2 hang. Skip until the ac4b287 A/B is done. (src: https://github.com/dttdrv/mullion/commits/main)
