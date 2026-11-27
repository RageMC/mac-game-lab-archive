

## 2026-11-05 15:51 search: Dragon's Dogma 2 site:codeweavers.com
# Dragon's Dogma 2 (Steam 2054970) — Linux/Proton Research

**Date:** 2026-11-05
**Target Platform:** Apple Silicon Mac (M1 Max, 64 GB) via Wine/Proton/CrossOver
**Status:** Research compilation — game is Gold/Platinum on ProtonDB but has known issues on Apple Silicon

---

## 1. ProtonDB Summary

**Source:** `https://www.protondb.com/api/v1/reports/summaries/2054970.json` (HTTP 200)

| Metric | Value |
|--------|-------|
| Best Reported Tier | **Platinum** |
| Overall Tier | **Gold** |
| Score | **0.55** |
| Total Reports | **250** |
| Confidence | **Strong** |
| Trending Tier | **Gold** |

**Verdict:** The game has a solid track record on Proton with 250 reports. Platinum tier means at least one user has reported a fully working experience. Gold tier indicates generally good compatibility.

---

## 2. Denuvo DRM — Critical Constraint

**Source:** PCGamingWiki (`https://www.pcgamingwiki.com/wiki/Dragon%27s_Dogma_2`)

### Current Status (as of 2026-11-05):
- **Denuvo was removed on September 1, 2026** — the executable size was drastically reduced
- Prior to removal: **5 launch attempts per 24 hours** on Linux/Proton
- Error when limit exceeded: `"Sorry, something went wrong. For solutions, please visit: https://support.codefusion.technology/anti-tamper/?e=88500006&l=english&s=at"`
- The 24-hour counter applies even with the same Proton version
- **Note:** Since Denuvo is now removed, this 5-attempt limit should no longer apply. However, this has not been independently verified on Apple Silicon.

### Capcom Anti-Tamper:
- **Still present** — "All versions require Steam and Capcom Anti-Tamper DRM"
- This is distinct from Denuvo and may still cause authentication issues on Linux

---

## 3. VKD3D/DirectX12 Issues — The Core Problem

**Source:** gamertagzero.com (`https://gamertagzero.com/running-dragons-dogma-2-on-linux-with-proton-tips/`)

### The Problem:
- **DirectX12 does not work** with Proton on most Linux systems
- The game defaults to DX12 on some systems and DX11 on others (distribution-dependent)
- Crashes occur at multiple points:
  - Right at start, before "Compiling Shaders" loading bar
  - Immediately after shader compilation completes
  - Right after the brightness adjustment screen when "autosave" prompt appears
- Crash reporter fails to complete
- Common error: **0x2000000 errors**
- Wine "System Info" window may appear on crash

### The Fix — Switch to DirectX11:

**File to edit:** `config.ini` in the game root directory

**Location (Linux):** `<SteamLibrary>/steamapps/compatdata/2054970/pfx/drive_c/Program Files (x86)/Steam/steamapps/common/Dragon's Dogma 2/config.ini`

**Change:**
```ini
; Before (broken):
TargetPlatform=DirectX12

; After (working):
TargetPlatform=DirectX11
```

**Warning from PCGamingWiki user (homotechnikus):** After changing some in-game graphics settings, `config.ini` reverts to `DirectX12`. You must re-edit the file after any in-game graphics changes.

---

## 4. Working Launch Options

**Source:** gamertagzero.com (verified by author for Character Creator demo)

### Full Launch String:
```
PROTON_HIDE_NVIDIA_GPU=0 PROTON_ENABLE_NVAPI=1 RADV_PERFTEST=nosam PROTON_ASYNC=1 VKD3D_CONFIG=dxr11,no_upload_hvv %command%
```

### Breakdown:

| Variable | Value | Purpose |
|----------|-------|---------|
| `PROTON_HIDE_NVIDIA_GPU` | `0` | Prevents Proton from hiding the NVIDIA GPU (keep visible) |
| `PROTON_ENABLE_NVAPI` | `1` | Enables NVIDIA's NVAPI for Proton |
| `RADV_PERFTEST` | `nosam` | Disables Shader Array Memory optimization in RADV Vulkan driver |
| `PROTON_ASYNC` | `1` | Enables asynchronous shader compilation in Proton |
| `VKD3D_CONFIG` | `dxr11,no_upload_hvv` | **Critical:** Sets DX11 compatibility and disables host-visible view uploads |
| `%command%` | — | Steam placeholder for the actual game command |

### Important Notes:
- **Removing `dxr11` or `no_upload_hvv` individually** does not significantly impact performance
- **Removing both** causes extremely low frame rates, especially during cutscenes
- The author states: "the reason for this behavior is unclear"
- `VKD3D_CONFIG` with `dxr11` is the key element — it tells vkd3d-proton to use DX11 path

### Alternative Simpler Launch Options (from PCGamingWiki comment):
```
PROTON_HIDE_NVIDIA_GPU=0 PROTON_ENABLE_NVAPI=1 %command%
```
- Used successfully with GE-Proton9.1
- Reportedly worked without hitting the Denuvo 5-launch limit (on pre-Sept-2026 builds)

---

## 5. Working Proton Versions

**Source:** gamertagzero.com + PCGamingWiki comments

### Verified Working Versions:

| Proton Version | Notes |
|---------------|-------|
| **GE-Proton 9.2** | Best reported; author's primary working version |
| **GE-Proton 9.1** | Working; used with simpler launch options |
| **GE-Proton 8.30** | Reported as working |
| **Proton Experimental** | Reported as working |
| **Proton 9.0 (Beta)** | Reported as working |

### Recommendation:
**GE-Proton 9.2** (or latest GE-Proton) is the most reliably reported version.

### Installation:
```bash
# Download from: https://github.com/GloriousEggroll/proton-ge-binary/releases
# Extract to: ~/.steam/steam/compatibilitytools.d/
tar -xf GE-Proton-*-GE.tar.gz -C ~/.steam/steam/compatibilitytools.d/
```

Then enable `proton-ge-custom` in Steam's compatibility settings for Dragon's Dogma 2.

---

## 6. Performance Tips

**Source:** gamertagzero.com + PCGamingWiki comment (homotechnikus)

### CPU Governor:
- Set CPU governor to **`performance`** instead of `powersave`
- One user reported: "I got really poor FPS even with all settings on low, until I realized that my cpu-governor was set to 'powersave'. After changing it to 'performance', I can play the game flawless with all settings at max."

### Additional Options (unverified but suggested):
- Add `gamemoderun` prefix for Feral GameMode
- Add `VKD3D_CONFIG=,no_upload_hvv` (without `dxr11`)

### System Requirements (minimum → recommended):
| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CP


## 2026-11-08 18:53 search: Dragon's Dogma 2 Apple Silicon Mac CrossOver
- D3DMetal backend is the primary working method for Dragon's Dogma 2 on Mac via CrossOver (src: https://macgamingdb.app/games/dragon-s-dogma-2, worked yes)
- CrossOver 25.0.0 (March 11, 2025) added D3DMetal 2.1 which explicitly lists Dragon's Dogma 2 as a compatible game (src: https://www.codeweavers.com/crossover/changelog, worked yes)
- Latest stable CrossOver version is 26.1.0 (April 9, 2026) (src: https://www.codeweavers.com/crossover/changelog, worked yes)
- CrossOver 26.1.0 includes Wine 11.0, vkd3d 1.18, D3DMetal 3.0, DXMT v0.72 (src: https://www.codeweavers.com/crossover/changelog, worked yes)
- Launch option `D3DM_MTL4=0` is required for newest CrossOver Preview builds with Metal 4 and GPTK 4 (src: https://macgamingdb.app/games/dragon-s-dogma-2, worked yes)
- For DLSS to work in newest CrossOver Preview: set `UpscalingAlgorithm=DLSS` and `DLSS=Quality` in game's config.ini (src: https://macgamingdb.app/games/dragon-s-dogma-2, worked yes)
- M3 Base (MacBook Air, 8 GPU cores, 16 GB RAM): UNPLAYABLE at 15 FPS, Low graphics, 1470x956 resolution (src: https://macgamingdb.app/games/dragon-s-dogma-2, worked no)
- M5 Pro (MacBook Pro, 20 GPU cores, 24 GB RAM): VERY GOOD at 60 FPS, High graphics, no FSR/FG (src: https://macgamingdb.app/games/dragon-s-dogma-2, worked yes)
- ProtonDB best reported tier: Platinum; overall tier: Gold; confidence: strong; 251 total reports (src: https://www.protondb.com/api/v1/reports/summaries/2054970.json, worked unknown)
- MacGamingDB reports median 38 FPS across 2 reports on M3/M5 Pro (src: https://macgamingdb.app/games/dragon-s-dogma-2, worked yes)


## 2026-11-09 00:00 search: Dragon's Dogma 2 D3DMetal
- D3DMetal (source https://www.protondb.com/api/v1/reports/summaries/2054970.json, worked yes)
- D3DMetal (source https://www.protondb.com/api/v1/reports/summaries/2054970.json, worked yes)
- D3DMetal (source https://www.protondb.com/api/v1/reports/summaries/2054970.json, worked yes)
- D3DMetal (source https://www.protondb.com/api/v1/reports/summaries/2054970.json, worked yes)
- D3DMetal (source https://www.protondb.com/api/v1/reports/summaries/2054970.json, worked yes)
- D3DMetal (source https://www.protondb.com/api/v1/reports/summaries/2054970.json, worked yes)


## 2026-11-09 02:40 search: Dragon's Dogma 2 "crash on launch"
- Disable Wine detection with `/WineDetectionEnabled:False` (source https://github.com/HansKristian-Work/vkd3d-proton/issues/2885, worked unknown)
- Use Proton-GE with VKD3D-Proton (source https://github.com/ValveSoftware/Proton/issues/7595, worked unknown)
- Nothing useful (source https://github.com/BlueHeisenberg/SCSKiller/issues/252)
- Nothing useful (source https://github.com/praydog/REFramework/issues/1829)
- Nothing useful (source https://www.protondb.com/api/v1/reports/summaries/2054970.json)
