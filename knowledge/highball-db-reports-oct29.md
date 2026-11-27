# Highball-db user reports #750-809 (read 2026-10-29)
Source: https://github.com/gauthierpiarrette/highball-db/issues (form: rating 1-5, renderer, chip, engine id e.g. x64-sikarugir10.0_6-r28/r29, recipes).
Pattern: ~70% rated 4-5. Most M1 reports use d3dmetal; M3+/M4/M5 mostly dxmt. Engine = Sikarugir 10.0_6.
## Blockers / failures (rating 1-3)
- Honkai: Star Rail (#798): windowed black screen on M1 with d3dmetal AND dxmt.
- Metal Slug: Awakening 2963870 (#807): no window after 35 min on M1 d3dmetal (steam.exe log attached).
- HEAVY RAIN (#767): crash within 5 s of loading screen, M1 d3dmetal.
- RAVEN II (#775): Netmarble launcher/installer fails.
- CHRONO TRIGGER (#785): "Steam app must be running" on dxvk (Steam not detected as running).
- Hellblade Senua's Sacrifice (#788): needs Steam launch option -dx11 (then fine) - same UE4 -dx11 pattern as DXMT #230.
- Witcher 3 Remastered (#791): rating 3 on M4 d3dmetal (relevant to MetalFX task).
- SkyrimSE (#751): resolution does not fit screen (dxmt, M4).
## Minor-issue patterns
- DualSense not detected on M1 under d3dmetal (#772 FNAF Into the Pit, #782 Breathedge, #799); XInput works. Tony Hawk 1+2 controller tricky.
- Games default to Ultra and run 8-10 fps on M1 (#777, #776, #808 Ad Infinitum needs all Low for 30fps): M1 base GPU-bound; lower settings.
- Botany Manor (#797): d3dmetal starts at 960x1080 squished, DXMT 1024x768 better -> per-game renderer choice.
- First-launch slowness/crash then fine on 2nd launch (#801, #770): shader/cache warmup.
- RE2 Remake (#806): 60fps on M3 Pro but light flickering in RPD station (d3dmetal).
- Hang on quit (#800 Home horror).
## Perfect (5): Control UE (dxmt M4 Pro), DiRT Rally 2.0 (dxmt M5), Portal 2 (dxvk M2), Vampire Swansong (dxmt), Castlevania LoS UE (dxmt), Deltarune, Fallout NV (wined3d), Steelrising (d3dmetal M1), Shogun Showdown, Tattoo Tycoon, Dungeons: Just Die Already, 三国志11 (dxvk M4).
How to use: when a game is owned, check this list before testing; try the alternate renderer (dxmt vs d3dmetal) on failures.
