# Highball maintainer answers (issues, 2026-10-29)
- Wine 10 (sikarugir r28/r29) engines cap realized font handles at 256 ("out of realized font handles") -> Source games (L4D2) freeze in match; Wine 11 engine limit is 5000. Fix: use Wine 11 engine.
- Steam's own window hangs with msync, so Highball runs the Steam UI with sync off; games started from inside that Steam window inherit sync off (slower). Quit Steam, launch the game directly so it gets msync.
- D3DMetal (4.0 beta 2/3) cannot build pipelines whose pixel shaders read SV_ShadingRate (Forza Horizon 6): black snow, possible FHE21. Workaround seen: hash-gated replacement shader overlay; D3DM_VENDOR_ID/DEVICE_ID spoof (Intel Arc A750), D3DM_MTL4=1, SteamDeck=1, D3DM_MAX_FPS.
- Control Resonant: boots only with DLSS off under D3DMetal 4 b3 (freeze at Remedy logo otherwise).
- Honkai Star Rail: black window, miHoYo anti-cheat (blocked).
- DXMT reports: RE2 Remake flicker in RPD station (M3 Pro, 4/5); Master Duel perfect (M5).
- dxmt-wine fork (elseform) carries GAMMA/xray-monolith patches on top of upstream e94c312: useful to see DLSS-upscale/NVNGX handling not in upstream.

## Font-handle cap check (static, 2026-10-29 late)
- CX Preview 20261015 and NotProton runner crossover-27.0.0.41073-fex are both Wine 11.17. cxsrc win32u/font.c: MAX_FONT_HANDLES 5000 -> "out of realized font handles" cap is NOT the 256 one; no patch needed. No err:font hits in notproton logs. L4D2/TF2 not installed, so no run test.
- msync: only CX bottles Heroic and Everything set WINEMSYNC=1. NotProton launchers have no WINEMSYNC (defaults-fex is empty) -> default off.
