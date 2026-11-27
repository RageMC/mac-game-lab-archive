# New wrapper and fix repos found 2026-10-31

- **GPTK graft into old wrappers** (fmorrisey/Halo-CE-2026-Mac-GPTK): replace the wrapper's D3DMetal libs with GPTK 4.0 beta 2 libs; backup-first scripts, dry-run by default. Fixed a UE 5.5 DX12 RHIThread access violation under D3DMetal 2.1 (tested on M5 Pro, macOS 26.6.2, Wine 10 under Rosetta). Diagnostic: the string "AMD Compatibility Mode" in a UE crash dump appears only in D3DMetal.framework, so it proves D3DMetal is the active renderer.
- **Game Mode for Wine** (jeffreyzhen/wine-gamemode): gamepolicyd only tags a fullscreen process if its executable is the CFBundleExecutable of a bundle with LSApplicationCategoryType=games. Wine's bin/wine is not in a bundle, so the fix is a shim that execs per-game .app copies of the loader. Failed approaches (measured): plist on wrapper app, launcher app, flat plist beside loader, embedded __info_plist. Apple documents LSSupportsGameMode as required from macOS 26. Verified on macOS 15.7 only.
- **CS2 on CrossOver 26.3** (reallyworld508-lab/CS2Launcher): D3DMetal bottle, silent Steam install, launch with steam.exe -applaunch 730 (DX11). Reached main menu on M2 / macOS 26.
- **Wineskin engine with DXMT** (digital-garbage/wineskin-custom-engines): Porting Kit Wine 11.0 + DXMT with Steam fixes; Skyrim SE ~60 FPS at 1080p low on M1 8 GB, macOS 27.0.
- **Gamekit** (EndofLineTech/gamekit): SwiftUI launcher on GPTK 4 with a community compatibility wiki; source of tested-setup data.
- **MetalBridge** (YannG75/MetalBridge): Heroic engine MetalBridge-Wine11.12-GPTK4b2, beta, two games tested (M1 Max, macOS 27.0.1).

Open questions: does GPTK 4 beta 2 D3DMetal fix other UE5 DX12 crashes? Does Game Mode tagging change frame pacing on M1 Max?

## Round 2026-10-31 (research worker)
- Carette blog (Dec 2025, M3 Max): Watch Dogs 2 needed D3DMetal + MSync for speed; a 3024x1964 reported screen made a game render 4K, fixed by disabling High Resolution Mode. Arc Raiders blocked by kernel EAC.
- Witcher 3 DLSS/FG/RT unlock needs D3DMetal with DLSS and a specific Steam build (lypiut/macOs-crossover-game-patch).
- Unity 6 needs ID3D11Device5::CreateFence and a WM_POINTER mouse fix under Wine (programmeruser517/unity6-wine-macos).
- armax9/notproton-bottlepatch: NotProton can launch from an existing CrossOver bottle without patching CrossOver. Candidate for our workflow.
- All 27 scout repos are listed in SOURCES.md dated 2026-10-31.
