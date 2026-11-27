---
type: tool
title: "Archive 7 of d3dmetal (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "mullion", "notproton"]
games: []
status: partial
updated: 2026-11-25
sources: ["https://github.com/MaximKotliar/lightscale/issues/1", "elite-lightscale-prep-nov24.md", "watch-recheck-nov24.md", "https://github.com/BranzinoBros/Cemu-Silicon/pull/7", "inbox/SPEEDUP-VERIFIED.md", "https://github.com/matanco64/wine-glcore-interpose", "https://github.com/Fasdeq13/vulkan-cocoa-core", "https://github.com/VedCloud/Meteor-Lake-Xe-LPG-Metal-Graphics", "https://github.com/macgameport/1launcher", "knowledge/wiki/d3dmetal-archive-6.md"]
---
# "Archive 7 of d3dmetal (superseded and overflow)"

## Current
- <CrossOver Preview 20261111 includes GPTK support starting from version 0.17, enabling D3DMetal integration>  (src: https://github.com/MaximKotliar/lightscale/issues/1) (src: elite-lightscale-prep-nov24.md)
- MacGameFix NotProton adds frame-rate cap via  for D3DMetal 4 (Preview) only; measured: a cap of exactly 60 holds 48 fps on a 120 Hz-step display, and a cap of 70 holds 60.00 "frame-rate cap via , D3DMetal 4 (Preview) only. Measured: a cap of exactly 60 holds 48 fps on a 120 Hz-step display, and a cap of 70 holds 60.00" (src: watch-recheck-nov24.md)
- Wine 11.21 patch 0038  fixes crashes on 41303 runners (crossover-27.0.0.41303-fex/-mullion and CrossOver Preview 41303) where games die ~minute in with 0x7ff0..-0x7ff5.. addresses "Wine 11.21 engine patch 0038, 'ntdll low allocations first'... F1 25 on Preview 41303 crashed 42-62 s into 11 of 11 sessions, reading a pointer with bit 47 set. With the patch, objects land at 0x4../0x5../0x6.. and the game plays... a game that dies about a minute in on a 41303 runner, with 0x7ff0..-0x7ff5.. addresses in the fault, is probably hitting this" (src: watch-recheck-nov24.md)
- <per-title MTLBinaryArchive>  (src: https://github.com/BranzinoBros/Cemu-Silicon/pull/7) (src: inbox/SPEEDUP-VERIFIED.md)
- <wine-glcore-interpose>  (src: https://github.com/matanco64/wine-glcore-interpose) (src: inbox/SPEEDUP-VERIFIED.md)
- <vulkan-cocoa-core>  (src: https://github.com/Fasdeq13/vulkan-cocoa-core) (src: inbox/SPEEDUP-VERIFIED.md)
- <Meteor-Lake-Xe-LPG-Metal-Graphics>  (src: https://github.com/VedCloud/Meteor-Lake-Xe-LPG-Metal-Graphics) (src: inbox/SPEEDUP-VERIFIED.md)
- <Wine 11 + DXMT stack>  (src: https://github.com/macgameport/1launcher) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-6]] (src: knowledge/wiki/d3dmetal-archive-6.md)
- Black Myth: Wukong runs on M2 Pro using CrossOver with GPTK 2.0 beta, D3DMetal and MSync at low quality, completing chapter 1 with occasional stalls. (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver 26.3 trial with D3DMetal 3.0 (HUD: D3D12, GPTK 3.0) runs Elden Ring at native 3024x1964, 60.00 fps (game cap), GPU 8.13 and 9.73 ms (n=2), GPU util 65 to 73%, Metal memory 4.5 to 4.8 GB, msync on, offline (EAC not loaded) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[mullion]] [[notproton]]
