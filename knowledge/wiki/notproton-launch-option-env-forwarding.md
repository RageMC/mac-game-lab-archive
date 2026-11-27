---
type: concept
title: NotProton launch-option env forwarding
aliases: ["notproton launch-option env forwarding"]
tools: ["dxmt", "mullion", "notproton", "rosetta"]
games: []
status: unknown
origin: fileback
updated: 2026-11-08
sources: []
---
# NotProton launch-option env forwarding

## Current
- # NotProton launch-option env forwarding (checked 2026-11-08 against the installed run script) (src: query 2026-11-08)
- The installed run script (Steam compatibilitytools.d/notproton-mullion-rosetta-41073/run, line ~1878; same in the fex lanes) passes to the game, as `--env` arguments, only env names matching (src: query 2026-11-08)
- `CX_APPLEGPTK_LIBD3DSHARED_PATH`, `Steam*`, or the prefixes `CX_GRAPHICS`, `D3DM_`, `DXMT_`, `DXVK_`, `FEX_`, `MTL_`, `ROSETTA_`, plus the fixed list CX_ROOT, CX_HOME, WINESERVER, WINEDLLPATH, WINEDLLOVERRIDES, WINEMSYNC, WINEPREFIX. (src: query 2026-11-08)
- So `CX_GRAPHICS_BACKEND=...`, `D3DM_VENDOR_ID=...`, `DXMT_*` and `MTL_HUD_ENABLED` in a Steam launch option DO reach the game. (src: query 2026-11-08)
- `MULLION_*`, `MVK_*`, `VKD3D_*`, `SDL_*`, `WINEOSYNC` and other WINE* do NOT: set them with `launchctl setenv` (the game starts through LaunchServices and inherits it). (src: query 2026-11-08)
- The 2026-11 car-mechanic-sim note that CX_GRAPHICS_BACKEND in launch options "was never applied" does not match this script version. (src: query 2026-11-08)
- tools/sweep.py now sends non-forwarded variant env through launchctl and restores it after each variant. (src: query 2026-11-08)

## Superseded
- (none yet)

## Sources
- (none yet)
Related: [[dxmt]] [[mullion]] [[notproton]] [[rosetta]]
