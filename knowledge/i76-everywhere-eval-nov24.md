# i76-everywhere evaluation (2026-11-24, scout popular-tools find)

Repo: https://github.com/therealjkvalentine/i76-everywhere (21 stars, pushed 2026-11-05, MIT for its own scripts; game data not included, needs a GOG copy). Latest release v0.8.2 (2026-10-27); the separate Mac Kit zip was last shipped in v0.8.0 (2026-10-25).

## Verdict: not applicable now (no game owned); nothing installed
- The scout's claim of a "native Apple Silicon build" is wrong. The README says the kit "runs the original 1997 executable and changes it from the outside", and the Mac path is "about 100 to 120 fps through Wine", beta (src: README.md).
- Overlap: the same game translation runs through Wine, our NotProton/CrossOver lane. No new runner or tool to adopt.

## Reusable Wine-on-Mac findings for old DirectDraw/D3D/Glide games (from docs/guides/MAC-BUILD.md, quotes checked by hand)
- Runner: "Sikarugir Wine 10, wow64". The software renderer is "CPU→DirectDraw→OpenGL, no Metal"; "No DirectX 11 anywhere - D3DMetal is irrelevant".
- Crash on start in old fullscreen games: a "Wine virtual desktop is REQUIRED - without it the game page-faults at `01B82C26` (it calls `NtUserChangeDisplaySettings`, macOS refuses exclusive 640x480 ...)". Fix: `HKCU\Software\Wine\AppDefaults\<exe>\Explorer` Desktop=<name> + `HKCU\Software\Wine\Explorer\Desktops` <name>=1280x960. This matches what we already know: Wine bug 56478 (Apple Silicon has no low display modes, knowledge/oct29-late-dxmt-copysub-winemac-bugs.md).
- Windows that flash and vanish when another app takes focus: `HKCU\Software\Wine\Mac Driver` `WindowsFloatWhenInactive`=`all`.
- CPU busy-spin: "esync-only sends every Wine process ... into a 100%-CPU busy-spin on macOS. With msync, all of them idle at ~0-4%" -> set `WINEMSYNC=1` together with `WINEESYNC=1`.
- Don't force ddraw `renderer=gdi` when the shell creates a D3D device: it crashes. The default wined3d GL path works.
- Per-app `HKCU\Software\Wine\AppDefaults\<exe>` Version=win98 for 1997 executables.
- Microphone prompt on first launch comes from Wine CoreAudio opening the default input device; Deny is harmless.
- dgVoodoo 2.78.2 Glide -> DXVK -> MoltenVK -> Metal worked and looked best, but they parked it because "every launch re-pays a MoltenVK shader compile that cannot be persisted". The Sikarugir launcher's `CX_FWD_COMPAT_GL_CTX=1` is described as "Glide-fatal" (details in their docs/research/DXGI-DGVOODOO-RESEARCH.md, not read).

## When to revisit
Only if the user gets I'76 on GOG, or the lab takes on an old (1997-2003) DirectDraw/Glide game: start with the registry keys above.

Sources: https://github.com/therealjkvalentine/i76-everywhere ; https://github.com/therealjkvalentine/i76-everywhere/blob/main/docs/guides/MAC-BUILD.md ; https://github.com/therealjkvalentine/i76-everywhere/releases ; https://www.gog.com/en/game/interstate76 ; https://github.com/vahokif/i26 (alternative engine rebuild, credited in README)
