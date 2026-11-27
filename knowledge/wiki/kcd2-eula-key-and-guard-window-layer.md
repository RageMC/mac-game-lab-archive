---
type: concept
title: KCD2 EULA key and guard window layer
aliases: ["kcd2 eula key and guard window layer"]
tools: ["d3dmetal", "moltenvk", "notproton", "rosetta"]
games: []
status: unknown
origin: fileback
updated: 2026-11-12
sources: []
---
# KCD2 EULA key and guard window layer

## Current
- Runs result-20261112-032202 and -101746 (KCD2 1771300, D3D12 via D3DMetal on notproton-fex-rosetta-41073) rendered the (src: query 2026-11-12)
- guard.log: window 58860 KingdomCome.exe 1920x1080 moved to the Lab Screen at 10:19:14, then never listed again (src: query 2026-11-12)
- labguard.js labWindows() kept only CG layers 0..30. winemac raises an active window to CGShieldingWindowLevel()+1 when (src: query 2026-11-12)
- BetterDisplay keeps a 1920x1080 window at layer 2147483629 over the Lab Screen; any-layer matching must exclude (src: query 2026-11-12)
- Fix + diagnostics: see lab/CHANGES.md 2026-11-12 10:50. The next KCD2 run writes lab/1771300/window-diag-*.json (src: query 2026-11-12)
- Also found: research-to-sweep queued MVK_CONFIG_* sweeps for a D3DMetal game (FEX runner ships MoltenVK, so (src: query 2026-11-12)

## Superseded
- (none yet)

## Sources
- (none yet)
Related: [[d3dmetal]] [[moltenvk]] [[notproton]] [[rosetta]]
