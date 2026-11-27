# Shader cache warmers on Mac Wine/CrossOver (research dump, 2026-11-17)
- Stutter on first visit is caused by translating shaders on the fly (D3DMetal/DXMT/Metal). A 2023 write-up notes the translator cannot compile offline (src: https://colincornaby.me/2023/06/mac-games-at-wwdc-2023).
- Candidate tool: macprotips/ori-shader-warmer, beta, Ori and the Will of the Wisps only (src: https://github.com/macprotips/ori-shader-warmer).
- Open: is the warm step generic enough to reuse for other engines? Unknown until the README is read.

## 2026-11-17 review: macprotips/ori-shader-warmer v1.0 (beta)
Sources: https://github.com/macprotips/ori-shader-warmer (README, pushed 2026-11-17, no license, 1 star); release https://github.com/macprotips/ori-shader-warmer/releases/tag/v1.0; files read via gh api repos/macprotips/ori-shader-warmer/contents/{build.sh,src/warm.sh,src/main.swift,src/oriwarm.cpp,src/extract.cpp}.

**What it does.** Replays a recorded list of D3D11 pipeline states (recipe/plan.txt.gz, recorded from the game) through D3DMetal in a Wine process (oriwarm_t.exe, built with mingw), so D3DMetal and Metal compile every shader ahead of time. It then copies the result into the caches the game reads:
- `$(getconf DARWIN_USER_CACHE_DIR)/com.codeweavers.CrossOver.wineloader/com.apple.metal/<GPU+macOS folder>/functions{,1,2,3}.{data,list}` (shared by every CrossOver game, not only Ori)
- `$(getconf DARWIN_USER_CACHE_DIR)/d3dm/oriwotw.exe/shaders.cache/MTLGPUFamily*` (D3DMetal's per-game cache)
- Work dir: `~/Library/Application Support/Ori Shader Warmer/` (shaders/ and plan.txt deleted at the end)
- Env: `WINEDLLOVERRIDES=winedbg.exe=d` for the compiler run only. No other env vars, no launch options, no changes to the game files.
- Refuses if Ori is running. Restarts the compiler after a crash (up to 6 attempts). Caps the cache at ~1 GB (Metal evicts above that).
- Needs D3DMetal enabled in the bottle, and a CrossOver bottle with Ori in the default Steam path (main.swift).

**Generic or Ori-specific?** Mechanism is generic: a D3D11 pipeline-state replay that fills D3DMetal/Metal's shader cache. Ori-specific parts: extract.cpp reads `oriwotw_Data` and `UnityPlayer.dll` (Unity shader format), main.swift hard-codes the Ori folder name and `oriwotw.exe`, warm.sh checks `oriwotw.exe`/`oriwotw_Data`, and plan.txt.gz is a per-game recording. Porting to another game needs a new plan recorded from that game plus a new extractor. Not a drop-in for other titles.

**Caveats found in the code.**
- It overwrites the shared Metal cache used by every CrossOver bottle, so it is not per-game. Other games recompile on next run (README says so). This would touch the user's own bottles, so it must NOT go into knowledge/notproton-overlay.json or the Everything bottle without a decision from the user.
- The cache is keyed to the GPU and macOS build (`metal` folder name). Re-run after macOS or CrossOver updates.
- The app is ad-hoc signed by default. Needs Xcode + mingw-w64 to build from source.
- Repo has no license (license null on GitHub). Do not copy code into the public repo; link only.

**Test status (2026-11-17): NOT TESTED.** Ori and the Will of the Wisps (appid 1057090) is not installed (no `appmanifest_1057090.acf`, no `steamapps/common` folder) and has no folder in lab/. No evidence in the Steam config that the user owns it. Per the lab rules the test is skipped. To run: install Ori through Steam only if the user owns it (lab rule), in a lab bottle, then run warm.sh with NOINSTALL=1 first to check output without replacing caches.
