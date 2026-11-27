# BG3 (1086940) lab blocker
Three lab runs (152205, 152810, 154924) all stall at Steam's Larian EULA dialog; wine never starts, so no fps/compat data. Needs the user to click Accept once. Nothing was tuned yet. Prior note: Whisky GameDB says D3DMetal+ESync, launch bg3_dx11.exe, Vulkan mode crashes.
4th check 16:07: EULA still open; no run done. Stopped requeueing until user accepts.
5th check 16:11: EULA still open; no run. Not clicking Accept (legal agreement, user's decision).
8th check 16:31: EULA still open; no run. Not clicking Accept.
9th check 16:36: EULA still open; no run. Not clicking Accept.
10th check 16:49: EULA still open (plus macOS control prompt); no run. Not clicking Accept.
11th check 16:55: EULA still open (plus macOS control prompt); no run. Not clicking Accept.
12th check 16:59: EULA still open (plus macOS control prompt); no run. Not clicking Accept.
13th check 17:03: EULA still open (plus macOS control prompt); no run. Not clicking Accept.
14th check 17:06: EULA still open; no run. Not clicking Accept.
15th check 17:12: EULA still open (plus macOS control prompt); no run. Not clicking Accept.
16th check 17:29: EULA still open (plus macOS control prompt); no run. Not clicking Accept.
17th check 17:50: EULA still open (plus macOS control prompt); no run. Not clicking Accept. Ended without LAB_CONTINUE; game left installed until user accepts.
18th check 17:56: EULA still open (plus macOS control prompt); no run. Not clicking Accept. Ended without LAB_CONTINUE.
19th check 18:04: EULA still open (plus macOS control prompt); no run. Not clicking Accept. Ended without LAB_CONTINUE.

## 2026-11-04 supervisor
- The EULA no longer goes to the user (standing accept permission). Next blockers: the Larian Launcher, which `--skip-launcher` skips (two dashes), and DX12, which failed under CrossOver 23 (use bin/bg3_dx11.exe). Ranked list: lab/1086940/APPROACHES.md. BG3 also has a native Mac build.
