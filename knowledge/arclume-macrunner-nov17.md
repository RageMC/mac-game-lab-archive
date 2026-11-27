# Arclume + MacRunner + XR bridge (2026-11-17)
- Arclume (github.com/PigeonMuyz/Arclume 2.1): launcher with per-app pinned runtime manifest (D3DMetal 4 Beta 3, DXMT 0.80, DXVK, msync, Metal HUD). DXMT shader pre-processing with external cache + thread count + resumable progress (JX3). Idea: pre-compile DXMT shaders offline for stutter-prone games.
- MacRunner 1.1.2 (t0b1kent): HyperBridge = FEX-Emu ported to macOS (MAP_JIT, W^X scopes, 16K pages) as Wine emulator interface; ARM64EC graphics; DX9 via own dxmt fork. Gothic 3 78 fps vs 30 fps Windows-on-Arm Prism is owner-reported, settings unmatched, NOT a benchmark. Shutdown failure still open.
- threshold-wine-xr: OpenXR bridge on DXMT native Metal texture/shared event interfaces + KosmicKrisp Vulkan; unvalidated preview.
Sources: see SOURCES.md 2026-11-17 entries.
