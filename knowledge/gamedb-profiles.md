# Per-game profile databases (Whisky GameDB, Wyn, WineForge) — 2026-10-28
Rows live in ~/src/GAME-COMPAT.md ("Per-game env vars / overrides" section). Do not duplicate.

## Current state
- Whisky GameDB: raw URL https://raw.githubusercontent.com/frankea/Whisky/main/WhiskyKit/Sources/WhiskyKit/GameDatabase/Resources/GameDB.json (root GameDB.json 404s). 83 entries, schema: entries[].variants[].{settings, environmentVariables, dllOverrides, winetricksVerbs, testedWith}, knownIssues, antiCheat, rating. Of owned appids only Terraria (105600). Env vars are rare: `D3DM_SUPPORT_DXR=0` (Cyberpunk/Elden Ring/Hogwarts), `PULSE_LATENCY_MSEC=60` (Hades), `DXVK_ASYNC=1` (Skyrim modded), `WINE_LARGE_ADDRESS_AWARE=1` (RDR2). DLL overrides: `ubiorbitapi_r2_loader=n,b` (Ubisoft), `dxgi,d3d11=n,b` (Space Marine).
- Wyn (JellyBean47/wyn, v1.1): JSON API https://wyn-dev.com/api/v1/steam/{appid}.json, /games/{slug}.json, /games.json, llms.txt. 118 profiles, 103 guessed. Owned: Terraria (DXVK), Enshrouded (`WINEDLLOVERRIDES=vulkan-1=b`, `MVK_CONFIG_USE_METAL_PRIVATE_API=1`). D3DMetal profiles share `WINEDLLOVERRIDES=d3d11,dxgi,d3d12,d3d10,atidxx64,nvapi64,nvngx=b`, `MTL_HUD_ENABLED=0`, `D3DM_ENABLE_METALFX=0`, `D3DM_SHOW_HUD_STATS=0`.
- WineForge (Alien4042x): no per-game profile files; README only sets `GRAPHICS_BACKEND=dxmt`, `DXMT_ENABLE_NVEXT=1`, `D3DMETAL_UPSCALER_PROFILE=amd|nvidia`. Per-game settings owned by host app / WineForge-Steam (unread).
- Nokcandu-Profiles (seastwood, 2026-10-28): GitHub issues API returns only 5 profiles (Diablo II Resurrected #9, CS:Source #8, CS2 #7, Warcraft III Frozen Throne #4, StarCraft Remastered #3), all "Works great"; none of the 7 owned appids (Terraria, Necesse, Enshrouded, tModLoader, Geometry Dash, AION 2, Steamworks Redist), so no env/DLL overrides to add.

## Open questions
- WineForge-Steam client profiles; Wyn RDR2 notes (long) not fully read.
- No recipe smoke-tested (nothing safe/new for the 7 owned games).

## Key links
https://github.com/frankea/Whisky | https://wyn-dev.com/llms.txt | https://github.com/Alien4042x/WineForge
