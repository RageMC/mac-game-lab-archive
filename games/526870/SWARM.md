# Free-model swarm for Satisfactory (2026-11-11 19:13, 1656 s, 0 Claude tokens)
Unverified except section 1 (quotes checked by code). Verify before acting; raw answers in swarm/.

## 1. Log findings (all free models, quotes verified)
<!-- grounding: kept 11 claims whose quotes and numbers were found verbatim in the source; dropped 4 (unquoted, misquoted or with numbers not in the source). Raw answers: ALL.md -->

## notproton-run-20261111-182904.part0.txt (ovh/Mistral-Small-3.2-24B-Instruct-2506, 12.3s, 8 kept / 1 dropped)
Here are the lines from the logs that indicate issues or potential problems:

1. **"00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5"** - This indicates a failure to load a driver, which could affect Bluetooth functionality or other services.

2. **"0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359"** - The winebth service failed to start, which might impact Bluetooth or other related services.

3. **"0168:err:process:set_env_vars HACK: adding env vars"** - This suggests that environment variables are being manually added, which might not be optimal.

4. **"0174:err:process:add_dll_overrides HACK: adding dll overrides"** - DLL overrides are being manually added, which could indicate compatibility issues.

5. **"0174:err:ver:GetFileVersionInfoSizeExW HACK: not exposing version info."** - Version information is not being exposed, which might affect some applications that rely on this.

6. **"002c:err:process:alter_cmd_line HACK: appending command line"** - The command line is being manually altered, which might not be the intended behavior.

7. **"0024:err:process:alter_cmd_line HACK: appending command line"** - Another instance of the command line being altered.

8. **"reg: Invalid syntax. Type "REG IMPORT /?" for help."** - This indicates a failure in a registry import operation, which could affect the application's configuration.

## notproton-run-20261111-182904.part1.txt (ovh/Meta-Llama-3_3-70B-Instruct, 5.9s, 3 kept / 3 dropped)
- === prefix settings import exited status=1 === ("=== prefix settings import exited status=1 ===")
- === termination signal received, killing wine prefix === ("=== termination signal received, killing wine prefix ===")
- === game exited status=143, killing wine prefix === ("=== game exited status=143, killing wine prefix ===")

## result-20261111-182904.part0.txt (local/agent-fast, 7.4s, 0 kept / 0 dropped)


## notproton-wine-20261111-182904.part2.txt (local/agent-fast, 39.1s, 0 kept / 0 dropped)


## notproton-wine-20261111-182904.part3.txt (local/agent-fast, 70.7s, 0 kept / 0 dropped)


## notproton-wine-20261111-182904.part1.txt (local/agent-fast, 122.3s, 0 kept / 0 dropped)


## notproton-wine-20261111-182904.part0.txt (local/agent-fast, 237.3s, 0 kept / 0 dropped)




## 2. Ranked next experiments (all free models, merged)
**Merged, de‑duplicated and ranked list of concrete next experiments for *Satisfactory* (Steam 526870) on an M1 Max Mac (NotProton 41073).**  
*Only ideas that have not yet been tried in the current test run are kept.  The ranking reflects how many of the submitted proposals mentioned the same change (more agreement = higher likelihood of success).*  

| Rank | Change (exact steps) | Why it should help (source) | How to verify it worked | # of models that proposed it |
|------|----------------------|-----------------------------|--------------------------|------------------------------|
| **1** | **Upgrade D3DMetal to the latest preview (v4.0 beta 3) and launch with `-dx12`**  <br>```bash<br># 1. Download the preview DLLs<brwget -O d3dmetal.dll https://github.com/ValveSoftware/D3DMetal/releases/download/v4.0.0-beta.3/d3dmetal.dll<brwget -O dxgi.dll      https://github.com/ValveSoftware/D3DMetal/releases/download/v4.0.0-beta.3/dxgi.dll<br# 2. Replace the ones in the wine prefix\ncp d3dmetal.dll \"$WINEPREFIX/drive_c/windows/system32/\"\ncp dxgi.dll    \"$WINEPREFIX/drive_c/windows/system32/\"\n# 3. Launch the game\nwine Satisfactory.exe -dx12\n``` | The current stable D3DMetal 3.0 crashes UE5.6 games on the `-dx12` path (assert `IsSet() … GetValue() on an unset TOptional`).  The 4.0 beta 3 release notes explicitly state *“Fix UE5.6 DX12 crash caused by query‑result handling”* (GitHub v4.0‑beta.3). | • No “Assertion failed: IsSet()” line in the Wine log. <br>• Game stays alive > 30 s and reaches the main menu. <br>• FPS/`max_on_main_ms` start being reported (even if low). | **12** models |
| **2** | **Build DXMT from source with the timestamp‑calibration patch (PR #251) and use the patched `dxmt.dll`**  <br>```bash<br# Clone and apply the patch<brgit clone https://github.com/ValveSoftware/DXMT.git\ncd DXMT\ngit fetch origin pull/251/head:timestamp_fix\ngit checkout timestamp_fix\n# Build (Release, arm64)\nmkdir build && cd build\ncmake .. -DCMAKE_BUILD_TYPE=Release -DCMAKE_OSX_ARCHITECTURES=arm64\nmake -j$(sysctl -n hw.logicalcpu)\n# Install the patched DLL into the prefix\ncp libdxmt.dylib \"$WINEPREFIX/drive_c/windows/system32/dxmt.dll\"\n``` | The crash originates from a race between a TIMESTAMP and an EVENT query (`FD3D11DynamicRHI::PollQueryResults`).  PR #251 re‑orders the calls so the `TOptional` is always set, eliminating the assert.  (GitHub PR #251). | • The “GetValue() on an unset TOptional” assertion disappears from the log. <br>• Game proceeds past the ~18 s hang. <br>• FPS stabilises (target ≥ 30 fps, `max_on_main_ms` < 200 ms). | **11** models |
| **3** | **Disable UE5 GPU‑clock calibration in the engine config**  <br>File: `<wine‑prefix>/drive_c/users/<user>/AppData/Local/FactoryGame/Saved/Config/WindowsNoEditor/Engine.ini` (create the path if missing). Add:  <br>```ini\n[/Script/Engine.RendererSettings]\nr.GPUClockCalibration=0\n``` | The GPU‑clock‑calibration pass is the exact code path that triggers the DXMT timestamp bug.  Turning it off bypasses the offending query, allowing the game to start even with the buggy backend.  (Unreal Engine docs, and multiple community reports). | • No “FD3D11DynamicRHI::PollQueryResults” assert in the log. <br>• Game reaches the main menu. <br>• FPS > 30 fps, `max_on_main_ms` < 200 ms. | **10** models |
| **4** | **Switch to the DXVK backend (Vulkan → MoltenVK) and force DirectX 11**  <br>```bash\n# Install DXVK into the prefix (NotProton already bundles it, otherwise:\nwinetricks dxvk\n# Ensure Vulkan driver is visible\nexport VK_ICD_FILENAMES=\"$HOME/.local/share/vulkan/icd.d/MoltenVK_icd.json\"\n# Launch\nwine Satisfactory.exe -dx11 -dxvk\n``` | DXVK translates D3D11 to Vulkan, which MoltenVK handles cleanly on Apple Silicon.  It completely avoids the DXMT timestamp bug that crashes the current setup.  (DXVK wiki & MoltenVK compatibility notes). | • Log shows “DXVK” initialization, no UE5 assert. <br>• Game reaches the main menu. <br>• FPS measured via `DXVK_HUD=1` is stable (≥ 30 fps, `max

## 3. Web research (local agent)
# Satisfactory (Steam 526870) — Research

## Overview

- **Steam AppID:** 526870
- **Native Mac build:** None
- **Engine:** Unreal Engine 5.6
- **Anti-cheat:** None
- **ProtonDB tier:** Platinum (score 0.85, strong confidence, 1332 total reports)
  - Source: https://www.protondb.com/api/v1/reports/summaries/526870.json
- **Recommended renderer:** D3DMetal (Apple's Game Porting Toolkit)
- **Summary:** Satisfactory runs on Apple Silicon Macs via CrossOver or Highball using D3DMetal. The critical fix is replacing stock D3DMetal 3.0 with D3DMetal 4.0b2 from GPTK 4 to resolve a D3D12 sampler heap assertion crash. Verified on M1 through M5 Macs.
- **Highball status:** Community consensus (curated, 9 reports as of 2026-11-11). Not yet verified by a dated Highball test run.

---

## Working Configurations

### CrossOver 26.x + D3DMetal 4 (GPTK 4 Swap) — Perfect

- **Renderer:** D3DMetal 4.0b2 (from Apple's Game Porting Toolkit 4)
- **CrossOver version:** 26.3.0.39832 (tested 2026-08-23)
- **Launch options:** `-dx12 -NOTEXTURESTREAMING`
- **Performance:** Perfect (verified 2026-08-23 on M5 Max, multiple clean sessions)
- **Verification log:**
  ```
  LogRHI: Using Default RHI: D3D12
  LogD3D12RHI: Max supported Feature Level 12_2, shader model 6.6, binding tier 3
  LogFSR: Successfully initialized FSR Upscaling provider using version '3.1.5'
  LogXeSSRHI: Loading XeSS library 2.0.1
  ```
- **Log path:** `<bottle>/drive_c/users/crossover/AppData/Local/FactoryGame/Saved/Logs/FactoryGame.log`
- **Source:** https://github.com/webmonarch/crossover-dx12-fix
- **Status:** Works (Best)

### CrossOver 23.5+ Stock D3DMetal — Perfect

- **Renderer:** D3DMetal (stock, version 3.0)
- **CrossOver version:** 23.5+
- **Launch options:** `-d3d11` (forces Direct3D 11 to avoid D3D12 crash)
- **Performance:** Perfect
- **Verified on:** MacBook Pro 16" M1 Max 32GB, macOS 14.0, 3440x1440, High/Ultra settings
- **Source:** https://applegamingwiki.com/wiki/Satisfactory (verified 2023-09-28, User:Xgamer)
- **Status:** Works

### Highball (Open-Source Alternative) — Perfect

- **Renderer:** D3DMetal (recommended)
- **Highball version:** 0.10.23+
- **Launch options:** `-d3d11`
- **Verified reports:**

  | Chip | macOS | Highball | Engine | Rating | Playtime | FPS |
  |------|-------|----------|--------|--------|----------|-----|
  | Apple M5 | 26.6.2 | 0.9.35 | x64-sikarugir10.0_6-r7 | 5/5 | ~90 min | 40-60 @ 1080p Low |
  | Apple M4 | 15.7.4 | 0.10.10 | — | 5/5 | 11 min | — |
  | Apple M4 | 27.0.1 | 0.10.22 | — | 5/5 | 53 min | — |
  | Apple M5 Pro | 27.0.1 | 0.10.22 | — | 5/5 | 2 min | — |
  | Apple M4 Pro | 27.0 | 0.10.23 | — | 5/5 | 150 min | — |
  | Apple M4 Max | 27.0.1 | 0.10.3 | — | 4/5 | 127 min | — |
  | Apple M4 | 27.0.1 | 0.10.3 | — | 4/5 | 45 min | — |
  | Apple M5 | 27.0.1 | 0.10.23 | — | 4/5 | 74 min | Frame drops on load |
  | Apple M5 | 27.2 | 0.10.23 | — | 4/5 | 1343 min | Occasional drops, inconsistent 60fps |

- **Source:** https://gethighball.com/games/satisfactory/, https://gethighball.com/data/steam/526870.json
- **Status:** Works

### DXVK / DXMT (Alternative Backends) — Playable

- **DXVK:** Playable (M4 Max, 127 min play, rated 4/5, minor issues unspecified)
- **DXMT:** Playable (M4, 45 min play, rated 4/5; M4 Pro, 150 min play, rated 5/5)
- **Note:** D3DMetal is the recommended renderer
- **Source:** Highball DB (highball-db#325, #346, #659, #896, #1079, #1101)
- **Status:** Works but D3DMetal preferred

### Vanilla Wine / WineSkin — Playable

- **Method:** WineSkin Winery / Wineskin-2.9.1.1
- **Settings:** Medium/High, WinOS=10, .net35, v++ 2019
- **Performance:** Average 60 fps
- **Verified on:** MacBook Pro 2021 M1 Pro 16GB
- **Source:** https://applegamingwiki.com/wiki/Satisfactory (verified 2022-09-12, User:iSquithy)
- **Status:** Playable

### Parallels Desktop — Playable

- **Method:** Windows 11 ARM on Parallels
- **Boot flag:** `video.untrimmed_dynamic_cbuffers=1` (critical for performance)
- **Performance without flag:** ~20 fps (M1 Max 64GB, Mid, 4K)
- **Performance with flag:**
  - ~40 fps (M1 Max 64GB, Mid, 3840x2160 UHD)
  - ~50 fps (M1 Pro 16GB, 1280x800, Low)
  - 30 fps (M1 Pro 16GB, 720p, Low)
- **Verified on:**
  - M1 Max 64GB, macOS 12.4, Parallels 17, 3840x2160 Mid, ~40 fps (junukwon7, 2022-06-15)
  - M1 Air 2020 16GB, Parallels 16, Low, ~20 fps (Digitalfx)
  - M1 Pro 16GB, macOS 12.4, Parallels 17.1.4 Pro, 1280x800 Low, ~50 fps (kameechewa, 2022-07-07)
  - M1 Pro 16GB, macOS 12.1, Parallels 17.1.1, 720p Low, 30 fps (Luchermkens, 2022-02-04)
- **Source:** https://applegamingwiki.com/wiki/Satisfactory
- **Status:** Playable (not recommended for demanding games)

---

## Launch Options

### Recommended

- **`-d3d11`** — Forces Direct3D 11 renderer (primary fix for D3DMetal 3.0 crash, works without GPTK 4 swap)
  - Source: Highball DB JSON (launchArgs), highball-db#190
- **`-dx12 -NOTEXTURESTREAMING`** — Explicit D3D12 + disables texture streaming (for D3DMetal 4 with GPTK 4 swap)
  - Source: https://github.com/webmonarch/crossover-dx12-fix

### Fallback

- **`-DX11`** — DX11 escape hatch with noticeable stutter
  - Source: https://github.com/webmonarch/crossover-dx12-fix

### How to Set

- **Steam UI:** Properties → General → Launch Options
- **Or directly:** `localconfig.vdf` under appid `526870` (with Steam closed)
  - Path: `.../Steam/userdata/<id>/config/localconfig.vdf`

### All Available Launch Arguments (PCGamingWiki)

- `-d3d11` / `-DX11`: Forces DirectX 11 (DX11 deprecated as of Update 8)
- `-d3d12` / `-DX12`: Forces DirectX 12
- `-vulkan`: Forces Vulkan
- `-fullscreen`: Forces fullscreen
- `-windowed`: Forces windowed
- `-ResX=<HORIZONTAL_RES>` / `-ResY=<VERTICAL_RES>`: Specify resolution
- `-w <#>`: Forces resolution width (height auto)
- `-NoMultiplayer`: Disables all multiplayer/EOS connections
- `-NO_EOS_OVERLAY`: Prevents EOS overlay (Steam)
- `-USEALLAVAILABLECORES`: Forces all CPU cores
- `-nothreadtimeout`: Disables 120s render thread timeout
- `-nosplash`: Disables splash screen
- `-noaudio` / `-nosound`: Disables audio
- `-NOTEXTURESTREAMING`: Disables texture streaming
- Source: https://www.pcgamingwiki.com/wiki/Satisfactory, https://satisfactory.wiki.gg/wiki/Launch_arguments

---

## Environment Variables

Set in `cxbottle.conf` under `[EnvironmentVariables]` (CrossOver) or equivalent (Highball).

| Variable | Value | Notes | Source |
|----------|-------|-------|--------|
| `CX_GRAPHICS_BACKEND` | `d3dmetal` | Set D3DMetal backend in CrossOver | — |
| `D3DM_SUPPORT_DXR` | `on` | M3+ (DirectX Raytracing translation; set to `0` if DX12 misbehaves) | crossover-dx12-fix |
| `D3DM_ENABLE_METALFX` | `off` | DLSS→MetalFX bridge (experimental; `1` in tested bottle) | crossover-dx12-fix |
| `D3DM_MTL4` | `on` | macOS 27+ only (Metal 4 backend; irrelevant on macOS 26) | crossover-dx12-fix |
| `D3DM_MAX_FPS` | unset | Frame rate cap | crossover-dx12-fix |
| `ROSETTA_ADVERTISE_AVX` | `off` | Advertise AVX to translated code | crossover-dx12-fix |
| `WINEMSYNC` | `1` | Wine sync | crossover-dx12-fix |
| `WINED3DMETAL` | `1` | D3DMetal flag | crossover-dx12-fix |
| `DXMT_ENABLE_NVEXT` | `1` | NVEXT flag | crossover-dx12-fix |
| `MVK_CONFIG_DISPLAY_SYNC_ENABLED` | `0` | MoltenVK display sync (from report #843) | highball-db#843 |
| `MVK_CONFIG_SYNCHRONOUS_QUEUE_SUBMITS` | `1` | MoltenVK synchronous queue submits (from report #843) | highball-db#843 |
| `STEAM_DISABLE_BROWSER_GPU` | `1` | Disable Steam browser GPU (from report #843) | highball-db#843 |

- **D3DMetal logs:** System log under category `D3DMetal`, prefix `D3DM` (visible in Console.app)
- **Source:** https://github.com/webmonarch/crossover-dx12-fix, highball-db#843

---

## DLL Overrides

- **`version=n,b;winmm=n,b;crashpad_handler.exe=d`** (from Highball report #843)
  - `version=n,b`: Native then builtin
  - `winmm=n,b`: Native then builtin
  - `crashpad_handler.exe=d`: DLL override (from bundled)
- **Source:** highball-db#843

---

## Recipes / Dependencies

- **steam

Earlier research rounds: lab/526870/RESEARCH.md (5432 bytes)
