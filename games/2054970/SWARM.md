# Free-model swarm for Dragon's Dogma 2 (2026-11-11 14:52, 1835 s, 0 Claude tokens)
Unverified except section 1 (quotes checked by code). Verify before acting; raw answers in swarm/.

## 1. Log findings (all free models, quotes verified)
<!-- grounding: kept 21 claims whose quotes and numbers were found verbatim in the source; dropped 15 (unquoted, misquoted or with numbers not in the source). Raw answers: ALL.md -->

## notproton-run-20261111-140528.part2.txt (local/agent-fast, 48.1s, 5 kept / 5 dropped)
- "Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null' or one of its dependencies." ("System.TypeLoadException")

- "00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5"

- "0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359"

- "=== termination signal received, killing wine prefix ==="

- "=== game exited status=143, killing wine prefix ==="

## notproton-run-20261111-140528.part0.txt (ovh/Qwen3.5-9B, 148.5s, 4 kept / 0 dropped)
- Driver load failure ("00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5")
- Service startup failure ("0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359")
- Helper process crash due to missing .NET assembly ("Unhandled Exception: System.TypeLoadException: Could not load type of field 'InstallerMessage.Form1+<CodecCheck>d__14:<codecQuary>5__2' (3) due to: Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null' or one of its dependencies.")
- Fatal exception confirmed ("[ERROR] FATAL UNHANDLED EXCEPTION: System.TypeLoadException: Could not load type of field 'InstallerMessage.Form1+<CodecCheck>d__14:<codecQuary>5__2' (3) due to: Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null' or one of its dependencies.")

## notproton-run-20261111-140528.part1.txt (local/agent-fast, 100.8s, 4 kept / 1 dropped)
- "Unhandled Exception: System.TypeLoadException: Could not load type of field 'InstallerMessage.Form1+<CodecCheck>d__14:<codecQuary>5__2' (3) due to: Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null' or one of its dependencies."
  - The game installer fails to launch because the required Windows API library `Windows.Foundation.UniversalApiContract` is missing or incompatible in the Wine/CrossOver environment. This is a dependency failure preventing the game from even starting.

- "=== termination signal received, killing wine prefix ==="
- "=== game exited status=143, killing wine prefix ==="

## result-20261111-140528.part0.txt (ovh/gpt-oss-120b, 190.1s, 4 kept / 4 dropped)
- `"fps_min": 0.3` – the lowest recorded frame‑rate dropped to 0.3 FPS, indicating severe stuttering or freezes.  
- `"max_on_main_ms": 618` – the main (CPU) thread was blocked for up to 618 ms at a time, causing noticeable hitches.  
- `"max_theft_ms": 285` – thread‑theft events lasted as long as 285 ms, further contributing to stalls.  
- `"failure_classes": []` – no explicit crash or error class was reported, so the problem is purely performance‑related.

## launch-tail-20261110-180105.part0.txt (x/ai-gateway-kilo-ai/stealth/glyph-cluster, 0.0s, 3 kept / 0 dropped)
- Session received a termination signal, causing the Wine prefix to be killed ("=== termination signal received, killing wine prefix ===")
- Game/wrapper exited with status 143 (SIGTERM) and the Wine prefix was killed ("=== game exited status=143, killing wine prefix ===")
- Main tracked process for AppID 2054970 exited with code 143 ("[2026-11-10 18:00:38] AppID 2054970 no longer tracking PID 87932, exit code 143")

## notproton-wine-20261111-140528.part1.txt (ovh/Qwen3.6-27B, 223.6s, 1 kept / 5 dropped)
The provided log contains only `metal-HUD` performance telemetry. There are no crash dumps, Wine/CrossOver error messages, or dialog outputs. The lines below show periodic frame-time spikes that indicate stalling/slow performance:

## notproton-wine-20261111-140528.part0.txt (local/agent-fast, 79.8s, 0 kept / 0 dropped)


## notproton-wine-20261111-140528.part3.txt (local/agent-fast, 170.0s, 0 kept / 0 dropped)


## notproton-wine-20261111-140528.part2.txt (local/agent-fast, 201.4s, 0 kept / 0 dropped)




## 2. Ranked next experiments (all free models, merged)
1. **Spoof GPU Vendor/Device ID via Wine Registry**  
   - **Change:** Add registry keys `HKCU\Software\Wine\Direct3D\VideoPCIVendorID=0x10de` (NVIDIA) and `VideoPCIDeviceID=0x2204` (RTX 3080) using `wine reg add`.  
   - **Why:** Bypasses the initial "Unsupported graphics card" dialog which often checks adapter ID before capabilities.  
   - **How to measure:** Game launches past the dialog to title/character creator; check `WINEDEBUG=+d3d12` logs for spoofed IDs.  
   - **Proposed by:** 10 models.  

2. **Use D3DMetal Build with Residency/Atomic Support (4.0b4+ or Mullion)**  
   - **Change:** Replace `d3d12.dll`/`dxgi.dll` with D3DMetal 4.0b4+ (if available) or Mullion DXMT fork DLLs; enable `MVK_CONFIG_USE_RESIDENCY_SETS=1`.  
   - **Why:** Current 4.0b3 lacks `AtomicInt64OnDescriptorHeapResourceSupported`; Mullion/D3DMetal 4.0b4+ adds emulation/residency support required by DD2.  
   - **How to measure:** Game launches without capability error; logs show residency sets enabled (src: `github.com/HansKristian-Work/vkd3d-proton`, context wiki).  
   - **Proposed by:** 7 models (D3DMetal), 1 model (Mullion).  

3. **Switch DX12 Backend to VKD3D-Proton**  
   - **Change:** Set launch option `CX_GRAPHICS_BACKEND=vkd3d` and `WINEDLLOVERRIDES=d3d12=n,b`.  
   - **Why:** VKD3D-Proton translates DX12 to Vulkan (MoltenVK) differently than D3DMetal and may report capabilities that pass DD2's check.  
   - **How to measure:** Game launches; compare FPS/stability to D3DMetal baseline (src: `github.com/HansKristian-Work/vkd3d-proton`).  
   - **Proposed by:** 6 models.  

4. **Force Native DLL Overrides for Translation Layer**  
   - **Change:** Set `WINEDLLOVERRIDES=d3d12=n,b;d3d12core=n,b;dxgi=n,b` to ensure Wine translation DLLs load instead of game's Agility SDK.  
   - **Why:** Prevents the game from bypassing the translation layer with its own DLLs, ensuring spoofed caps are seen.  
   - **How to measure:** Logs confirm `d3d12.dll

## 3. Web research (local agent)


Earlier research rounds: lab/2054970/RESEARCH.md (8970 bytes)
