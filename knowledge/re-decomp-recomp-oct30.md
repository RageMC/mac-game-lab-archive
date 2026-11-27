# Reverse engineering, decomp and recomp: GitHub sweep 2026-10-30 (stars, last push)
## Feeds to watch (lists of hundreds of ports; cross-match against owned games)
- SubmitGame/awesome-decomp-games (2.7k, auto-refreshed, rated) · CharlotteCross1998/awesome-game-decompilations (809)
- Sebastrion/awesome-unofficial-pc-ports (973) · BlueInterlude/awesome-recompilations · madpai/game-decomp-compendium (~790
  projects, written for AI agents) · recomp.board (neurocontrarian/recomp-board) · caiosouzabdev/portfinder · OldMcGroin/thegamingemporium
- alexgaoth/awesome-reverse-engineered (17k RE-built tools) · morluto/awesome-reverse-engineering · yibie/awesome-rea · reacher-z/Awesome-REA
## Recompiler toolchains (console to native PC/macOS from the user's own copy)
- N64Recomp (8.3k; Zelda64Recomp, BanjoRecomp, Goemon64, Snap64 have macOS builds) · XenonRecomp / rexglue/rexglue-sdk (Xbox 360;
  UnleashedRecomp, MarathonRecomp, NocturneRecomp…) · ran-j/PS2Recomp (3.7k) · RetroPortingToolKit psxrecomp/snesrecomp, mstan
  nesrecomp/gbarecomp/segagenesisrecomp (R.A.I.D.) · KaiserGranatapfel/GameCubeRecompiled · Switch: LASRecomp (native macOS), SavageWindRecomp
## x86 lifting (path to native arm64 from x86 code, research-grade)
- lifting-bits/remill (1.9k, active), mcsema (archived 2022), Colton1skees/Dna, LLVMParty/striga · reasoningsec/prism-internals (Windows Prism x86->ARM64 RE)
## Agent-driven reverse engineering (lets the runner drive the decompiler)
- LaurieWired/GhidraMCP (11.6k) · bethington/ghidra-mcp (6k, headless server, 200+ tools) · cyberkaida/reverse-engineering-assistant
- morluto/rea (agents RE anything) · LING71671/open-reverselab (Ghidra+Frida+x64dbg MCP) · ngwg/ceasta (disasm+decompiler+debugger with MCP)
- i12bp8/decomp.wtf (AI decompiles games you own into matching C) · mrphrazer/binary-ninja-headless-mcp · jakzo/Il2CppDecompiler (Unity IL2CPP)
Installed here: Ghidra 12.2 (brew, analyzeHeadless), radare2 6.2.4.
## Owned-game cross-match (2026-10-30): NO native port candidates
- Owned = 377 ids in Steam appcache/librarycache, names via store API (knowledge/data/owned-appnames.json; 92 ids unresolved, mostly Valve tools/legacy). Feeds: SubmitGame games.json (2492 projects), awesome-unofficial-pc-ports, compendium, recomp.board (submission repo only, table at recomp.fyi).
- Fuzzy title hits were all false positives (CS2 vs CS 1.6, Sims 4 vs Sims 1, GoW Ragnarök vs GoW PS2, CoD MW vs CoD3/MW2 X360, Deadlock vs Ratchet, Lost Ark vs Raiders). Cyberpunk/GTA V/Terraria hits are browser clones or console decomps.
- Only real same-title: Geometry Dash (aloaf812/GD, camila314/gdp = MOBILE decomps, not built from the Steam files), Skyrim (ttom795/Skyrim_Android = Android), Terraria (PPrism/TerrariaOGC = console decomp). None builds macOS arm64 from installed Steam files -> no GAME-COMPAT rows, no build tasks.
- Re-run when library changes: tools/resolve-appnames.py then match on game_key in feeds/games.json.
