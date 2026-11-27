---
type: problem
title: Cursor hiding / capture problems under Wine on macOS
aliases: ["cursor", "mouse pointer", "showcursor"]
tools: ["crossover", "d3dmetal", "dxmt"]
games: []
status: partial
updated: 2026-11-19
sources: ["done/20261106-1355-cursor-and-update-survival.md", "knowledge/winemac-input-steam-ipc-alloy.md", "knowledge/lab-coexistence-mode.md", "knowledge/dxmt-probe-tests.md", "winemac-input-steam-ipc-alloy.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# Cursor hiding / capture problems under Wine on macOS

## Current
- Earlier cursor failures and the later wine mac driver warp-discard result describe different tested states. Scope the camera-update improvement to the lab build and do not generalize to every title or CrossOver build. (src: knowledge/winemac-input-steam-ipc-alloy.md)
- fix X (src: done/20261106-1355-cursor-and-update-survival.md)
- Cursor hiding/capture problems under Wine on macOS are fixed by NOPping lastSetCursorPositionTime store + discard mask 0 in winemac.so, but CX27 winemac.so still has the warp discard at offsets 0x7170 and 0x71ec -[WineApplicationController setCursorPosition:]` drops queued mouse-move events and ignores events timestamped before the warp. Fix = NOP the `lastSetCursorPositionTime` store + discard mask 0 (binary patch of winemac.so, script tools/wine-patches/winemac_warp_nodiscard.sh). Camera updates 40/s -> 117/s." (src: winemac-input-steam-ipc-alloy.md)
- Wine process detection fixed in labguard.js (src: knowledge/lab-coexistence-mode.md)
- Real-input idle and clicking into Wine games works with CGEventSourceSecondsSinceLastEventType (src: knowledge/lab-coexistence-mode.md)
- Fast click on an inactive Wine/Unity window activates it (src: knowledge/lab-coexistence-mode.md)
- labguard honours lab/coexist/focus-hold (src: knowledge/lab-coexistence-mode.md)
- Upstream Wine's macOS backend (and stock CX27 winemac.so) still has no fix for the cursor warp discard as of 2026-10-29; the only fix is the lab binary patch above, not an upstream build. (Not a contradiction: oversee 2026-11-12.) (src: knowledge/dxmt-probe-tests.md)
- SetCursorPos regression in Wine 9 is tracked in bug 56348, but its status remains unread. (src: knowledge/dxmt-probe-tests.md)
- Older cursor issue 33895 from 2013 is still referenced alongside the regression. (src: knowledge/dxmt-probe-tests.md)
- The April 2025 GSBASE swap fix for x86_64 macOS does not resolve cursor or Tekken-specific problems. (src: knowledge/dxmt-probe-tests.md)
- Fixing the cursor warp discard issue in winemac.so is possible with a binary patch (NOP lastSetCursorPositionTime store + discard mask 0), but CX27 winemac.so still has the warp discard at offsets 0x7170 and 0x71ec -[WineApplicationController setCursorPosition:]` drops queued mouse-move events and ignores events timestamped before the warp. Fix = NOP the `lastSetCursorPositionTime` store + discard mask 0 (binary patch of winemac.so, script tools/wine-patches/winemac_warp_nodiscard.sh). Camera updates 40/s -> 117/s." (src: winemac-input-steam-ipc-alloy.md)
- Steam friends list can cause UI stall 2-4 fps in menus due to ~1000 sync IPC calls/frame via wineserver pipe; workaround is to set Steam Friends Offline before launch (src: winemac-input-steam-ipc-alloy.md)
- Workaround for UI stall is to set Steam Friends Offline before launch (steam://friends/status/offline) to prevent ~1000 sync IPC calls/frame (src: winemac-input-steam-ipc-alloy.md)
- D3DMetal has bugs, including flat inputs with last-vertex provoking draw nothing (src: knowledge/winemac-input-steam-ipc-alloy.md)
- Mouse turning feels like 30-40 fps because winemac cocoa_app.m drops queued mouse-move events and ignores events timestamped before the warp; fix is to NOP the lastSetCursorPositionTime store + discard mask 0 via binary patch of winemac.so (script tools/wine-patches/winemac_warp_nodiscard.sh) -[WineApplicationController setCursorPosition:]` drops queued mouse-move events and ignores events timestamped before the warp. Fix = NOP the `lastSetCursorPositionTime` store + discard mask 0 (binary patch of winemac.so, script tools/wine-patches/winemac_warp_nodiscard.sh). Camera updates 40/s -> 117/s." (src: winemac-input-steam-ipc-alloy.md)
- CX27 winemac.so (x86_64 and arm64) still has the warp discard; arm64 offsets are 0x7170 (str d0,[x19,#0x128] -> nop 1f2003d5) and 0x71ec (mov w2,#0x6000 -> #0, 02008052) (src: winemac-input-steam-ipc-alloy.md)
- MacGamingFix monitors game cursor requests and position to determine if cursor appearance is a false positive (src: https://github.com/evertjr/MacGamingFix) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Cursor hiding/capture problems under Wine on macOS do not work (src: knowledge/winemac-input-steam-ipc-alloy.md)
- Cursor hiding/capture problems under Wine on macOS do not work (src: knowledge/lab-coexistence-mode.md) - superseded 2026-11-08 by winemac-input-steam-ipc-alloy.md
- Fixing the cursor warp discard issue in winemac.so is possible with a binary patch (src: knowledge/winemac-input-steam-ipc-alloy.md) - superseded 2026-11-08 by winemac-input-steam-ipc-alloy.md
- Steam friends list can cause UI stall (src: knowledge/winemac-input-steam-ipc-alloy.md) - superseded 2026-11-08 by winemac-input-steam-ipc-alloy.md
- Workaround for UI stall is to set Steam Friends Offline before launch (src: knowledge/winemac-input-steam-ipc-alloy.md) - superseded 2026-11-08 by winemac-input-steam-ipc-alloy.md

## Sources
- done/20261106-1355-cursor-and-update-survival.md
- knowledge/winemac-input-steam-ipc-alloy.md
- knowledge/lab-coexistence-mode.md
- knowledge/dxmt-probe-tests.md
- winemac-input-steam-ipc-alloy.md
- inbox/SPEEDUP-VERIFIED.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]]
