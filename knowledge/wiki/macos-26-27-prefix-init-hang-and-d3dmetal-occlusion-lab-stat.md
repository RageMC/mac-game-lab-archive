---
type: concept
title: macOS 26/27 prefix-init hang and D3DMetal occlusion: lab status
aliases: ["macos 26/27 prefix-init hang and d3dmetal occlusion: lab status"]
tools: ["crossover", "d3dmetal", "rosetta"]
games: []
status: unknown
origin: fileback
updated: 2026-11-17
sources: ["https://github.com/shiaho777/MacBottle/issues/197", "knowledge/macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md"]
---
# macOS 26/27 prefix-init hang and D3DMetal occlusion: lab status

## Current
- Reported: wineboot prefix init hangs on macOS 26 (FEX and Rosetta) in winemac run_cocoa_app; MacBottle PR #198 workaround WINEDLLOVERRIDES=winemac.drv=d until .update-timestamp exists. (src: knowledge/macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md, https://github.com/shiaho777/MacBottle/issues/197) (src: query 2026-11-17)
- Lab check 2026-11-16 on macOS 27.2, runner crossover-27.0.0.41073-fex: fresh `cxbottle --create --template win10_64` finished in 17 s with no override, .update-timestamp written. The workaround is NOT needed on this runner/OS and is not in the overlay. Re-check only if a fresh prefix stalls at init. (src: knowledge/macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md) (src: query 2026-11-17)
- D3DMetal occlusion hang (present stops after Mission Control on macOS 27, D3DM_NO_WINDOW=1 diagnostic) is still untested in the lab: needs a Rosetta+D3DMetal game run when the lab resumes. (src: knowledge/macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md) (src: query 2026-11-17)

## Superseded
- (none yet)

## Sources
- https://github.com/shiaho777/MacBottle/issues/197
- knowledge/macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md
Related: [[crossover]] [[d3dmetal]] [[rosetta]]
