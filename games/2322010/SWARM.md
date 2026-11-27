# Free-model swarm for God of War Ragnarök (2026-11-13 09:24, 470 s, 0 Claude tokens)
Unverified except section 1 (quotes checked by code). Verify before acting; raw answers in swarm/.

## 1. Log findings (all free models, quotes verified)
<!-- grounding: kept 14 claims whose quotes and numbers were found verbatim in the source; dropped 9 (unquoted, misquoted or with numbers not in the source). Raw answers: ALL.md -->

## result-20261113-090638.part0.txt (ovh/gpt-oss-20b, 25.4s, 6 kept / 4 dropped)
**Lines that indicate the failure (waiting for EULA acceptance) and their meaning**

| `"no Accept button found"` | Same as above – repeated attempt to find the button. |
| `"no Accept button found"` | Same as above – repeated attempt to find the button. |
| `"GameAction [AppID 2322010, ActionID 1] : LaunchApp changed task to ShowEula with \"\""` | The launcher has switched to the EULA‑display task and is waiting for user input. |
| `"GameAction [AppID 2322010, ActionID 1] : LaunchApp waiting for user response to ShowEula \"\""` | The launcher is stuck, waiting for the user to accept the EULA. |
| `"GameAction [AppID 2322010, ActionID 1] : LaunchApp changed task to ShowEula with \"\""` | Re‑triggered EULA task after a timeout or retry. |
| `"GameAction [AppID 2322010, ActionID 1] : LaunchApp waiting for user response to ShowEula \"\""` | Still waiting for EULA acceptance. |

## launch-tail-20261113-090638.part0.txt (ovh/Meta-Llama-3_3-70B-Instruct, 32.1s, 4 kept / 2 dropped)
- "00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5 
- "0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359" 
The relevant lines showing the game's status are:
- "GameAction [AppID 2322010, ActionID 1] : LaunchApp changed task to ShowEula with "" 
- "GameAction [AppID 2322010, ActionID 1] : LaunchApp waiting for user response to ShowEula ""

## notproton-run-20261113-090638.part0.txt (ovh/gpt-oss-120b, 8.6s, 4 kept / 3 dropped)
**Lines that indicate a problem (with exact quotes) and what they mean**

| `ignored on arm64 Wine: D3DM_ENABLE_METALFX` | The Direct3D‑to‑Metal translation flag `D3DM_ENABLE_METALFX` is being ignored on Apple Silicon. This disables the Metal‑based DX‑to‑Metal shim that many modern games need for acceptable performance, so the game will fall back to a slower (or non‑functional) software renderer. |
| `00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5` | Wine tried to load the **winebth** (Bluetooth) kernel driver but failed with error `c00000e5` (invalid parameter). The missing driver can cause crashes or hangs when the game queries Bluetooth or other HID services. |
| `controllers: 3 kept off hidraw` | Wine detected three game‑controller devices but deliberately disabled them because the `hidraw` backend is not functional on this setup. If the game expects a controller (or falls back to one), it may stall waiting for input. |

**Summary** – The log shows that the essential `winebth` driver/service cannot be loaded and that the Metal‑DX translation flag is ignored, both of which are common reasons for a Windows‑only game to crash or run extremely slowly under Wine/CrossOver on an M1 Max. No other lines in the provided output indicate a successful launch or performance data.



## 2. Ranked next experiments (all free models, merged)
**Ranked list of concrete experiments for *God of War Ragnarök* (Steam 2322010) on an M1 Max (64 GB) Mac**  
*Only items that have not been tried yet (or only partially applied) are kept.  Duplicates and vague ideas are merged.  For each entry the number of independent model proposals that suggested the same change is shown in parentheses.*

| # | Change (what to do) | Why it should help | How to apply (quick steps) | How to measure success | # of models that proposed it |
|---|----------------------|--------------------|----------------------------|------------------------|------------------------------|
| 1 | **Switch to the DXMT backend (DX12 → Metal).**<br>Set `CX_DX12_BACKEND=dxmt` and `CX_DX12_USE_METAL=1`. Install the DXMT runtime (v2.2 or later) into the bottle. | DXMT is the only native DirectX 12‑to‑Metal translator that works without a Vulkan‑MoltenVK hop. It bypasses the “unsupported DX12 device” check that the game performs on unknown GPUs. | 1. Open the bottle’s terminal (`cxrun -b <bottle> bash`).<br>2. `export CX_DX12_BACKEND=dxmt && export CX_DX12_USE_METAL=1` (or add to `~/.cxprofile`).<br>3. `curl -L https://github.com/doitsujin/dxmt/releases/download/v2.2/dxmt-installer.sh | bash`.<br>4. Launch the game from the bottle. | **Pass** = game reaches the main‑menu or runs the built‑in benchmark without “DX12 device not found” errors. Log `CX_DEBUG=1` and check that `DX12` is reported in the DXMT log. | **3** (deep‑dive, Qwen3.5, Qwen2.5‑VL) |
| 2 | **Enable the D3DMetal backend (DX12 → Metal via DXVK).**<br>Set `DXVK_USE_METAL=1` and `D3DMETAL=1`. Ensure the latest DXVK (≥ 1.11) is installed. | D3DMetal is the most widely‑used Metal translation layer for DX12 on Apple Silicon. It often works where DXMT fails and gives a solid performance baseline. | 1. Install latest DXVK into the bottle (`dxvk-installer.sh`).<br>2. Add to the bottle’s env: `export DXVK_USE_METAL=1 && export D3DMETAL=1`.<br>3. Launch the game. | **Pass** = game starts, shows graphics (no black screen), and the DXVK HUD appears (if `DXVK_HUD=1` is also set). | **4** (Qwen2.5‑VL, Mistral‑Small, Meta‑Llama, Qwen3.5) |
| 3 | **Override `d3d12.dll` (and `dxgi.dll`) with the native DXVK versions.**<br>`WINEDLLOVERRIDES="d3d12=n,b;dxgi=n,b"` | The built‑in Wine stubs for DX12 are incomplete; forcing the native DXVK DLL forces the translation layer and avoids immediate crashes. | 1. Place the DXVK `d3d12.dll` and `dxgi.dll` in `<bottle>/drive_c/windows/system32`.<br>2. In the bottle’s Wine config (`winecfg

## 3. Web research (local agent)


Earlier research rounds: lab/2322010/RESEARCH.md (421 bytes)
