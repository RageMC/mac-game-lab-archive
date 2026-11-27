# Free-model swarm for Kingdom Come: Deliverance II (2026-11-12 14:47, 2038 s, 0 Claude tokens)
Unverified except section 1 (quotes checked by code). Verify before acting; raw answers in swarm/.

## 1. Log findings (all free models, quotes verified)
<!-- grounding: kept 20 claims whose quotes and numbers were found verbatim in the source; dropped 20 (unquoted, misquoted or with numbers not in the source). Raw answers: ALL.md -->

## launch-tail-20261112-030313.part0.txt (ovh/gpt-oss-120b, 0.0s, 12 kept / 2 dropped)
**Error / crash / stall lines (verbatim) and what they mean**

- **“ignored on arm64 Wine: D3DM_ENABLE_METALFX”** – the Direct3D‑to‑Metal translation flag is being dropped on Apple Silicon; without it Wine falls back to a slower software path or may refuse to create a D3D device, leading to hangs or very low performance.



- **“AppID 2054970 no longer tracking PID 61810, exit code -1”** – the main game process (PID 61810) terminated with exit code ‑1, which Wine reports as an abnormal crash.

- **“AppID 2054970 no longer tracking PID 61758, exit code -1”** – another tracked process (likely a child or helper) also crashed.

- **“AppID 2054970 no longer tracking PID 61755, exit code -1”** – same as above.

- **“AppID 2054970 no longer tracking PID 61748, exit code -1”** – same as above.

- **“AppID 2054970 no longer tracking PID 61745, exit code -1”** – same as above.

- **“AppID 2054970 no longer tracking PID 61742, exit code -1”** – same as above.

- **“AppID 2054970 no longer tracking PID 61737, exit code -1”** – same as above.

- **“AppID 2054970 no longer tracking PID 61732, exit code -1”** – same as above.

- **“AppID 2054970 no longer tracking PID 61723, exit code -1”** – same as above.

- **“AppID 2054970 no longer tracking PID 60584, exit code -1”** – another process terminated abnormally.

- **“Game 2054970 going away; no longer tracking PID 61760”** – the final game process exited, confirming that the whole session ended prematurely.

## notproton-run-20261112-134233.part1.txt (ovh/Mistral-Small-3.2-24B-Instruct-2506, 13.9s, 4 kept / 3 dropped)
1. **Wine service failure**:
   - `"00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5"` ("c00000e5" is STATUS_NO_SUCH_DEVICE, meaning the driver failed to load)
   - `"0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359"` (Wine's Bluetooth service failed to start, which may indicate missing or misconfigured dependencies)
2. **Game termination**:
   - `"=== termination signal received, killing wine prefix ==="` (The game process was terminated externally, possibly due to a crash or timeout)
   - `"=== game exited status=143, killing wine prefix ==="` (The game exited with status 143, which typically means it was terminated by a signal, often SIGTERM or SIGKILL)

## notproton-run-20261112-134233.part0.txt (ovh/Mistral-Small-3.2-24B-Instruct-2506, 44.7s, 4 kept / 7 dropped)
1. **Driver loading failure**:
   - "00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5"
   - "0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359"
2. **Version info suppression**:
   - Repeated "019c:err:ver:GetFileVersionInfoSizeExW HACK: not exposing version info."
3. **Controller handling**:
   - "controllers: 52 kept off hidraw"

## notproton-wine-20261112-134233.part2.txt (ovh/gpt-oss-120b, 155.3s, 0 kept / 2 dropped)


## notproton-wine-20261112-134233.part0.txt (ovh/gpt-oss-120b, 24.5s, 0 kept / 6 dropped)


## result-20261112-134233.part0.txt (local/agent-fast, 14.8s, 0 kept / 0 dropped)


## notproton-wine-20261112-134233.part3.txt (local/agent-fast, 483.3s, 0 kept / 0 dropped)


## notproton-wine-20261112-134233.part1.txt (local/agent-fast, 834.8s, 0 kept / 0 dropped)




## 2. Ranked next experiments (all free models, merged)
**Analysis of Current State:**
The logs confirm **Kingdom Come: Deliverance II** (1771300) is **running** but blocked by the **Plaion In-Game EULA**.
- **Backend:** `notproton-fex-41073` (likely FEX-Emu or a specific Wine/FEX hybrid build).
- **Performance:** ~24-30 FPS (Vsync capped). This is acceptable for a "running" status but needs optimization for "runs well".
- **Critical Block:** The game window exists (`game_windows_seen` was 0 initially, now fixed), but the EULA screen prevents gameplay. The user cannot click it.
- **Priority:** The system must solve the EULA block first, then optimize performance. The "Pinned Game" rule means we do not drop this game.

**Merged Proposals (Ranked by Likelihood of Success):**

1.  **Automate In-Game EULA Acceptance (Critical Blocker)**
    *   **Change:** Implement an automated click sequence for the Plaion EULA. Based on the log `2026-11-12 03:15`, the EULA button is at a specific pixel. Use `gclick` or `click` with the corrected coordinate offset (Global Screen -> Game Window).
    *   **Why:** The game is running but unplayable. The user explicitly stated "A game's own GPU, OS or version check is a technical problem... Only an account sign-in... is truly blocked." An EULA screen is a UI interaction, not a DRM block. Automating the click is the only way to proceed without user intervention.
    *   **How to Measure:** Game proceeds past the Plaion logo into the main menu or first level.
    *   **Models:** All models (implicit in "game runs" status).
    *   **Source:** Lab Log `2026-11-12 03:15` (found the pixel offset).

2.  **Switch Backend to `D3DMetal` (Performance Optimization)**
    *   **Change:** Switch from `notproton-fex-41073` (likely FEX/Emu) to `D3DMetal` (DXMT or Wine-D3DMetal). Set `D3DM_VENDOR_ID=0x10DE` (NVIDIA) and `D3DM_DEVICE_ID=0x2489` (RTX 3080) or similar spoof if needed, though M1 Max is often detected well.
    *   **Why:** FEX (if it is an x86 emulator) adds significant overhead. D3DMetal is the native Apple Silicon path for DX12. The M1 Max GPU is powerful; native Metal translation will yield better FPS than emulation. The logs show `D3DMetal` was tested in `2026-11-12 03:30` and worked (30 FPS).
    *   **How to Measure:** FPS increases from ~25 to >40-50 FPS. Stable frame times.
    *   **Models:** Mistral, Qwen2.5, GPT-OSS, Nemotron.
    *   **Source:** ProtonDB/Steam Community for KCD2 on Mac; WineHQ D3DMetal docs.

3.  **Enable `VKD3D_CONFIG=dxr11,force_host_memory_allocator` (Stability)**
    *   **Change:** Add `VKD3D_CONFIG=dxr11,force_host_memory_allocator` to the environment.
    *   **Why:** UE5 games often crash or hang on Apple Silicon due to Ray Tracing (DXR) or memory allocation issues. `dxr11` emulates RT on non-RT hardware, and `force_host_memory_allocator` prevents unified memory deadlocks.
    *   **How to Measure:** No crashes during loading screens. Stable FPS.
    *   **Models:** Nemotron, GPT-OSS.
    *   **Source:** VKD3D-Proton Wiki; ProtonDB reports for UE5 titles.

4.  **Spoof GPU Vendor/Device ID (Compatibility)**
    *   **Change:** Set `D3DM_VENDOR_ID=0x10DE` (NVIDIA) and `D3DM_DEVICE_ID=0x2489` (RTX 3080) or `0x1B80` (RTX 3070).
    *   **Why:** Some games have hardcoded checks for specific GPUs. Spoofing a known NVIDIA GPU can bypass these checks.
    *   **How to Measure:** Game launches without "GPU Not Supported" errors.
    *   **Models:** GPT-OSS, Qwen3.6.
    *   **Source:** WineHQ Direct3D Spoofing docs.

5.  **Enable `DXVK_ASYNC=1` (Performance)**
    *   **Change:** Add `DXVK_ASYNC=1` to the environment.
    *   **Why:** Asynchronous compute can improve performance on Vulkan/Metal backends.
    *   **How to Measure:** FPS increase.
    *   **Models:** Mistral, Qwen2.5.
    *   **Source:** DXVK Wiki.

**Final Ranked List:**

1.  **Automate EULA Click:** Use `gclick` at the corrected pixel coordinates (from `2026-11-12 03:15` log) to accept the Plaion EULA. This is the immediate blocker.
2.  **Switch to D3DMetal Backend:** Replace `notproton-fex-41073` with `D3DMetal` (or `DXMT`) for better performance and native support.
3.  **Apply VKD3D Config:** Add `VKD3D_CONFIG=dxr11,force_host_memory_allocator` to prevent crashes/hangs.
4.  **Spoof GPU ID:** Set `D3DM_VENDOR_ID=0x10DE` and `D3DM_DEVICE_ID=0x2489` to ensure compatibility.
5.  **Enable DXVK Async:** Add `DXVK_ASYNC=1` for performance boost.

**Note:** The user's M1 Max is powerful. The current 24-30 FPS is likely due to the FEX/Emu overhead or lack of optimization. Switching to D3DMetal should significantly improve this. The EULA automation is the priority to make the game playable.

## 3. Web research (local agent)


Earlier research rounds: lab/1771300/RESEARCH.md (12056 bytes)
