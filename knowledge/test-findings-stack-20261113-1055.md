# Findings stack 2026-11-13 (test-findings-1): nothing stackable
12 items (vkd3d-proton VKD3D_CONFIG/DEBUG, MVK_CONFIG_LOG_LEVEL, MERLOT_DETACH, DXVK_DISABLE_ATOMIC64, enable_experimental_features, Bridgeplay NVAPI, BigMoeOnEdge, WINE_SIMULATE_WRITECOPY, 2 scout repos).
Lesson: GoWR (2322010) is DX12 -> D3DMetal; vkd3d-proton/MoltenVK/DXVK env vars never reach it, so the sweep matrix would only measure noise. Logging vars (VKD3D_DEBUG, MVK_CONFIG_LOG_LEVEL, breadcrumbs) cannot change fps. Only retest these if a game is routed through vkd3d-proton/MoltenVK.
Sources: https://github.com/HansKristian-Work/vkd3d-proton https://github.com/Helldez/BigMoeOnEdge https://github.com/Pab450/trackmania-mac
