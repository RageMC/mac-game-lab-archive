# Satisfactory (UE5.6) via wine11 + MoltenVK -vulkan — Porting Kit notes (2026-11-17)
Source: https://github.com/TheSTouch/x86-64-Arm64-Port/blob/main/docs/SATISFACTORY.md
- UE5 falls back SM6->SM5 on MoltenVK (no mesh shaders, 64-bit atomics, mutable descriptors).
- Blocker A-1: runtime virtual texture (RVT) BC5 7208x7208 / BC1 8160x8160 images created with BLOCK_TEXEL_VIEW_COMPATIBLE + uint UAV view; Metal's newTextureViewWithPixelFormat refuses BC->RGBA32Uint/RG32Uint (M4, macOS 26.5) → vkCreateImage VK_ERROR_FEATURE_NOT_PRESENT. No UE cvar disables (r.VT.RVT.DirectCompress only picks path).
- Result: reaches main menu, 3D menu scene black/specks, ~8-9 fps menu on M4 16GB, occasional GPU timeouts; not a benchmark.
- Tooling worth copying: Vulkan layer `layers/imagelog` logging refused images (VK_INSTANCE_LAYERS + VK_ADD_LAYER_PATH), MVK_CONFIG_LOG_LEVEL=2.
- Relevance: our known route is DXMT -dx11 (blocked by dxmt #230 query bug, GAME-COMPAT). This is the alternative; both currently unfinished. Idea: try imagelog layer in our MoltenVK lane for any UE5 game failing vkCreateImage.
- Also: FX Steam Launcher VRChat on DXMT works on M5/macOS 27.2 (https://github.com/ion-aluminium/vrchat-spout-syphon).
