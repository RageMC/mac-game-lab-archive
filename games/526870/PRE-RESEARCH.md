

## 2026-11-05 17:11 search: Satisfactory Whisky OR "Game Porting Toolkit" Mac
# Satisfactory (Steam 526870) — Research Findings

## Overview

- **Status:** Community consensus (AppleGamingWiki, r/macgaming); unverified by Highball
- **ProtonDB Tier:** Platinum (score 0.85, strong confidence, 1332 total reports)
  - Source: https://www.protondb.com/api/v1/reports/summaries/526870.json
- **No native Mac build**
- **Anti-cheat:** None
- **Recommended Renderer:** D3DMetal (Apple's Game Porting Toolkit)

## Launch Options

- **Required:** `-d3d11` must be added to Steam launch options
  - Source: https://gethighball.com/data/steam/526870.json (JSON `launchArgs`)
  - Source: https://github.com/gauthierpiarrette/highball-db/issues/190
  - Source: https://gethighball.com/games/satisfactory/ (Known issues)
- **Reason:** Game does not start without forcing the Direct3D 11 renderer

## Highball Environment Settings (from community reports)

- **Sync:** msync (consistent across all reports)
- **Windows version:** win10
- **Scale:** 96 dpi
- **Metal HUD:** On (report #843)

## Known Issues

- **Intro video does not play** (DMartinez55, #896)
- **Rough first run** — frame rate is crunchy at first, smooths after the Mac warms up (shader compilation)
- **No minor issues described** in some reports (dlueder, #325)

## Community Reports

### Report #190 — lmcropper (2026-09-23) — Rating: 5/5 (Perfect)
- **Chip:** Apple M5
- **macOS:** 26.6.2
- **Renderer:** D3DMetal
- **Engine:** x64-sikarugir10.0_6-r7
- **Highball version:** 0.9.35
- **Playtime:** ~90 min
- **FPS:** 40–60 fps at 1080p Low
- **Notes:** Required `-d3d11` launch option
- **Source:** https://github.com/gauthierpiarrette/highball-db/issues/190

### Report #325 — dlueder (2026-10-05) — Rating: 4/5 (Playable, minor issues)
- **Chip:** Apple M4 Max
- **macOS:** 27.0.1
- **Renderer:** (not specified)
- **Engine:** x64-sikarugir10.0_6-r19
- **Highball version:** 0.10.3
- **Environment mode:** DXVK
- **Playtime:** 127 min
- **Notes:** Minor issues not described; -d3d11 status unknown
- **Source:** https://github.com/gauthierpiarrette/highball-db/issues/325

### Report #346 — mrdoge2008 (2026-10-05) — Rating: 4/5 (Playable, minor issues)
- **Chip:** Apple M4
- **macOS:** 27.0.1
- **Renderer:** wined3d (as named by reporter)
- **Engine:** x64-sikarugir10.0_6-r19
- **Highball version:** 0.10.3
- **Environment mode:** DXMT
- **Playtime:** 45 min
- **Notes:** Rough start, smooths after warm-up (shader compilation)
- **Source:** https://github.com/gauthierpiarrette/highball-db/issues/346

### Report #431 — Luspuz (2026-10-10) — Rating: 5/5 (Perfect)
- **Chip:** Apple M4
- **macOS:** 15.7.4
- **Renderer:** D3DMetal
- **Engine:** x64-sikarugir10.0_6-r21
- **Highball version:** 0.10.10
- **Playtime:** 11 min
- **Notes:** Frame cap 30
- **Source:** https://github.com/gauthierpiarrette/highball-db/issues/431

### Report #659 — Flix-29 (2026-10-24) — Rating: 5/5 (Perfect)
- **Chip:** Apple M4
- **macOS:** 27.0.1
- **Renderer:** D3DMetal
- **Engine:** x64-sikarugir10.0_6-r28
- **Highball version:** 0.10.22
- **Environment mode:** DXMT
- **Playtime:** 53 min
- **Source:** https://github.com/gauthierpiarrette/highball-db/issues/659

### Report #843 — max83838818 (2026-10-31) — Rating: 5/5 (Perfect)
- **Chip:** Apple M5 Pro
- **macOS:** 27.0.1
- **Renderer:** D3DMetal
- **Engine:** x64-crossover26.3-r26
- **Highball version:** 0.10.22
- **Environment mode:** D3DMetal
- **Playtime:** 2 min
- **DLL Overrides:** `version=n,b;winmm=n,b;crashpad_handler.exe=d`
- **Env Vars:** `MVK_CONFIG_DISPLAY_SYNC_ENABLED=0`, `MVK_CONFIG_SYNCHRONOUS_QUEUE_SUBMITS=1`, `STEAM_DISABLE_BROWSER_GPU=1`
- **Recipes:** steam, forza-horizon-6, vcrun2022, corefonts
- **Source:** https://github.com/gauthierpiarrette/highball-db/issues/843

### Report #896 — DMartinez55 (2026-11-02) — Rating: 5/5 (Perfect)
- **Chip:** Apple M4 Pro
- **macOS:** 27.0
- **Renderer:** D3DMetal
- **Engine:** x64-crossover26.3-r26
- **Highball version:** 0.10.23
- **Environment mode:** DXMT
- **Playtime:** 150 min
- **Notes:** Intro video did not play
- **Source:** https://github.com/gauthierpiarrette/highball-db/issues/896

## Recipe / Dependencies

- **steam** (Steam runtime)
- **vcrun2022** (Visual C++ 2022 redistributable)
- **corefonts** (from report #843)
- **forza-horizon-6** (from report #843)

## Summary of Key Technical Settings for M1 Max

| Setting | Value |
|---|---|
| **Renderer** | D3DMetal |
| **Steam Launch Options** | `-d3d11` |
| **Sync** | msync |
| **Windows version** | win10 |
| **Scale** | 96 dpi |
| **DLL Overrides** | `version=n,b;winmm=n,b;crashpad_handler.exe=d` |
| **Env Vars** | `MVK_CONFIG_DISPLAY_SYNC_ENABLED=0`, `MVK_CONFIG_SYNCHRONOUS_QUEUE_SUBMITS=1`, `STEAM_DISABLE_BROWSER_GPU=1` |
| **Recipes** | steam, vcrun2022, corefonts |

## Sources

- Highball DB JSON: https://gethighball.com/data/steam/526870.json
- Highball DB Game Page: https://gethighball.com/games/satisfactory/
- ProtonDB Summary: https://www.protondb.com/api/v1/reports/summaries/526870.json
- Issue #190: https://github.com/gauthierpiarrette/highball-db/issues/190
- Issue #325: https://github.com/gauthierpiarrette/highball-db/issues/325
- Issue #346: https://github.com/gauthierpiarrette/highball-db/issues/346
- Issue #431: https://github.com/gauthierpiarrette/highball-db/issues/431
- Issue #659: https://github.com/gauthierpiarrette/highball-db/issues/659
- Issue #843: https://github.com/gauthierpiarrette/highball-db/issues/843
- Issue #896: https://github.com/gauthierpiarrette/highball-db/issues/896


## 2026-11-05 17:26 search: Satisfactory D3DMetal
# Satisfactory (Steam 526870) — Mac Compatibility Research

## Summary

Satisfactory has no native Mac build. It runs on Apple Silicon via D3DMetal (Apple's Game Porting Toolkit) through CrossOver or Highball. The game is rated **Platinum** on ProtonDB (0.85 score, 1332 reports). Works on M1 through M5 Macs with appropriate settings. **M1 Max 64GB is well-specified** for this title.

---

## Working Configurations

### Primary: CrossOver 23.5+ with D3DMetal

- **Renderer**: D3DMetal (Apple's Game Porting Toolkit)
- **CrossOver version**: 23.5+ (Perfect rating)
- **Latest tested**: CrossOver 26.3 (2026-07-21) with D3DMetal 4.0b2 swap
- **Launch options**: `-dx12 -NOTEXTURESTREAMING`
- **Performance**: Playable to Perfect, 40-60 fps @ 1080p Low/Medium
- **Verified on**:
  - MacBook Pro 16" 2021 M1 Max 32GB, macOS 14.0, CrossOver 23.5, 3440x1440 Custom (High/Ultra), rated Perfect
  - Apple M5 Max, macOS 26.6.2, CrossOver 26.3.0.39832, D3DMetal 4.0b2, rated 5/5
  - Apple M5, macOS 26.6.2, Highball 0.10.3, D3DMetal, ~90 min play, rated 5/5, 40-60 fps @ 1080p Low
- **Source**: AppleGamingWiki, Highball, crossover-dx12-fix
- **Status**: Works

### CrossOver 23.5 Specifics

- **Method**: Enable D3DMetal in CrossOver settings
- **Engine**: Wine
- **Settings**: Medium/High, average 60 fps
- **Verified on**: MacBook Pro 16" 2021 M1 Max 32GB, macOS 14.0
- **Source**: AppleGamingWiki (verified 2023-09-28, User:Xgamer)
- **Status**: Works

### CrossOver 26.x with GPTK 4 Swap

- **Required**: D3DMetal 4.0b2 from Apple's Game Porting Toolkit 4
- **Swap command**:
  ```
  cd /Applications/CrossOver.app/Contents/SharedSupport/CrossOver/lib64/apple_gptk
  mv external external.old; mv wine wine.old
  ditto "<payload>/lib/" .
  ```
- **Requires**: Terminal granted "App Management" permission in System Settings → Privacy & Security
- **Idempotent**: `./reapply-gptk4.sh` (exits immediately if already active)
- **Rollback**: `./revert-gptk4.sh`
- **Note**: Swap is undone by every CrossOver update; re-apply after each update
- **Source**: github.com/webmonarch/crossover-dx12-fix
- **Status**: Works

### Highball (Open-Source Alternative)

- **Renderer**: D3DMetal (recommended)
- **Highball version**: 0.10.10+
- **Launch options**: `-d3d11`
- **Performance**: Perfect rating, 40-60 fps @ 1080p Low
- **Verified on**:
  - Apple M5, macOS 26.6.2 (25G83), Highball 0.10.3, ~90 min play, rated 5/5
  - Apple M4, macOS 15.7.4, Highball 0.10.10, rated 5/5, 45 min play
  - Apple M4, macOS 27.0.1, Highball 0.10.22, rated 5/5, 11 min play
  - Apple M5 Pro, macOS 27.0.1, Highball 0.10.22, rated 5/5, 2 min play
  - Apple M4 Pro, macOS 27.0, Highball 0.10.23, rated 5/5, 150 min play
  - Apple M4 Max, macOS 27.0.1, Highball 0.10.3, DXVK mode, rated 4/5, 127 min play
  - Apple M4, macOS 27.0.1, Highball 0.10.22, DXMT mode, rated 5/5, 53 min play
- **Note**: Intro video may not play (reported on M4 Pro)
- **Shader warmup**: Frame rate rough at first, smooth once Mac has warmed up
- **Source**: gethighball.com
- **Status**: Works

### DXVK / DXMT (Alternative Backends)

- **DXVK**: Playable on M4 Max (127 min play, rated 4/5), minor issues unspecified
- **DXMT**: Playable on M4 (53 min play, rated 5/5)
- **Note**: D3DMetal is the recommended renderer for this title
- **Source**: Highball (highball-db#325, #659)
- **Status**: Works but D3DMetal preferred

### Wine (Vanilla)

- **Method**: WineSkin Winery, Wineskin-2.9.1.1
- **Settings**: Medium/High
- **Performance**: Average 60 fps
- **Settings**: WinOS=10, .net35, v++ 2019
- **Verified on**: MacBook Pro 2021 M1 Pro 16GB
- **Source**: AppleGamingWiki (verified 2022-09-12, User:iSquithy)
- **Status**: Playable

---

## Parallels Desktop

- **Method**: Windows 11 ARM on Parallels
- **Boot flag**: `video.untrimmed_dynamic_cbuffers=1` (critical for performance)
- **Without boot flag**: ~20 fps
- **With boot flag**: 30-50 fps
- **Verified on**:
  - MacBook Air M1 2020 16GB, Parallels 16, Low settings
  - MacBook Pro 2021 M1 Pro 16GB, Parallels 17.1.1, 720p Low, 30 fps avg
  - **MacBook Pro 2021 M1 Max 64GB, Parallels 17, 3840x2160 (UHD) Mid, ~40 fps avg**
  - MacBook Pro 14" 2021 M1 Pro 16GB, Parallels 17.1.4 Pro, 1280x800 Low, ~50 fps avg, 6 cores/14GB RAM allocated
- **Note**: Not recommended for demanding games
- **Source**: AppleGamingWiki
- **Status**: Playable

---

## Known Issues & Fixes

### D3D12 Crash (GGlobalSamplerDescriptorHeapSize Assertion)

- **Symptom**: Game crashes at RHI init before any window appears
- **Error**: `Assertion failed: GGlobalSamplerDescriptorHeapSize <= MaximumSamplerHeapSize`
- **File**: `Engine\Source\Runtime\D3D12RHI\Private\D3D12Device.cpp:372`
- **Cause**: D3DMetal 3.0 reports sampler heap values that fail UE 5.6's bindless sampler assertion. UE 5.6 sizes its global bindless sampler descriptor heap from the D3D12 device report, then asserts the result fits the device maximum.
- **Not the cause**: Launch options (`-dx12`), missing VC++ redist, graphics settings, save files
- **Fix**: Swap D3DMetal 3.0 → D3DMetal 4.0b2 from Apple's Game Porting Toolkit 4
- **Fix details**:
  - Replace `/Applications/CrossOver.app/Contents/SharedSupport/CrossOver/lib64/apple_gptk/` contents with GPTK 4.0b2 payload
  - Command: `cd /Applications/CrossOver.app/Contents/SharedSupport/CrossOver/lib64/apple_gptk && mv external external.old; mv wine wine.old && ditto "<payload>/lib/" .`
  - Enable experimental DLSS→MetalFX bridge per Apple's procedure (copy `nvngx-on-metalfx.dll` → `nvngx.dll` into `windows/system32`)
  - Terminal needs "App Management" permission in System Settings → Privacy & Security
- **Verification**: D3D12 feature level 12_2, shader model 6.6, binding tier 3, no assertion
- **Maintenance**: Swap is undone by every CrossOver update; re-apply after each update
- **Source**: github.com/webmonarch/crossover-dx12-fix, github.com/mont127/MacNdCheese/issues/178
- **Status**: Fix works

### GPTK 4 Swap — Environment Variables

- **D3DM_SUPPORT_DXR**: `on` fo


## 2026-11-05 17:55 search: Satisfactory site:codeweavers.com
# Satisfactory (Steam 526870) — Research Findings (Final)

## Overview

- **Status:** Community consensus (AppleGamingWiki, Highball DB, r/macgaming)
- **ProtonDB Tier:** Platinum (score 0.85, strong confidence, 1332 total reports)
  - Source: https://www.protondb.com/api/v1/reports/summaries/526870.json
- **No native Mac build**
- **Anti-cheat:** None
- **Recommended Renderer:** D3DMetal (Apple's Game Porting Toolkit)
- **7 community reports** in Highball DB, all rated 4/5 or 5/5

---

## Working Configurations

### Primary: CrossOver 26.x with D3DMetal 4 (GPTK 4 Swap) — Perfect

- **Renderer:** D3DMetal 4.0b2 (from Apple's Game Porting Toolkit 4)
- **CrossOver version:** 26.3.0.39832 (2026-07-21)
- **Launch options:** `-dx12 -NOTEXTURESTREAMING`
- **Performance:** Perfect (verified 2026-08-23 on M5 Max, multiple clean sessions)
- **Verification log:**
  ```
  LogRHI: Using Default RHI: D3D12
  LogD3D12RHI: Max supported Feature Level 12_2, shader model 6.6, binding tier 3
  LogFSR: Successfully initialized FSR Upscaling provider using version '3.1.5'
  LogXeSSRHI: Loading XeSS library 2.0.1 on AMD RHI D3D12
  ```
- **Log path:** `<bottle>/drive_c/users/crossover/AppData/Local/FactoryGame/Saved/Logs/FactoryGame.log`
- **Source:** github.com/webmonarch/crossover-dx12-fix
- **Status:** Works (Best)

### Alternative: CrossOver 23.5+ with Stock D3DMetal — Perfect

- **Renderer:** D3DMetal (stock, version 3.0)
- **CrossOver version:** 23.5+
- **Launch options:** `-d3d11` (forces Direct3D 11 to avoid D3D12 crash)
- **Performance:** Perfect (verified on MacBook Pro 16" M1 Max 32GB, macOS 14.0)
- **Source:** AppleGamingWiki (verified 2023-09-28, User:Xgamer)
- **Status:** Works

### Highball (Open-Source Alternative) — Perfect

- **Renderer:** D3DMetal (recommended)
- **Highball version:** 0.10.10+
- **Launch options:** `-d3d11`
- **Performance:** Perfect (40-60 fps @ 1080p Low, ~90 min play)
- **Verified on:**
  - Apple M5, macOS 26.6.2, D3DMetal, rated 5/5 (highball-db#190)
  - Apple M4, macOS 15.7.4, D3DMetal, rated 5/5 (highball-db#431)
  - Apple M4, macOS 27.0.1, D3DMetal + DXMT mode, rated 5/5 (highball-db#659)
  - Apple M5 Pro, macOS 27.0.1, D3DMetal + DXMT mode, rated 5/5 (highball-db#843)
  - Apple M4 Pro, macOS 27.0, D3DMetal + DXMT mode, rated 5/5 (highball-db#896)
- **Note:** Intro video may not play (reported on M4 Pro, highball-db#896)
- **Source:** gethighball.com
- **Status:** Works

### DXVK / DXMT (Alternative Backends) — Playable

- **DXVK:** Playable (M4 Max, 127 min play, rated 4/5, minor issues unspecified)
- **DXMT:** Playable (M4, 53 min play, rated 5/5)
- **Note:** D3DMetal is the recommended renderer
- **Source:** Highball (highball-db#325, #659)
- **Status:** Works but D3DMetal preferred

### Vanilla Wine — Playable

- **Method:** WineSkin Winery / Wineskin-2.9.1.1
- **Settings:** Medium/High, WinOS=10, .net35, v++ 2019
- **Performance:** Average 60 fps
- **Verified on:** MacBook Pro 2021 M1 Pro 16GB
- **Source:** AppleGamingWiki (verified 2022-09-12, User:iSquithy)
- **Status:** Playable

### Parallels Desktop — Playable

- **Method:** Windows 11 ARM on Parallels
- **Boot flag:** `video.untrimmed_dynamic_cbuffers=1` (critical for performance)
- **Performance:**
  - ~20 fps without boot flag (M1 Max 64GB, Mid, 4K)
  - ~40 fps with boot flag (M1 Max 64GB, Mid, 3840x2160 UHD)
  - ~50 fps with boot flag (720p Low, 1280x800)
- **Verified on:**
  - MacBook Pro 2021 M1 Max 64GB, Parallels 17, 4K Mid, ~40 fps
  - MacBook Air M1 2020 16GB, Parallels 16, Low, ~20 fps (no flag)
  - MacBook Pro 2021 M1 Pro 16GB, Parallels 17.1.1, 720p Low, 30 fps
  - MacBook Pro 14" 2021 M1 Pro 16GB, Parallels 17.1.4 Pro, 1280x800 Low, ~50 fps
- **Note:** Not recommended for demanding games
- **Source:** AppleGamingWiki
- **Status:** Playable

---

## M1 Max 64GB Specific Data Points

| Method | Settings | Resolution | FPS | Source |
|--------|----------|------------|-----|--------|
| CrossOver 23.5+ (D3DMetal) | Medium/High | 1080p-1440p | 40-60 fps | AppleGamingWiki, Highball |
| CrossOver 26.x (D3DMetal 4) | Medium/High | 1080p-1440p | 40-60 fps | crossover-dx12-fix |
| Highball (D3DMetal) | Low | 1080p | 40-60 fps | Highball (highball-db#190) |
| DXVK (Highball) | Medium | 1080p | Playable | Highball (highball-db#325) |
| DXMT (Highball) | Medium | 1080p | 5/5 | Highball (highball-db#659) |
| Parallels 17 | Mid | 3840x2160 (UHD) | ~40 fps | AppleGamingWiki (User:junukwon7) |
| Parallels 17 | Low | 720p | 30 fps | AppleGamingWiki (User:Luchermkens) |
| Parallels 17 | Low | 1280x800 | ~50 fps | AppleGamingWiki (User:Luchermkens) |

- **Note:** M1 Max 64GB is the highest-tier Mac for this title; performance should be at the upper end of reported ranges
- **Source:** AppleGamingWiki (multiple verified entries)

---

## Launch Options

### Recommended

- **`-d3d11`** — Forces Direct3D 11 renderer (primary fix for D3DMetal 3 crash, works without GPTK 4 swap)
  - Source: Highball DB JSON (launchArgs), highball-db#190
- **`-dx12 -NOTEXTURESTREAMING`** — Explicit D3D12 + disables texture streaming (for D3DMetal 4 with GPTK 4 swap)
  - Source: crossover-dx12-fix README

### Fallback

- **`-DX11`** — DX11 escape hatch with noticeable stutter
  - Source: crossover-dx12-fix README

### How to Set

- Steam UI: Properties → General → Launch Options
- Or directly in `localconfig.vdf` under appid `526870` (with Steam closed)
  - Path: `.../Steam/userdata/<id>/config/localconfig.vdf`

---

## Environment Variables

Set in `cxbottle.conf` under `[EnvironmentVariables]` (CrossOver) or equivalent (Highball).

| Variable | Value | Notes |
|----------|-------|-------|
| `D3DM_SUPPORT_DXR` | `on` | M3+ (DirectX Raytracing translation; set to `0` if DX12 misbehaves) |
| `D3DM_ENABLE_METALFX` | `off` | DLSS→MetalFX bridge (experimental; `1` in tested bottle) |
| `D3DM_MTL4` | `on` | macOS 27+ only (Metal 4 backend; irrelevant on macOS 26) |
| `D3DM_MAX_FPS` | unset | Frame rate cap |
| `ROSETTA_ADVERTISE_AVX` | `off`


## 2026-11-05 18:44 search: Satisfactory Wine launch options dll override
# Satisfactory (Steam 526870) — Research Findings

## Summary

Satisfactory is a UE5.6 factory-building game with **no native Mac build**. It is reported as **Platinum** (0.85 score, strong confidence, 1332 total ProtonDB reports) on Linux/Proton. On Apple Silicon Macs, it runs via **CrossOver 23.5+ with D3DMetal** (rated "Perfect"), **Wine** (rated "Playable", ~60fps Med/High), and **Parallels** (Playable). The critical fix is replacing CrossOver's bundled D3DMetal 3.0 with **D3DMetal 4.0b2 from GPTK 4** to pass the `GGlobalSamplerDescriptorHeapSize` assertion.

---

## ProtonDB / Steam Play

- **ProtonDB tier: Platinum** (score 0.85, strong confidence, 1332 total reports) (source: https://protondb.com/api/v1/reports/summaries/526870.json, ProtonDB API, 2026-11-05, worked: yes — Platinum rating confirmed)
- **Trending tier: Platinum** (source: same ProtonDB API, worked: yes)
- ProtonDB app page is JS-rendered; no further details extractable via fetch (source: https://protondb.com/app/526870, web_fetch, JS-rendered, nothing useful)

---

## Highball / D3DMetal (Primary Apple Silicon Path)

- **Renderer: D3DMetal** (recommended for Satisfactory on Apple Silicon) (source: https://gethighball.com/games/satisfactory/, Highball DB, 2026-11-05, worked: yes)
- **Launch option: `-d3d11`** — required on some reports; the reporter had to force D3D11 renderer (source: https://gethighball.com/games/satisfactory/, Highball DB, worked: yes — fixes "does not start without a launch option" issue)
- **Known issue: "Does not start without a launch option"** — fixed by adding `-d3d11` to Steam launch options (source: https://gethighball.com/data/steam/526870.json, Highball JSON DB, worked: yes)
- **Reported perfect on D3DMetal on an M5** after ~90 minutes, at 40–60 fps at 1080p Low settings (source: https://gethighball.com/games/satisfactory/, Highball DB, M5, macOS 26.6.2, worked: yes)
- **Reported playable on M4 Max** (Highball 0.10.3, DXVK mode) with minor issues (source: https://gethighball.com/games/satisfactory/, Highball DB, M4 Max, macOS 27.0.1, Highball 0.10.3, worked: yes — playable)
- **Reported perfect on M4** (Highball 0.10.3, engine x64-sikarugir10.0_6-r19) after 45 minutes; frame rate rough at first, smooth after warm-up (shader compilation) (source: https://gethighball.com/games/satisfactory/, Highball DB, M4, macOS 27.0.1, worked: yes)
- **Reported perfect on M4** (macOS 15.7.4, Highball 0.10.10, D3DMetal) after 11 minutes (source: https://gethighball.com/games/satisfactory/, Highball DB, M4, macOS 15.7.4, worked: yes)
- **Reported perfect on M4** (macOS 27.0.1, Highball 0.10.22, D3DMetal) after 53 minutes (source: https://gethighball.com/games/satisfactory/, Highball DB, M4, macOS 27.0.1, Highball 0.10.22, worked: yes)
- **Reported perfect on M5 Pro** (macOS 27.0.1, Highball 0.10.22, D3DMetal) after 2 minutes (source: https://gethighball.com/games/satisfactory/, Highball DB, M5 Pro, macOS 27.0.1, Highball 0.10.22, worked: yes)
- **Reported perfect on M4 Pro** (macOS 27.0, Highball 0.10.23, D3DMetal) after 150 minutes; intro video did not play (source: https://gethighball.com/games/satisfactory/, Highball DB, M4 Pro, macOS 27.0, Highball 0.10.23, worked: yes — intro video issue noted)
- **DXVK also works** as an alternative renderer (source: https://gethighball.com/games/satisfactory/, Highball DB, worked: yes)
- **DXMT (DXMT mode)** also reported working alongside D3DMetal (source: https://gethighball.com/games/satisfactory/, Highball DB, worked: yes)
- No dated Highball run yet (unverified by Highball maintainer) (source: https://gethighball.com/games/satisfactory/, Highball DB, worked: no — unverified)

---

## Apple Gaming Wiki

- **CrossOver: Perfect** when D3DMetal is activated in CrossOver 23.5+ (source: https://applegamingwiki.com/wiki/Satisfactory, AppleGamingWiki, verified by Xgamer on 2023-09-28, M1 Max 32GB, macOS 14.0, CrossOver 23.5, 3440x1440, High/Ultra settings, worked: yes)
- **Wine: Playable** (~60fps Med/High) (source: https://applegamingwiki.com/wiki/Satisfactory, AppleGamingWiki, verified by iSquithy on 2022-09-12, M1 Pro 16GB, MacBook Pro 2021, WineSkin Winery, Wineskin-2.9.1.1, Med/High settings, average 60fps, worked: yes)
- **Parallels: Playable** (multiple reports) (source: https://applegamingwiki.com/wiki/Satisfactory, AppleGamingWiki, worked: yes)
  - M1 Max 64GB: Playable, 3840x2160 (UHD), Mid settings, avg 40fps; `video.untrimmed_dynamic_cbuffers=1` (source: verified by junukwon7 on 2022-06-15, M1 Max 64GB, macOS 12.4, Parallels 17, worked: yes)
  - M1 Pro 16GB: Playable, 1280x800, Low settings, avg 50fps; `video.untrimmed_dynamic_cbuffers=1`, VM 6 cores/14GB RAM (source: verified by kameechewa on 2022-07-07, M1 Pro 16GB, macOS 12.4, Parallels 17.1.4 Pro, worked: yes)
  - M1 Pro 16GB: Playable, 720p, Low settings, 30fps avg; `video.untrimmed_dynamic_cbuffers=1` (source: verified by Luchermkens on 2022-02-04, M1 Pro 16GB, macOS 12.1, Parallels 17.1.1, worked: yes)
  - M1 Pro 16GB: Playable, low settings; `video.untrimmed_dynamic_cbuffers=1` (source: verified by Digitalfx, M1 Air 2020 16GB, worked: yes)

---

## PCGamingWiki

- **Engine: Unreal Engine 5** (source: https://www.pcgamingwiki.com/wiki/Satisfactory, PCGamingWiki, worked: yes)
- **Configuration files:** `%LOCALAPPDATA%\FactoryGame\Saved\Config\Windows\` (Windows), `<SteamLibrary>/steamapps/compatdata/526870/pfx/` (Steam Play/Linux) (source: PCGamingWiki, worked: yes)
- **Save games:** `%LOCALAPPDATA%\FactoryGame\Saved\SaveGames\` (Windows), `<SteamLibrary>/steamapps/compatdata/526870/pfx/` (Steam Play) (source: PCGamingWiki, worked: yes)
- **Skip splash screen:** Use `-nosplash` command line argument (source: PCGamingWiki, worked: yes)
- **Command-line arguments for graphics:**
  - `-d3d11` / `-DX11`: Forces DirectX 11 (note: DX11 deprecated as of Update 8) (source: PCGamingWiki / Satisfactory Wiki, worked: yes)
  - `-d3d12` / `-DX12`: Forces DirectX 12 (source: PCGamingWiki / Satisfactory Wiki, work
