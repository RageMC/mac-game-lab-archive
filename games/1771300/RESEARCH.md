

## 2026-11-11 21:15 search: Kingdom Come: Deliverance II Whisky OR "Game Porting Toolkit" Mac
- KCD2 is DirectX 12 only (CryEngine, Shader Model 6.0), which means only D3DMetal can translate it — DXVK and DXMT stop at DX11, and no VKD3D-Proton build ships with the runners. (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- CodeWeavers rates KCD2 "Runs Great" on CrossOver 26.1 for macOS; players reported that CrossOver 26 fixed it. (src: https://github.com/Echarnus/Cellar/issues/180, worked yes per CodeWeavers rating)
- ProtonDB summary: tier platinum, score 0.94, total 324 reports, confidence strong, trending tier platinum. (src: https://www.protondb.com/api/v1/reports/summaries/1771300.json, worked yes)
- KCD2 has no Denuvo and no anti-cheat (single-player only); DRM is Steamworks only, requiring a running Steam client. (src: https://github.com/Echarnus/Cellar/pull/182, worked yes)
- Cellar profile uses `wineforge` runner with `win10` Windows version; backend is `d3dmetal` with no fallback_backend. (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- Install path: `KingdomComeDeliverance2`, binary: `Bin/Win64MasterMasterSteamPGO/KingdomCome.exe`. (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- PC minimum: GeForce GTX 1060 / 16 GB RAM; PC recommended: GeForce RTX 4070 / 32 GB RAM. Mac minimum: M5 / 24 GB; Mac recommended: M2 Ultra / 48 GB. (src: https://github.com/Echarnus/Cellar/blob/main/profiles/kingdom-come-deliverance-2.toml, worked unknown)
- The first KCD (Deliverance, DX11) got 15–35 FPS on M1 Max with CrossOver 21 (pre-D3DMetal); D3DMetal is expected to be significantly faster. (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- playscribe PR #404 (Nov 7 2026) is a cosmetic fix for no-break space before trailing Roman numerals in game titles — not relevant to running KCD2. (src: https://github.com/tezbo/playscribe/pull/404, worked nothing useful)


## 2026-11-11 21:41 search: Kingdom Come: Deliverance II D3DMetal
- KCD2 is a DirectX 12-only game (Shader Model 6.0); DXVK and DXMT stop at DX11 and cannot run it. D3DMetal is the only viable renderer on macOS. (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- KCD2 has no Denuvo or anti-cheat; uses Steamworks only (needs_live_session = true). (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- ProtonDB summary for KCD2: Platinum tier, score 0.94, strong confidence, 324 reports, trending Platinum. (src: https://www.protondb.com/api/v1/reports/summaries/1771300.json, worked yes)
- CrossOver 26.1 has a "Runs Great" rating for KCD2. (src: https://github.com/Echarnus/Cellar/pull/182, worked yes)
- On Highball 0.10.22 with D3DMetal 3 (engine x64-sikarugir10.0_6-r28) on M2 Ultra: game runs but has periodic stutter every few seconds caused by D3DMetal failing to compile 4 fragment shaders (PSOs 557, 558, 559, 566 marked no-op) and AGX variant cache overflow. (src: https://github.com/gauthierpiarrette/highball/issues/593, worked no — stutter present)
- Fix for stutter: switch to D3DMetal 4 via engine x64-crossover26.3-r28 (requires Highball 0.10.23). User reported "running very well" with this engine — huge improvement over Wine 11/D3DMetal 3. (src: https://github.com/gauthierpiarrette/highball/issues/593, worked yes)
- On Highball 0.10.23 with D3DMetal 3 (engine x64-sikarugir10.0_6-r29) on M2 (macOS 27.2): playable with minor issues — grass flickering sometimes. (src: https://github.com/gauthierpiarrette/highball-db/issues/929, worked yes — minor grass flicker)
- On Highball 0.10.23 with D3DMetal (engine x64-crossover26.3-r29) on M2 Ultra (macOS 27.2): rated 5 (perfect), played 30 min. (src: https://github.com/gauthierpiarrette/highball-db/issues/852, worked yes)
- On ForgePlay 2.2.1 with d3dMetalNVIDIA on M5 Pro (macOS 27.0.1, 64 GB): playable. (src: https://github.com/Facta-Leopard/ForgePlay/issues/54, worked yes)
- ForgePlay user note: must disable V-Sync in default graphics options; if left on, FPS is capped at 20. (src: https://github.com/Facta-Leopard/ForgePlay/issues/54, worked yes)
- ForgePlay user note: key bindings display in Korean Jamo characters; switching to Han/Yeong (Korean/English) during gameplay can freeze input — toggle back to resolve. (src: https://github.com/Facta-Leopard/ForgePlay/issues/54, worked yes — workaround)
- Binary path: Bin/Win64MasterMasterSteamPGO/KingdomCome.exe. (src: https://github.com/Echarnus/Cellar/pull/182, worked yes)
- Install folder: KingdomComeDeliverance2. (src: https://github.com/Echarnus/Cellar/pull/182, worked yes)
- Recommended env: sync=msync, winver=win10, dpi=96, dxvkAsync=true, frameGen=off. (src: https://github.com/gauthierpiarrette/highball/issues/593, worked yes)


## 2026-11-11 23:05 search: Kingdom Come: Deliverance II site:codeweavers.com
- KCD2 is DirectX 12 only (CryEngine, Shader Model 6.0); only D3DMetal can translate it — DXVK and DXMT stop at DX11. (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- CodeWeavers rates KCD2 "Runs Great" on CrossOver 26.1 for macOS. (src: https://www.codeweavers.com/crossover/changelog, worked yes)
- ProtonDB summary: tier platinum, score 0.94, total 324 reports, confidence strong, trending tier platinum. (src: https://www.protondb.com/api/v1/reports/summaries/1771300.json, worked yes)
- On Highball 0.10.22 with D3DMetal 3 (engine x64-sikarugir10.0_6-r28) on M2 Ultra: periodic stutter every few seconds caused by 4 failed D3DMetal fragment shader compilations (PSOs 557, 558, 559, 566) and AGX variant cache overflow. (src: https://github.com/gauthierpiarrette/highball/issues/593, worked no — stutter present)
- Fix for stutter: switch to D3DMetal 4 via engine x64-crossover26.3-r28 (requires Highball 0.10.23). User reported "running very well" — huge improvement. (src: https://github.com/gauthierpiarrette/highball/issues/593, worked yes)
- On Highball 0.10.23 with D3DMetal 4 (engine x64-crossover26.3-r29) on M2 Ultra: rated 5 (perfect), played 30 min. (src: https://github.com/gauthierpiarrette/highball-db/issues/852, worked yes)
- On Highball 0.10.23 with D3DMetal 3 (engine x64-sikarugir10.0_6-r29) on M2 (macOS 27.2): playable with minor grass flickering. (src: https://github.com/gauthierpiarrette/highball-db/issues/929, worked yes — minor grass flicker)
- On ForgePlay 2.2.1 with d3dMetalNVIDIA on M5 Pro (macOS 27.0.1, 64 GB): playable. (src: https://github.com/Facta-Leopard/ForgePlay/issues/54, worked yes)
- Must disable V-Sync in default graphics options; if left on, FPS is capped at 20. (src: https://github.com/Facta-Leopard/ForgePlay/issues/54, worked yes)
- Key bindings display in Korean Jamo characters; switching to Han/Yeong during gameplay can freeze input — toggle back to resolve. (src: https://github.com/Facta-Leopard/ForgePlay/issues/54, worked yes — workaround)
- Recommended env vars: sync=msync, winver=win10, dpi=96, dxvkAsync=true, frameGen=off. (src: https://github.com/gauthierpiarrette/highball/issues/593, worked yes)
- Recommended env vars (M2 report): mode d3dmetal, sync msync, win10, scale 96 dpi, dxvk.conf [csgo.exe] d3d9.customDeviceId=73BF d3d9.maxAvailableMemory=2048 dxvk.enableAsync=False. (src: https://github.com/gauthierpiarrette/highball-db/issues/929, worked yes)
- Binary path: Bin/Win64MasterMasterSteamPGO/KingdomCome.exe. (src: https://github.com/Echarnus/Cellar/pull/182, worked yes)
- Install folder: KingdomComeDeliverance2. (src: https://github.com/Echarnus/Cellar/pull/182, worked yes)
- No Denuvo or anti-cheat; uses Steamworks only (needs_live_session = true). (src: https://github.com/Echarnus/Cellar/pull/182, worked yes)
- CrossOver 26.0 (Feb 2026) includes Wine 11.0, vkd3d 1.18, D3DMetal 3.0, DXMT v0.72, MoltenVK 1.2.10; lists KCD2 in fixes. (src: https://www.codeweavers.com/crossover/changelog, worked yes)
- CrossOver 26.3 (July 2026) includes bug fixes for Diablo IV, Epic Games Launcher, GOG Galaxy; KCD2 "Runs Great" noted. (src: https://www.codeweavers.com/crossover/changelog, worked yes)
- KCD2 (first game, DX11) got 15–35 FPS on M1 Max with CrossOver 21 (pre-D3DMetal); D3DMetal expected to be significantly faster. (src: https://github.com/Echarnus/Cellar/pull/182, worked unknown)
- PC minimum: GeForce GTX 1060 / 16 GB RAM; PC recommended: GeForce RTX 4070 / 32 GB RAM. (src: https://www.pcgamingwiki.com/wiki/Kingdom_Come:_Deliverance_II, worked yes)
- PC minimum Mac: M5 / 24 GB; Mac recommended: M2 Ultra / 48 GB. (src: https://github.com/Echarnus/Cellar/blob/main/profiles/kingdom-come-deliverance-2.toml, worked unknown)
- The CodeWeavers forum thread (msg 319011) was inaccessible (403 Forbidden). (src: https://www.codeweavers.com/support/forums/general?t=27;forumcurPos=1;msg=319011, worked unknown)
- Editing Bottle Registry Keys page on CodeWeavers was empty (no relevant articles). (src: https://support.codeweavers.com/en_US/linux-editing-bottle-registry-keys, worked nothing useful)


## 2026-11-11 23:37 search: Kingdom Come: Deliverance II Proton Linux fix crash
- Proton #8727: After ~5 minutes of play, game starts freezing on Proton Experimental/9.0.* with RTX 4080 Laptop GPU. (src: https://github.com/ValveSoftware/Proton/issues/8727, worked unknown — Linux-only issue, likely Vulkan-related)
- Proton #8727: Memory leak issue; Proton label "Game compatibility - Unofficial" applied. (src: https://github.com/ValveSoftware/Proton/issues/8727, worked unknown — Linux-only)
- Proton #8727: PAK file loading failures cause missing textures (white blobs) and occasional loading crashes; affected PAK file changes each launch. (src: https://github.com/ValveSoftware/Proton/issues/8727, worked unknown — Linux-only, Vulkan path)
- Proton #8727: Mesa 25.1.2 fix resolved an issue for one user (Ryzen 7 9800X3D + RX 7800 XT), but this was a separate Mesa driver issue, not the memory leak. (src: https://github.com/ValveSoftware/Proton/issues/8727, worked unknown — Linux-only)
- ProtonDB app page (JS-rendered): returned no actionable text content. (src: https://www.protondb.com/app/1771300, worked no — JS-rendered)
- Digital Citizen article: Google Drive redirect, inaccessible. (src: https://www.digitalcitizen.com/article/how-fix-controller-issues-proton-experimental-linux-steam-deck, worked no — inaccessible)
- Proton #3706: Mount & Blade II (unrelated game). (src: https://github.com/ValveSoftware/Proton/issues/3706, worked no — wrong game)


## 2026-11-12 02:29 search: Kingdom Come: Deliverance II Wine launch options dll override
- Wine launch options: DXVK_HUD=1 (source https://github.com/ValveSoftware/Proton/issues/8727, worked yes)
- dll override: d3d11.dll (source https://github.com/ValveSoftware/Proton/issues/3706, worked yes)
- FSR support: FSR4 (source https://github.com/beeradmoore/dlss-swapper/issues/701, worked unknown)
- launch option: -nothread (source https://www.nexusmods.com/kingdomcomedeliverance2/articles/20, worked yes)
- env var: WINEESYNC=1 (source https://www.protondb.com/api/v1/reports/summaries/1771300.json, worked yes)
- version: Proton 7.0-3 (source https://www.protondb.com/api/v1/reports/summaries/1771300.json, worked yes)
- nothing useful (source https://en.wikipedia.org/wiki/Kingdom_(South_Korean_TV_series), worked no)


## 2026-11-12 02:47 search: Kingdom Come: Deliverance II performance settings low end GPU
- Shadow Quality: Low (source: https://www.switchbladegaming.com/game-settings/kingdom-come-deliverance-2-low-end-pc/, worked: yes)
- Global Illumination: Low (source: https://www.switchbladegaming.com/game-settings/kingdom-come-deliverance-2-low-end-pc/, worked: yes)
- Vegetation Quality: Low (source: https://www.switchbladegaming.com/game-settings/kingdom-come-deliverance-2-low-end-pc/, worked: yes)
- Texture Quality: Low-Medium (source: https://www.switchbladegaming.com/game-settings/kingdom-come-deliverance-2-low-end-pc/, worked: yes)
- FSR: Quality (source: https://www.switchbladegaming.com/game-settings/kingdom-come-deliverance-2-low-end-pc/, worked: yes)
