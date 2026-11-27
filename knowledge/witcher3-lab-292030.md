# Witcher 3 Remastered (292030) lab notes (2026-11-05)
- Blockers in order: Steam CDPR EULA -> REDlauncher (skip with `%command% --launcher-skip`) -> on the FEX/arm64 tool,
  witcher3.exe x64_dx12 says "GPU does not meet minimal requirements. Support for DirectX 12 is required" because NotProton
  ignores CX_GRAPHICS_BACKEND=d3dmetal on arm64 Wine and the bundled DXMT has no d3d12. Same root cause as DD2 (2054970).
- Fix lane: notproton-fex-rosetta-41073 + D3DMetal (fresh x86_64 prefix), which only worked after the Rosetta-lane cxcompatdb fix
  (rosetta-lane-cxcompatdb-gnutls.md). Run 110829: renders, 56 fps on intro/account screen; stuck at '[E] Continue' (needs key input).
  HIDE_WINE_EXPORTS=1 in LaunchOptions does not reach the game (NotProton env allowlist). Fallback: DX11 exe + DXMT on FEX. Ranked list: lab/292030/APPROACHES.md.
- Lab click gotcha: `game-lab.py shot` while the user is away captures the Lab Screen (secondary display at global
  x -1920..0, y -1080..0, scale 1). Steam's window lives there, so global point = (shot_x - 1920, shot_y - 1080).
  Clicking the window's title strip of a Steam modal may dismiss the modal, so click the button directly.
- AppleGamingWiki: CrossOver "Perfect" (a few invisible enemies), M4 Pro 60-70 fps at 1920x1200 High with HairWorks off.
