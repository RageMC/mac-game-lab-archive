---
type: tool
title: NotProton (Steam compat tool for macOS): Part (4)
aliases: ["notproton-part-4"]
tools: ["crossover", "d3dmetal", "dxmt", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["notproton-overlay-design-nov08.md", "lab/2054970/SWARM.md", "https://github.com/shirty445/NotProton", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md"]
---
# NotProton (Steam compat tool for macOS): Part (4)

## Current
- CrossOver/CrossOver Preview fixes require verification run in lab bottle; launcher wrapper inventory and per-game env inventory not yet implemented. (src: notproton-overlay-design-nov08.md)
- Default AVX advertisement env var is ROSETTA_ADVERTISE_AVX=1. (src: lab/2054970/SWARM.md)
- Default WINEMSYNC value is 0. (src: lab/2054970/SWARM.md)
- Default RetinaMode value is 0. (src: lab/2054970/SWARM.md)
- NotProton sets WINEDLLOVERRIDES to override MSVC runtimes and Steam client libraries. (src: lab/2054970/SWARM.md)
- NotProton sets STEAM_COMPAT_PROTON=1. (src: lab/2054970/SWARM.md)
- NotProton supports both FEX and Rosetta Wine versions, recommending Rosetta as default but allowing per‑game selection of FEX for testing backend behavior.  (src: https://github.com/shirty445/NotProton) (src: inbox/SWARM-SELF.md)
- – The Wine process received a termination signal (likely SIGTERM), causing it to shut down prematurely. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- – The game process exited with status code 143, which corresponds to a termination signal, leading to the Wine prefix being killed. (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- D3DMetal reports  when populating texture info, indicating unsupported texture parameters on M1 Max. "warn:  PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" (src: lab/2054970/SWARM.md)
- NotProton DXMT logs show  when running Dragon's Dogma 2. (src: lab/2054970/SWARM.md)
- NotProton DXMT refuses 3D texture allocation for format 98: (src: lab/2054970/SWARM.md)
- NotProton Wine logs show missing Windows.Foundation.UniversalApiContract: (src: lab/2054970/SWARM.md)
- NotProton Wine fails to create winebth driver: \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/2054970/SWARM.md)
- NotProton Wine winebth service fails to start: winebth" failed to start: 1359" (src: lab/2054970/SWARM.md)
- NotProton launcher logs show game exit: (src: lab/2054970/SWARM.md)
- NotProton's D3D12‑to‑Metal translation (DXMT) refuses to allocate 3D (volume) textures for DXGI formats 71, 72, 80, 98, 99, logging E_INVALIDARG warnings. (src: lab/2054970/SWARM.md)
- The log shows repeated GetResourceAllocationInfo refusals for 3D textures, indicating the backend cannot handle those formats. (src: lab/2054970/SWARM.md)
- Dragon’s Dogma 2 launch under NotProton crashes with a .NET System.TypeLoadException because the Windows Runtime contract assembly Windows.Foundation.UniversalApiContract is missing. (src: lab/2054970/SWARM.md)
- The NotProton run logs report the game exiting early with status 143, indicating the process is terminated after the fatal exception. (src: lab/2054970/SWARM.md)
- NotProton's D3DMetal/DXMT backend refuses to allocate 3D (volume) textures for DXGI formats 71, 72, 80, 98, 99, logging E_INVALIDARG errors. (src: lab/2054970/SWARM.md)
- The .NET installer for Dragon's Dogma 2 crashes with System.TypeLoadException because the Windows Runtime contract assembly Windows.Foundation.UniversalApiContract (v14.0.0.0) is missing in Wine. (src: lab/2054970/SWARM.md)
- Affected DXGI formats include 71, 72, 80, 98, 99 as shown in GetResourceAllocationInfo warnings. (src: lab/2054970/SWARM.md)
- The .NET installer failure prevents game launch, as indicated by fatal unhandled exception logs. (src: lab/2054970/SWARM.md)
- Game exits with status 143, causing NotProton to kill the wine prefix. (src: lab/2054970/SWARM.md)
- The NotProton runner used for Dragon's Dogma 2 is build  with Mullion v0.5a2 (CrossOver 41073, Rosetta). "runner: build 27.0.0.41073-mullion (Mullion v0.5a2 (CrossOver 41073, Rosetta))" (src: lab/2054970/SWARM.md)
- NotProton injects  disabling several Visual C++ runtime DLLs and forcing `steamclient` to native. "WINEDLLOVERRIDES=concrt140=n,b;msvcp140=n,b;msvcp140_1=n,b;msvcp140_2=n,b;msvcp140_atomic_wait=n,b;msvcp140_codec (src: lab/2054970/SWARM.md)
- The environment variable  is being tested in auto‑sweep experiments. "STACKED test of MULLION_D3D12_METAL4=1 (auto-20261109-0250.json; results in SWEEP-*.md)" (src: lab/2054970/APPROACHES.md)
- A runner variant  is reported in tests, used with d3dmetal and Mullion pinned. "compat_source reports notproton-fex-rosetta-41073 / d3dmetal with Mullion pinned: the lane used needs checking before trusting this number." (src: lab/2054970/APPROACHES.md)
- NotProton fails to launch Dragon's Dogma 2 due to a missing UWP API, producing a System.TypeLoadException for Windows.Foundation.UniversalApiContract (Version 14.0.0.0) (src: lab/2054970/SWARM.md)
- Dragon's Dogma 2 under NotProton exits with status 143, indicating the game process is killed by SIGTERM (src: lab/2054970/SWARM.md)
- DXMT/D3DMetal rejects volume texture allocation for 3‑D textures, logging errors such as  and "GetResourceAllocationInfo: texture of dimension 3, format 98, 512x512x1, 7 levels, 1 samples, layout 0, flags 0 is refused" in Dragon's Dogma 2. (src: lab/2054970/SWARM.md)
- The game fails to start because the Wine environment lacks the WinRT assembly, producing  leading to a System.TypeLoadException. (src: lab/2054970/SWARM.md)
- NotProton's D3DMetal translation rejects volume texture allocation for several DXGI formats, causing E_INVALIDARG errors. (src: lab/2054970/SWARM.md)
- NotProton's D3DMetal translation splits compute pipelines into partial dispatches, indicating potential serialization/performance loss. (src: lab/2054970/SWARM.md)
- NotProton logs  when the game process ends with SIGTERM, causing the Wine prefix to be terminated. "=== game exited status=143, killing wine prefix ===" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- NotProton may output  indicating the helper script (iscriptevaluator.exe) finished successfully even if the main game executable fails to launch. "=== helper exited status=0 ===" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- NotProton reports loss of PID tracking for a game with messages like . "AppID 2054970 no longer tracking PID 86195, exit code 143" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- NotProton logs  when an unhandled exception occurs during game execution, leading to a crash. "Unhandled Exception:" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- NotProton may log  when it receives a termination signal, prompting it to kill the Wine prefix. "=== termination signal received, killing wine prefix ===" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[mullion]] [[notproton]] [[rosetta]]
