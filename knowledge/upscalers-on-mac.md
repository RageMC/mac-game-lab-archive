
## fsr4-native-macos (github.com/UzenUPoZiTiV4ik/fsr4-native-macos) — reviewed 2026-11-11
- What: AMD FSR 4.1.2 (INT8 Lite) running natively in Metal; in games it hooks D3DMetal's DLSS path (game DLSS -> FSR 4). CrossOver 24-26. M1 uses the `simd` backend (only M5 benchmarked: Lite 4.8 ms SIMD at 1080p; expect M1 Max to be slower).
- How it installs: CrossOver 24/25 = redirect to a patched D3DMetal copy (D3DMETAL_FRAMEWORK_PATH); CrossOver 26 = patches D3DMetal binary inside CrossOver.app (original kept as D3DMetal.fsr4-original). Not notarized. NotProton support: open request (issue #12, author "will look into it").
- Dragon's Dogma 2: NOT applicable. DD2 needs Mullion (D3DMetal reports no 64-bit atomics -> "Unsupported graphics card"), and the hook only exists on D3DMetal. Also upscaling lowers render resolution, so it doesn't count toward the "same benchmark settings" fps goal.
- Future games: GENERIC candidate for D3DMetal-route DX12 games that support DLSS, when the user accepts upscaling. Lab rules: use the CrossOver 24/25-style redirect copy in a lab bottle only; do NOT patch CrossOver.app in place (user's apps, update-survival); never redistribute the patched D3DMetal.
