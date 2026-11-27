# World of Warships on CX 26.3 / NotProton DXMT — blocked (2026-11-17)
- Not installed in the lab (no appmanifest_552990 in Steam); ownership not confirmed.
- CodeWeavers forum post (msg=358452) says the client has an explicit "darwin" host check that refuses to start; the only fix described is binary-patching a client DLL. The page returned 403 to WebFetch; content known via search summary only (unverified). (src: https://www.codeweavers.com/compatibility/crossover/forum/world-of-warships?msg=358452)
- The same post says the patch breaks the file signature and the launcher restores the DLL on update/integrity check. Patching a deliberate client-side platform/integrity block is a game-binary patch around a publisher check, which the lab rules forbid (fix the layer, not the game binary; no bypassing integrity/anti-cheat).
- Wargaming dropped macOS support; official suggestion is Boot Camp / GeForce NOW. (src: https://wargaming.net/support/en/products/wows/article/15628/)
- No BattlEye/ban evidence found for WoWs-on-Wine either way.
- Decision: BLOCKED, no test run. Only revisit if Wargaming/CodeWeavers ship a non-patching route (e.g. CX-side host-OS spoof of the exact check, with no game file edits).
