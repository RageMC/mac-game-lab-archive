# CS2 %gs:0x68 blocker vs Wine MR 6866 (2026-11-20)
- Blocker (cyder-wine-engine#17): Unity Mono reads TEB.LastErrorValue via %gs:0x68, macOS %gs is host TSD.
- Upstream Wine MR 6866 "ntdll: On macOS x86_64, swap GSBASE between the TEB and macOS TSD when entering/leaving PE code" approved by Julliard (Apr 2025); commit 3a16aabb per wine-bugs. MR 8101 later removed a redundant swap in user_mode_callback_return(). Rosetta 2 ignores GS.base in full thread state, so the swap is done on entry/exit.
- Open question (UNSURE, not verified): does CX 26.3 / NotProton Wine contain 3a16aabb? If yes, the cyder engine failure has another cause; if not, cherry-pick. Check: grep the Wine source/ntdll for GSBASE swap, or test CS2 under CX Preview.
- Other CS2 leads: codeweavers tips "how-to-resolve-blank-screen-on-macos" (replace 3 DLLs); icetear/cs2-net-snap-fix (Burst AOT module rename).
Sources: see SOURCES.md 2026-11-20 lines.
