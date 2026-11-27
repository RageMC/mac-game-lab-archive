# Upscaling: FSR4 native on macOS, MetalFX (updated 2026-10-28)
UzenUPoZiTiV4ik/fsr4-native-macos: AMD FSR 4 (INT8) hook for DX11/DX12 games on Mac via DXMT (FEX) and D3DMetal (Rosetta); plus MetalFX via D3DMetal env.

## Current state
- fsr4-native-macos latest release `crossover-v2.2` (2026-10-26): default model FSR 4.1.2 INT8 Lite, lower memory, pixelization strength slider (FSR4 Panel; default 0.5, checkbox off by default; try if 2x2 blocks on hair/thin detail).
- Installed v2.2 at ~/fsr4-mac (built/installed 2026-10-27 03:07; install log shows passing reference test on M1 Max, ~10.5 ms/frame). x86_64 hook in dist/crossover/, arm64 hook built locally in dist/crossover/arm64/. Verified in Wine: FEX+DXMT and Rosetta+D3DMetal both load the hook. No live DX11/DX12 game launch test done for v2.2.
- Hook mechanism: ~/mvk-perf-install.sh patches DXMT `lib/dxmt/{x86_64,aarch64}-unix/winemetal.so` and rebuilds the FSR4 D3DMetal copy when CrossOver updates. Env (via local.game-env LaunchAgent): D3DM_ENABLE_METALFX=1, FSR4_*, D3DMETAL_FRAMEWORK_PATH.
- Not applicable to Enshrouded (Vulkan path; FSR3 compiled into exe).
- Repo state 10-28: v2.2 latest; one open issue (a question). PR #13 (CrossOver 26 lib64 layout support) does not apply: NotProton runner is Preview 27.0.0.41073 with old layout, hook goes through DXMT not D3DMetal. #12 NotProton support (watch).
- MetalFX: D3DMetal 4.0b3 (Preview) with D3DM_ENABLE_METALFX=1; NotProton PR #267 adds D3DMetal/MetalFX switching (open). MacGameFix v1.5.6 Cyberpunk 2077 MetalFX denoiser fix (4-byte exe patch, M3+ only, tested M4 Max, no frame times).

## Known bugs and fixes
- Pixelization (2x2 blocks) at default strength: slider added in v2.2.
- Tools: DXC for shader tests at ~/fsr4-mac/tools/bin/dxc.
- DXMT FSR4 hook breaks if winemetal.dll/.so pair is swapped (reason DXMT stays on bundled build; see dxmt.md).

## Local setup
- ~/mvk-perf-install.sh re-hooks after CrossOver updates (LaunchAgent local.mvk-perf-reapply). arm64 hook was built locally (dist/crossover/arm64/).
- Check for updates: https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos/releases (WATCH.md item).

## Open questions
- Real-game DX11/DX12 FSR4 frame-time and image-quality check on M1 Max (only a reference test exists).
- Does it work under NotProton launches of D3DMetal games without hook conflicts? CX 26 stable layout support (PR #13) irrelevant unless runner changes.

## Key links
https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos repo
https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos/releases releases (v2.2)
https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos/pull/13 CX 26 layout PR
https://github.com/NotProtonNot/NotProton/pull/267 MetalFX/GPTK switcher
https://github.com/MathiasKowoll/MacGameFix Cyberpunk MetalFX fix

## v2.3/v2.4 check (2026-10-31)
- v2.3: FSR 4.1.2 Lossy (new weights), Lite/Lossy ~10% faster (M5 1712x1112: Lite 2.56->2.32 ms, Lossy 2.94->2.65 ms). Panel: Lite/Exact/Lossy.
- v2.4: CX26 support. On CX26+ installer patches D3DMetal binary inside CrossOver.app (needs App Management permission); original kept as D3DMetal.fsr4-original; Remove restores it; re-run Install after every CX update. CX24/25 and older-layout Preview builds use a patched D3DMetal copy, app untouched.
- This Mac has only CrossOver Preview.app (20261015, old layout), no CX 26.3 stable -> v2.4 in-app patch path N/A here; live test not run. Needs CX 26.3 installed (user decision) before testing.
