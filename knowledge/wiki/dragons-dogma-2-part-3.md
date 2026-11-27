---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (3)
aliases: ["dragons-dogma-2-part-3"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/SWARM.md", "https://www.protondb.com/api/v1/reports/summaries/2054970.json", "lab/2054970/RESEARCH.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (3)

## Current
- Upstream Valve Proton targets Linux. The ProtonDB summary for this app ID cannot establish a macOS D3DMetal result. Read the individual lab run for the tested runner, failure point and measurement scope. (src: https://github.com/ValveSoftware/Proton) (src: lab/2054970/RESEARCH.md)
- The D3D12‑to‑Metal translation layer refuses allocation of several 3‑D texture formats (98, 71, 72, 80, 99), causing missing textures or crashes. (src: lab/2054970/SWARM.md)
- Metal‑HUD logs show large frame‑time spikes (e.g., 278.38 ms) during menu, evidencing unstable frame times. (src: lab/2054970/SWARM.md)
- DD2 launcher/installer throws System.TypeLoadException for Windows.Foundation.UniversalApiContract version 14.0.0.0, indicating missing WinRT component. (src: lab/2054970/SWARM.md)
- Wine's Bluetooth driver (winebth) fails to load with STATUS_ACCESS_VIOLATION (c00000e5) and auto-start service fails with error 1359. \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/2054970/SWARM.md)
- Wine logs show fatal unhandled TypeLoadException for the same WinRT assembly during DD2 startup. (src: lab/2054970/SWARM.md)
- Wine Bluetooth service auto-start fails with error code 1359. winebth" failed to start: 1359" (src: lab/2054970/SWARM.md)
- D3D12 translation layer refuses to allocate 3D (volume) textures for DXGI formats 71, 72, 80, 98, 99, returning E_INVALIDARG. `` (src: lab/2054970/SWARM.md)
- .NET launcher crashes with System.TypeLoadException because the Windows.Foundation.UniversalApiContract assembly is missing. `` (src: lab/2054970/SWARM.md)
- - WINEMSYNC=1 moves the Wine event-loop into the kernel, reducing thread-switch overhead and often yielding a 20-40% FPS lift in CPU-bound sections. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- - Forcing DX12 feature level 12_2 via Wine registry (HKCU\Software\Wine\Direct3D" /v FeatureLevel /d 12_2 /f`) can satisfy CheckFeatureSupport calls if D3DMetal reports a lower level. (src: lab/2054970/SWARM.md) "Explicitly forcing the highest supported level can satisfy the `CheckFeatureSupport` call even if the underlying driver reports a lower level." (src: lab/2054970/SWARM.md)
- Repeated  when creating 3D textures for DXGI formats 71, 72, 80, 98, 99 in the D3D12 translation layer; each refusal logged twice from `GetResourceAllocationInfo` and `PopulateWMTTextureInfo`. "warn:  GetResourceAllocationInfo: texture of dimension 3, format 72, 1024x1024x1, 8 levels, 1 samples, layout 0, flags 0 is refused" "warn:  PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" (src: lab/2054970/SWARM.md)
- Fatal .NET  in the legacy compatibility installer blocks launch: missing `Windows.Foundation.UniversalApiContract` assembly. "System.TypeLoadException: Could not load type of field 'InstallerMessage.Form1+<CodecCheck>d__14:<codecQuary>5__2' (3) due to: Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null' or one of its dependencies." (src: lab/2054970/SWARM.md)
- Run 2026-11-09 exited early at 374 s, only menu reached, fps_min 0.2, frame_ms_p99 66.65. : 374 "fps_min": 0.2 "frame_ms_p99": 66.65 "stage": "menu" "stage_note": "last screenshot is a menu (OCR: START GAME); fps was measured on the menu, not gameplay" (src: lab/2054970/SWARM.md)
- Wine cannot load Bluetooth kernel driver  (error c00000e5) and service fails to auto-start (1359); non-fatal but indicates missing kernel components. "00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" "0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359" (src: lab/2054970/SWARM.md)
- D3DMetal build ≥ 4.0 b4 or commit f799fa19 includes the MVK_CONFIG_USE_RESIDENCY_SETS toggle main` branch) that contains the `MVK_CONFIG_USE_RESIDENCY_SETS` toggle (e.g. commit `f799fa19` or later).” (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Enabling MoltenVK residency‑set support via environment variable may work with existing builds  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Verify success with  to see the spoofed adapter and a successful `CheckFeatureSupport` “Verify with  that the reported adapter is the spoofed one and that `CheckFeatureSupport` returns success.” (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- After fixing the residency‑set issue the  dialog must disappear and the title/character‑creator screen should appear “must disappear; the title/character‑creator screen should appear.” (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Upgrading D3DMetal to a build that includes residency‑set support (≥ 4.0b4 or main‑branch) and replacing the three DLLs in ~/.local/share/fex/dxmt enables the needed feature. (src: lab/2054970/SWARM.md)
- Exporting MVK_CONFIG_USE_RESIDENCY_SETS=1 forces the residency‑set path in D3DMetal builds. (src: lab/2054970/SWARM.md)
- After upgrading, the game should log  in WINEDEBUG output. "" (src: lab/2054970/SWARM.md)
- Success criteria for the D3DMetal lane include reaching the title screen and achieving ≥ 30 fps in the first town area. (src: lab/2054970/SWARM.md)
- Verify the spoofed GPU adapter with ; you should see a line like `Adapter: NVIDIA … FeatureLevel=12_1`. "`Adapter: NVIDIA … FeatureLevel=12_1`" (src: lab/2054970/SWARM.md)
- Switching to VKD3D‑Proton requires setting  and overriding native D3D12 DLLs: `WINEDLLOVERRIDES="d3d12=n,b;d3d12core=n,b;dxgi=n,b"`. "`export WINEDLLOVERRIDES=\"d3d (src: lab/2054970/SWARM.md)
- On 2026‑11‑09 the game crashes with a System.TypeLoadException because it tries to load Windows.Foundation.UniversalApiContract version 14, which is unavailable in the Wine/CrossOver environment. (src: lab/2054970/SWARM.md)
- The current runner build is reported as . "runner: build 27.0.0.41073-mullion (Mullion v0.5a2 (CrossOver 41073, Rosetta))" (src: lab/2054970/SWARM.md)
- WINEDLLOVERRIDES are set to disable many VC++ runtime DLLs and steamclient, e.g., . "WINEDLLOVERRIDES=concrt140=n,b;msvcp140=n,b;msvcp140_1=n,b;msvcp140_2=n,b;msvcp140_atomic_wait=n,b;msvcp140_codecvt_ids=n,b;vcamp140=n,b;vccorlib140=n,b;vcomp140=n,b;vcruntime140=n,b;vcruntime140_1=n,b;steamclient=n;steamclient64=n;lsteamclient=b" (src: lab/2054970/SWARM.md)
- VKD3D-Proton switch:  "export CX_GRAPHICS_BACKEND=vkd3d   # use VKD3D‑Proton instead of D3DMetal" (src: lab/2054970/SWARM.md)

## Superseded
- D3DMetal reported as working for Dragon's Dogma 2 (Steam 2054970) on ProtonDB  (src: https://www.protondb.com/api/v1/reports/summaries/2054970.json) (src: lab/2054970/RESEARCH.md)
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]] [[mullion]] [[rosetta]]
