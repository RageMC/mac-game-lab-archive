# Car Mechanic Simulator 2021 (1190000) — summary + runs 3-9 (2026-10-30); later runs: car-mechanic-sim-2021-runs10-16
- Unity IL2CPP D3D11 x64. Needs Steam launch option `CX_GRAPHICS_BACKEND=dxmt %command%` (set for both Steam users). Without it: wined3d/Vulkan -> "Failed to initialize player / InitializeEngineGraphics failed".
- With dxmt (run 20261030-202327): 240 s up, HUD 60.1 fps avg, min 11.2, p99 33 ms, GPU 3.4 ms, DXMT D3D11 FL_11_1. BUT whole window stays BLACK (>13 min); Player.log only spams "Got null handle from IDXGIResource::GetSharedHandle" (Unity video path; game ships only tutorial_*.mp4 in StreamingAssets/Movies, no intro video).
- Space/Esc key sent via ui(): Space made Steam show "Game already running" (Steam grabbed focus) - don't send keys without focusing the game window.
- Research: wine MR11404 adds GetSharedHandle for UnityPlayer.dll (video, needs wined3d csmt=0x2, not merged); DXMT implements GetSharedHandle. Not confirmed as the cause of the black screen.
- Next: focus game window and click; rename Movies/*.mp4 to test the video theory; check dxmt log (DXMT_LOG_LEVEL) for a Present/swapchain issue; try CX_GRAPHICS_BACKEND=d3dmetal.

## Run 3 (2026-10-30 ~22:00)
- game-lab "wine_started=false/no-launch" is a FALSE detection: the game was running (process `wineserver-arm64`, pgrep pattern `wineserver( |$)` misses it). Steam then says "Game already running" on re-launch. Kill with `pkill -f "Car Mechanic Simulator 2021.exe"; pkill -f wineserver-arm64`.
- New clue: wine log shows `GStreamer-Video-CRITICAL gst_video_info_from_caps: assertion 'gst_caps_is_fixed (caps)' failed` ~1 s after window creation, right when black screen begins -> Unity VideoPlayer (intro/logo video, probably inside asset bundles) fails in winegstreamer; likely the cause. GetSharedHandle spam is the same path.
- CX_GRAPHICS_BACKEND=d3dmetal made no difference (HUD still "DXMT D3D11"); Esc with game focused: still black. macOS "find devices on local network" prompt appeared; declined.
- Movies/*.mp4 backed up in lab/1190000/movies-backup (only tutorials; not the cause).
- Next: fix winegstreamer caps for Unity video (check runner's wine for MR/patch for gst_video_info_from_caps / mfplat H264 decoder; try winetricks quartz/wmp/ffmpeg-based mf), or try Rosetta runner.

## Run 4 (2026-10-30 ~22:20, analysis only, no launch)
- Player.log must be read with `LC_ALL=C grep -a` (contains invalid UTF-8; plain grep/cut silently print nothing). Real startup log: Unity 2020.3.49f1 + HDRP, D3D11 FL11.1 on DXMT, Steam init ok, then `SteamSettings.AutoLowerSettingsOnLowSpec` runs, then HDRP `TextureXR.CreateTexture2DArrayFromTexture2D` -> "Graphics.CopyTexture source and destination have different master texture limits (Source 1, Destination 0)" repeated, followed by GetSharedHandle spam.
- Unity tracker: that CopyTexture error + black HDRP output is tied to QualitySettings.masterTextureLimit != 0 (reduced texture quality). New lead: AutoLowerSettingsOnLowSpec probably lowers texture quality (VRAM reported 26542 MB, maybe mis-read) -> HDRP internal textures break -> black. Test: find game's settings file (not in registry; look under AppData/LocalLow/Red Dot Games/... and Documents) and force texture quality to Full/high, or check how the game detects "low spec" (GPU name "Apple M1 Max" unknown, VRAM).
- Registry (user.reg) only has Screenmanager keys: fullscreen mode 1, 1920x1080 native.
- Still unconfirmed: GStreamer caps theory. CodeWeavers has no useful CMS2021 report (only 2022 Intel era). armax9 GStreamer patch needs sudo for the real runner (copy tested in ~/gst-test).

## Run 5 (2026-10-30 22:31)
- Set registry PlayerPrefs `UnityGraphicsQuality_h1669003810=5` (backup lab/1190000/user.reg.bak; key is in user.reg under Software\Red Dot Games\Car Mechanic Simulator 2021). Result: still black, 60 fps, "master texture limits" error still logged (4x), GetSharedHandle x52. The game's AutoLowerSettingsOnLowSpec likely overrides it at startup, so the texture-quality theory is untested rather than disproven.
- Unity docs/tracker: CopyTexture across different masterTextureLimit is unsupported; Texture2DArray ignores the limit (docs.unity3d.com Graphics.CopyTexture; issuetracker "texture is not rendered when texture quality is not set to full res").
- Next: find what AutoLowerSettingsOnLowSpec reads (il2cpp dump of GameAssembly / global-metadata), or force the game's own settings file; try Rosetta runner; try the GStreamer patch (needs sudo).

## Run 6 (2026-10-30 ~22:40, analysis only, no launch)
- Web searches (Unity HDRP black screen, ProtonDB CMS2021): nothing specific. Wine MR11404 (GetSharedHandle for UnityPlayer) is video-only; ProtonDB page not fetchable (JS). Generic ideas untested: PROTON_NO_D3D11-style fallbacks don't apply to NotProton.
- Registry PlayerPrefs only holds Language, Screenmanager*, UnityGraphicsQuality (=5); the game's own graphics settings are not in user.reg and no settings file exists under AppData/LocalLow (only Player.log, steam_autocloud.vdf) -> low-spec override is internal (probably written to a file later or kept in memory).
- Next: dump GameAssembly metadata for SteamSettings.AutoLowerSettingsOnLowSpec; try Rosetta runner; try GStreamer patch (sudo); try DXMT_LOG_LEVEL=info for Present issues.

## Run 7 (2026-10-30 22:46)
- Launch opts `DXMT_LOG_LEVEL=info ... %command% -window-mode windowed -screen-width 1280 -screen-height 720` (user 1003867046 only): still black, HUD still 1920x1080, 60 fps. Windowed/fullscreen mode is NOT the cause. GetSharedHandle lines absent from the wine log (they are in Player.log only).
- Still open: GStreamer caps theory (needs sudo), il2cpp dump of AutoLowerSettingsOnLowSpec, Rosetta runner.
- NOTE: launch option for user 1003867046 now carries the extra windowed args; revert to `CX_GRAPHICS_BACKEND=dxmt %command%` if desired.

## Run 8 (2026-10-30 23:10)
- Launch option CX_GRAPHICS_BACKEND=dxvk: HUD still "DXMT D3D11", still black, 60 fps; backend env appears ignored by the runner (same as d3dmetal in run 3). Restored option to dxmt.
- CodeWeavers lists CMS2021 "Runs Great" on CrossOver 26.2 (page 403 for fetch; no tips seen) -> compare how CrossOver's own bottle launches it (its wine build/GStreamer) vs NotProton.
- Still open: GStreamer caps theory (sudo), il2cpp dump of AutoLowerSettingsOnLowSpec, Rosetta runner, find how to truly switch backend.

## Run 9 (2026-10-30 23:18)
- INVALIDATES runs 3/7/8: run log `launch_args` for the game exe never contains Steam launch-option args (NotProton >=1.2.1 drops launch-option env/args). So CX_GRAPHICS_BACKEND=*, -window-mode, DXMT_LOG_LEVEL in launch options were never applied; the runner always uses DXMT. Use `launchctl setenv` for env (unset afterwards). Unity cmd-line args have no known route (try a custom-exe/wrapper, NotProton v1.2.2 "custom executable").
- With GST_DEBUG via launchctl: vtdechw (VideoToolbox H.264) decodes several streams fine at startup; only one `gst_video_info_from_caps` CRITICAL. GStreamer theory now weak.
- Still black at 59.7 fps; Player.log last non-spam entry is again HDRP `TextureXR.CreateTexture2DArrayFromTexture2D` "different master texture limits (Source 1, Destination 0)" -> HDRP global resources fail to init => black. Best lead.
- Next: find how to force QualitySettings.masterTextureLimit=0 (registry UnityGraphicsQuality at other indices 0..N, or wrapper exe passing `-force-low-mips`-style args); try Rosetta runner (~/Library/Application Support/notproton/runners).
