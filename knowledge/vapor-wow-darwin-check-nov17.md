# Vapor, WoWs Darwin check, Mewgenics MSYNC (2026-11-17)
- Vapor (Meinianda-L/vapor): hidden Windows Steam in Wine + native UI; picks renderer per game by exe analysis; one APFS-cloned Wine engine per renderer (cheap switching). Similar to Ferry/Highball/soju: the "per-game backend chooser" pattern is now common. (src: https://github.com/Meinianda-L/vapor)
- World of Warships on CX 26.3 + DXMT: client's explicit Darwin/macOS check blocks startup; user binary-patches loaded DLL. Fits the lab rule "game OS check = technical problem". Unverified by us. (src: https://www.codeweavers.com/compatibility/crossover/forum/world-of-warships?msg=358452)
- Shadow of War on CX26/M3: invisible enemy models, only particles; no fix found.
- Diablo IV/Overwatch workaround from CX 26.1 no longer needed on macOS 26.5 (src: https://www.codeweavers.com/blog/mjohnson/2026/5/18/finally-diablo-iv-and-overwatch-are-playable-with-crossover-261-macos-265).
- Mewgenics: MSYNC on in Steam bottle for stable perf (src: https://nerdschalk.com/?p=460410).
