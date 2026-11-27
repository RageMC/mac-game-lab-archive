---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (4)
aliases: ["dragons-dogma-2-part-4"]
tools: ["crossover", "metalsharp", "moltenvk", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/SWARM.md", "lab/2054970/APPROACHES.md", "dd2-mullion-env-knobs-nov09.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (4)

## Current
- VKD3D-Proton DLL overrides: d3d12=n,b;d3d12core=n,b;dxgi=n,b\"" "WINEDLLOVERRIDES=\"d3d12=n,b;d3d12core=n,b;dxgi=n,b\"" (src: lab/2054970/SWARM.md)
- WINEMSYNC benchmark: WINEMSYNC`. Measure `fps_avg`, `p99`, and frame‑time spikes with `game‑lab.py`." WINEMSYNC`." (src: lab/2054970/SWARM.md)
- WINEMSYNC success criteria: (src: lab/2054970/SWARM.md)
- Texture allocation fails for 3D textures (dimension 3) across multiple DXGI formats (72, 98, 99, 71, 80) —  and "PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" repeat for each format. "warn:  GetResourceAllocationInfo: texture of dimension 3, format 72, 512x512x1, 7 levels, 1 samples, layout 0, flags 0 is refused" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Game installer/launcher crashes with System.TypeLoadException for missing UWP contract —  — hard crash before game code runs. "System.TypeLoadException: Could not load type of field 'InstallerMessage.Form1+<CodecCheck>d__14:<codecQuary>5__2' (3) due to: Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null'" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Mullion version used was v0.5a2 (CrossOver 41073, Rosetta).  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- WINEDLLOVERRIDES used: concrt140=n,b;msvcp140=n,b;msvcp140_1=n,b;msvcp140_2=n,b;msvcp140_atomic_wait=n,b;msvcp140_codecvt_ids=n,b;vcamp140=n,b;vccorlib140=n,b;vcomp140=n,b;vcruntime140=n,b;vcruntime140_1=n,b;steamclient=n;steamclient64=n;lsteamclient=b.  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Use  to select VKD3D‑Proton as the DX12 translation layer "" (src: lab/2054970/SWARM.md)
- Set  to disable native d3d12 and force VKD3D‑Proton "" (src: lab/2054970/SWARM.md)
- Enable  to confirm capability acceptance "" (src: lab/2054970/SWARM.md)
- Run used notproton-mullion-rosetta-41073 (pinned in TOOL); compat_source  is the plan, not the applied tool; 04:57 run also Mullion. "Lane check: run used notproton-mullion-rosetta-41073 (pinned in TOOL; mullion-diag file written to /tmp/dd2diag). The compat_source  text is the plan, not the applied tool. The 04:57 run is therefore also a Mullion run." (src: lab/2054970/APPROACHES.md)
- GPU vendor/device spoof (VideoPCIVendorID=0x10de, VideoPCIDeviceID=0x2204, 8192 MB) from SWARM.md top rank not yet tried; needs check if Mullion/DXGI reads prefix registry for adapter; grep found only MULLION_GPU_FAMILY (already swept). (src: lab/2054970/APPROACHES.md)
- sweeps/cpu-20261109.json (WINEMSYNC=1 A/B, E2) queued but no SWEEP-*.md yet; second game run would collide. (src: lab/2054970/APPROACHES.md)
- MULLION_ATOMIC64_UMAX knob controls how 64‑bit atomic max operations are handled; options are lock, check (default), or hibit, where hibit disables the lock table and uses exact only without bit 31 in the high half. (src: dd2-mullion-env-knobs-nov09.md)
- MULLION_ATOMIC64_LOCKS knob sets the size of the lock‑table used for emulating 64‑bit atomics. (src: dd2-mullion-env-knobs-nov09.md)
- The environment variable MULLION_D3D12_METAL4 is read at src/d3d12/d3d12_device.hpp:811; setting it to 1 (METAL4=1) gave no performance gain on DD2. (src: dd2-mullion-env-knobs-nov09.md)
- Set CX_GRAPHICS_BACKEND=vkd3d to tell the FEX runner to use the VKD3D path. (src: lab/2054970/SWARM.md)
- Override Wine DLLs for VKD3D‑Proton with WINEDLLOVERRIDES=. "export WINEDLLOVERRIDES=\"d3d12=n,b;d3d12core=n,b;dxgi=n,b\"" (src: lab/2054970/SWARM.md)
- After recent Mullion tweaks the frame time is ~40 ms with only ~21 ms GPU work, indicating a CPU/submission‑bound situation. (src: lab/2054970/SWARM.md)
- Capture FPS metrics; the game should reach at least the baseline 30 fps in the town area. (src: lab/2054970/SWARM.md)
- - Real knobs in ~/src/mullion-main (verified by grep, not from the digest):  = lock | check (default) | hibit (src/airconv/dxil_converter.cpp:2394). `hibit` skips the lock table but is exact only if no stored value has bit 31 of the high half set: a correctness risk, so it is measurement only, not a keep candidate without a bug check. `MULLION_ATOMIC64_LOCKS` sets the lock-table size (src/d3d12/d3d12_device.cpp:396). `MULLION_D3D12_METAL4=0` is read at src/d3d12/d3d12_device.hpp:811. "Real knobs in ~/src/mullion-main (verified by grep, not from the digest):  = lock | check (default) | hibit (src/airconv/dxil_converter.cpp:2394). `hibit` skips the lock table but is exact only if no stored value has bit 31 of the high half set: a correctness risk, so it is measurement only, not a keep candidate without a bug check. `MULLION_ATOMIC64_LOCKS` sets the lock-table size (src/d3d12/d3d12_device.cpp:396). `MULLION_D3D12_METAL4=0` is read at src/d3d12/d3d12_device.hpp:811." (src: lab/2054970/APPROACHES.md)
- -  already tested (SWEEP-20261109-0251): 23.9 vs base 24.0 fps. No gain. " already tested (SWEEP-20261109-0251): 23.9 vs base 24.0 fps. No gain." (src: lab/2054970/APPROACHES.md)
- - Queued: sweeps/umax-20261109.json (default vs hibit, 1200 s each, same flow). Runs when the user is away via the local worker. Compare matching scene stages only. (src: lab/2054970/APPROACHES.md)
- - Untested and still open: MULLION_ATOMIC64_LOCKS size sweep; in-game Fullscreen vs Windowed ( presentation); WINEMSYNC=1. "Untested and still open: MULLION_ATOMIC64_LOCKS size sweep; in-game Fullscreen vs Windowed ( presentation); WINEMSYNC=1." (src: lab/2054970/APPROACHES.md)
- DD2 repeatedly fails to allocate textures for several DXGI formats, logging messages such as  and "GetResourceAllocationInfo: texture of dimension 3, format 98, 512x512x1, 7 levels, 1 samples, layout 0, flags 0 is refused". (src: lab/2054970/SWARM.md)
- Several compute pipelines are reported as dispatched in parts, e.g., . (src: lab/2054970/SWARM.md)
- Spoof a high‑end GPU in the Wine registry  (lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Force a higher DX12 feature level  (lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Force all D3D12 feature‑option queries to return  "Force all D3D12 feature‑option queries to return " (lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- METALSHARP_CONFINE_CURSOR (0 or 1) on fullscreen is a candidate to fix the cursor‑hiding problem in DD2. (src: lab/2054970/APPROACHES.md)
- MetalSharp’s MoltenVK 1.4.3 pipeline cache and binary‑archive caching only affect shader compile time, not steady‑state FPS; our current route uses Mullion, not VKD3D. (src: lab/2054970/APPROACHES.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[cursor-hiding]] [[dragons-dogma-2]] [[metalsharp]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
