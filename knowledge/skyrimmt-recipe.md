# SkyrimMT / tf2mt recipe (2026-10-29)
- HorrorPills/skyrimmt (MacRumors 10-20): Skyrim SE/AE on Apple Silicon via Wine 10.0 runtime (shared with HorrorPills/tf2mt, v0.6.11) + DXMT (D3D11->Metal), NOT CrossOver/D3DMetal. Native mod manager (Nexus, Wabbajack, Pandora, BodySlide as macOS arm64 builds).
- It pins a DXMT CI build newer than release v0.80 (9839e55, 10-26) because it fixed black shadows following characters and a stray-Release crash. Lesson: DXMT main fixes land weeks before a release; wrappers republish CI artifacts since they expire.
- DXMT main moved on 10-26/27: d3d12 tessellation pipeline, geometry-shader pointlist fix, d3d12 sm50_err double-free fix (3b25259), winemetal leak fixes.
- Config: Skyrim.ini overrides via SkyrimCustom.ini (bMouseAcceleration=0); steam_appid.txt in game dir avoids Steam relaunch.
- Highball-db: Heavy Rain (960910) crashes on load with both renderers on M1, macOS 27.0.1, engine sikarugir10.0_6-r28 (#770).
- Open: test DXMT 3b25259 vs 9839e55 on an owned DX11 game; try tf2mt Wine10 runtime as a comparison engine.
