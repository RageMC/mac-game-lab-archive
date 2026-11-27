# Car Mechanic Simulator 2021 (1190000) — runs 10-16 (2026-10-30 23:32..10-31 01:02); earlier runs: car-mechanic-sim-2021-runs3-9
## Run 10 (2026-10-30 23:32)
- Killed leftover wineserver-arm64 from run 9 (can-run said "a game/Wine is running"; `pkill -f wineserver-arm64` fixes it).
- CORRECTION: verifier's "no CopyTexture in Player.log" was wrong (it used plain grep; use `LC_ALL=C grep -a`). Player.log (lines 58-100) DOES have HDRP `TextureXR.CreateTexture2DArrayFromTexture2D` "different master texture limits (Source 1, Destination 0)" immediately after `SteamSettings.AutoLowerSettingsOnLowSpec()` logs system info (GPU "Apple M1 Max 26542 MB", RAM 65535 MB). Still black, 60 fps (fps_min 1.9).
- global-metadata has `SetTextureQuality`, `TextureQuality`, `GetPresetForQuality`, `ScreenResolutionX/Y`, `VSync` (game's own settings class, saved on exit, not in registry since game is killed). Needs Il2CppDumper on GameAssembly.dll+global-metadata.dat to see what AutoLower does and the PlayerPrefs key names, then pre-seed the registry TextureQuality=0 (full).
- MacGameVideoFix wiki: video bridge only relevant for D3D12/UE; no Unity info. Web search found no CMS2021-specific fix.
- Next: Il2CppDumper (download into its own empty dir, run on game files copy), or pre-seed prefs via game's key names.

## Run 11 (2026-10-30 23:50, 2026-10-31 ~00:00)
- Backend switch via `launchctl setenv CX_GRAPHICS_BACKEND X` DOES take effect (unlike launch options). d3dmetal -> "Failed to initialize player / InitializeEngineGraphics failed" dialog (no D3D11 FL11 for Unity). dxvk -> same dialog. So only DXMT starts the game; it runs 60 fps but black (HDRP CopyTexture "master texture limits Source 1, Destination 0").
- Player.log has NO "LOW GFX/SYSTEM RAM WARNING - lowering texture details" line (strings in game metadata), so AutoLowerSettingsOnLowSpec did not lower textures; the texture-limit theory via low-spec is weakened. Registry has no game quality keys (UnityGraphicsQuality from run 5 is gone).
- Only runner installed: crossover-27-fex (no Rosetta runner). Killed leftover wineserver-arm64 at start (can-run blocker).
- Next: Il2CppDumper on GameAssembly/global-metadata for SteamSettings.LoadSettings/SetTextureQuality; try wrapper exe passing Unity args (-force-d3d11-... / -screen-quality); try DXMT env (DXMT_CONFIG) via launchctl; GStreamer patch needs sudo.

## Run 12 (2026-10-31 00:05)
- Re-ran on DXMT (default): identical result — black, 60.1 fps, HDRP "master texture limits Source 1, Destination 0" in Player.log, GetSharedHandle spam. Confirms it is deterministic; no env/launch-option changes made. Killed wineserver afterwards.
- Remaining untried: Il2CppDumper on SteamSettings (find real PlayerPrefs keys for TextureQuality), wrapper exe with Unity args, GStreamer patch (sudo), Rosetta runner (not installed).
- Web (run 12): Unity forum/issuetracker confirm masterTextureLimit != 0 breaks HDRP internal textures (black scene, CopyTexture error); no Wine/macOS-specific report. Supports "game sets texture quality to half-res at startup" lead; need Il2CppDumper to find the setting key.

## Run 13 (2026-10-31 00:30)
- Il2CppDumper works (dotnet in ~/.dotnet; built from github.com/Perfare/Il2CppDumper into ~/il2cpp-work/bin; output ~/il2cpp-work/out/dump.cs, stringliteral.json; run with stdin not a TTY -> harmless ReadKey exception at end). llvm-objdump (/opt/homebrew/opt/llvm/bin) can disassemble GameAssembly by VA (RVA+0x180000000 - see dump.cs "VA:").
- RDGPlayerPrefs.GetInt is a thin wrapper over Unity PlayerPrefs -> Wine registry `Software\Red Dot Games\Car Mechanic Simulator 2021`, value `<key>_h<djb2xor hash>` (hash: h=5381; h=((h<<5)+h)^c). Keys: gfx_textureSize (_h1889097721), gfx_quality, gfx_aa, gfx_ssr, gfx_vsync etc. The game never writes them (killed before save).
- SteamSettings.SetTextureQuality (VA 0x180D9E020): static field value 0/1 -> masterTextureLimit 2, 2 -> 1, 3 -> 0 (else checks a second field).
- Seeded gfx_textureSize=3 in registry: still black, "master texture limits" still x4, 60 fps. Reverted (backup lab/1190000/user.reg.bak2). Either the key isn't what feeds that field or limit isn't the cause.
- Next: disassemble LoadDefaultVideoSettings (VA 0x180D9D8D0) / LoadVideoSettings to see actual key and defaults; or consider it's DXMT-side (Source limit 1 may come from texture-streaming mip drop) and try DXMT env (DXMT_CONFIG) via launchctl.

## Run 14 (2026-10-31 00:40)
- Seeded registry (prefix compatdata/1190000/pfx/user.reg, backup lab/1190000/user.reg.bak3) `gfx_quality_h3014457134=4` + `gfx_textureSize_h1889097721=3`: the HDRP "master texture limits" error is GONE from Player.log (0 hits) -> texture-limit theory was real, but screen STILL black, 60 fps, GetSharedHandle x52 remains. So black has another cause: next suspects = GetSharedHandle/video path (wine MR11404, csmt) or HDRP/DXMT render path; check Player.log for other errors after startup, try gfx_quality other values, DXMT_CONFIG via launchctl.
- Seeds left in registry (harmless).

## Run 15 (2026-10-31 00:51)
- Re-ran with seeds (gfx_quality=4, textureSize=3): still black, 60 fps, GPU 3.3 ms (nothing heavy drawn). Player.log ends after AutoLowerSettingsOnLowSpec -> "Unloading unused assets" and then ONLY 52x GetSharedHandle; no scene-load/menu logs after. Game looks stuck in startup coroutine (CMS.Platforms.Init -> LoadSettings) waiting on a video/null-handle path, not a render bug: idle GPU supports this.
- Next: disassemble what follows LoadSettings (VA via dump.cs) to see what waits (VideoPlayer prepare?); GStreamer patch needs sudo (user); Rosetta runner not installed.

## Run 16 (2026-10-31 01:02)
- DXMT_LOG_LEVEL=info + DXMT_LOG_PATH via launchctl: log files created but 0 bytes (no warnings/errors from DXMT d3d11/dxgi). Still black, 60 fps, GPU 3.4 ms, Player.log 119 lines ending with GetSharedHandle spam. Wine log has no relevant errors.
- Conclusion: DXMT reports nothing wrong; game is stuck before first scene. Next: check whether CMS.Platforms.Init waits on Steam API/Steamworks (steam_api64 under NotProton, steam_appid), or on a Unity async op; look at what runs after LoadSettings in dump.cs; try placing steam_appid.txt / running via Steam client state check; Rosetta runner not installed; GStreamer patch needs sudo.
