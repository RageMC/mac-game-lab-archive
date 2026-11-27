---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part
aliases: ["dragons-dogma-2-part"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/APPROACHES.md, knowledge/dragons-dogma-2-2054970.md", "lab/2054970/APPROACHES.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "knowledge/lab-input-keys.md", "lab/2054970/RESEARCH.md", "dd2-b1-b2-atomic64-fastpath-nov08.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "lab/2054970/SWARM.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part

## Current
- DD2 (Steam 2054970) is the lab's FOCUS game; goal = ~47-49 fps avg at 1080p max, DLSS/FSR Quality, no RT (ComputerBase open-world run; RTX 3060 47.3, RX 6700 XT 49.2). Status: reaches title, main menu and save-slot screen; measured 21.8 fps avg (GPU-bound), intro cutscene 28-38 fps, menu 13-16 fps. Not yet perfect. (src: lab/2054970/APPROACHES.md, knowledge/dragons-dogma-2-2054970.md)
- Root cause on D3DMetal 4.0b3: the game needs 64-bit atomics on descriptor-heap resources, which M1 (Apple7) Metal lacks ("Unsupported i64 atomic operation for given target", AGXMetalG13X), so it shows "Unsupported graphics card". See [[i64-atomics-apple7]]. (src: lab/2054970/APPROACHES.md)
- Current lane: [[mullion]] (main 78509d7 + local archive-off patch) in a dedicated CrossOver runner with the pinned [[notproton]] tool, launched with `CX_GRAPHICS_BACKEND=dxmt %command%`. Mullion emulates the i64 atomics on Apple7. (src: lab/2054970/APPROACHES.md)
- Mullion's per-program pipeline archive (PR #154) must stay OFF unless MULLION_PIPELINE_ARCHIVE=1: `-[MTLBinaryArchive serializeToURL:]` faults under Rosetta on macOS 27.2 and deadlocks shader compilation ("Compiling shaders..." froze 25 min). PR #175 (sharding) did not fix it. Debug with `sample` + flight dumps + fault log, not lldb/winedbg. See [[shader-compile]]. (src: knowledge/mullion-main-pipeline-archive-hang-dd2.md)
- Spoofing AtomicInt64OnDescriptorHeapResourceSupported on D3DMetal is risky on Apple7 (capability absent in Metal; may crash later). GPU identity env vars `D3DM_VENDOR_ID=4318 D3DM_DEVICE_ID=10118` are the cheapest untested try; the FH5 D3D12 proxy (xvferxedd/fh5-d3dmetal-fix) does not work as-is for DD2's NotProton+Rosetta lane. (src: knowledge/d3d12-proxy-over-d3dmetal.md)
- Input: DD2 keys did nothing until tools/post-key.sh (HID tap + frontmost window); verified only on a stand-in window, still to confirm on a real DD2 run (gkey result "via=hid front=<pid>"). (src: knowledge/lab-input-keys.md)
- Denuvo was removed on 2026-09-01 (exe size drastically reduced). Linux/Proton hints (TargetPlatform=DirectX11 in config.ini, GE-Proton 9.2) were for AMD/NVIDIA hosts, not relevant here. (src: lab/2054970/RESEARCH.md)
- Shader 054f6c09 in DD2 contains a single i64 UMax atomic operation whose result is unused. (src: dd2-b1-b2-atomic64-fastpath-nov08.md) (src: lab/2054970/APPROACHES.md)
- The 15.7 -> 27.1 menu fps after the B2 fast path was mostly the local AI being off plus screen noise: the hot pipeline 054f6c09 only went 0.157 -> 0.152 ms per dispatch. 054f6c09 is RE Engine's meshlet visibility-buffer software rasterizer (one 64-bit InterlockedMax per pixel) and takes ~35-49% of GPU time in heavy 3D frames (60-90 ms frames, ~15 fps). Lock table 4096 -> 262144 locks (local patch, MULLION_ATOMIC64_LOCKS) gave 0.139 ms/dispatch (-9%). (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- Newer D3DMetal builds expose AtomicInt64OnDescriptorHeapResourceSupported because residency-sets are enabled, letting the game's capability check pass. (src: lab/2054970/SWARM.md)
- - The current 4.0b3 build lacks the MVK_CONFIG_USE_RESIDENCY_SETS flag, causing the capability check to fail; a newer build reports the feature as present. (src: lab/2054970/SWARM.md) MVK_CONFIG_USE_RESIDENCY_SETS` flag, causing the capability check to fail. A newer build reports the feature as present" (src: lab/2054970/SWARM.md)
- Switch the DX12 translation layer to VKD3D‑Proton. VKD3D‑Proton translates DX12 → Vulkan → MoltenVK directly. It reports a full DX12.1 feature set (including the atomic‑int‑on‑descriptor‑heap capability) even when D3DMetal fails, so the game’s GPU check may pass. (src: lab/2054970/SWARM.md)
- WINEMSYNC=1 can raise FPS by ~20‑35% in DD2 town scenes by moving Wine event‑loop to kernel space.  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- NotProton launch options silently drop MULLION_* env vars; use  to pass them to the game. "NotProton passes launch-option env to the game ONLY for CX_GRAPHICS*/D3DM_*/DXMT_*/DXVK_*/FEX_*/MTL_*/ROSETTA_*/Steam* + WINEMSYNC/WINEDLLOVERRIDES/WINEDEBUG/WINEDLLOVERRIDES (run script line ~1878). MULLION_* in a Steam launch option is silently dropped" (src: lab/2054970/APPROACHES.md)
- Steam SIGTERM crashes on launch when logged off; fix by restarting Steam when  detects "Log session ended". "steam://exit left steam_osx running but logged off; Steam SIGTERMed every launch at once. game-lab.py steam_ensure() now restarts Steam when it is not running or logged off (connection_log "Log session ended")" (src: lab/2054970/APPROACHES.md)
- p99 50.06 ms : 50.06 (src: lab/2054970/SWARM.md)
- Mullion pipeline compile time for shader 054f6c09 logged at 1.43 ms via MULLION_DIAG=profile. (src: lab/2054970/APPROACHES.md)
- User session runs now unload local AI model before launch to prevent GPU memory contention and noisy FPS. (src: lab/2054970/APPROACHES.md)
- Patch ntdll.dll in the prefix with dappermint/winecx-gptk#25 to fix SwitchToFiber/ConvertThreadToFiber issues on Apple Silicon, preventing potential crashes during initialization. dappermint/winecx-gptk#25` to `ntdll.dll` in the prefix to fix `SwitchToFiber`/`ConvertThreadToFiber` issues." (src: lab/2054970/SWARM.md)
- Disable Steam Overlay by adding GAMEOVERLAYENABLED=0 to launch options to prevent overlay hooks from interfering with DX12 initialization and capability queries, which can cause false  errors. "Add `GAMEOVERLAYENABLED=0` to launch options." "Steam Overlay hooks can interfere with DX12 initialization and capability queries, causing false 'Unsupported' errors." (src: lab/2054970/SWARM.md)
- Auto-sweep queued with  (auto-20261108-1256.json; results in SWEEP-*.md) "MVK_CONFIG_ENABLE_EXPERIMENTAL_RAY_TRACING=1; MULLION_GPU_FAMILY=Apple7; MULLION_FLIGHT=exit; MULLION_D3D12_DUMP_FRAMES=1 (auto-20261108-1256.json; results in SWEEP-*.md)" (src: lab/2054970/APPROACHES.md)
- OCR guard (tools/sweep.py FORBID ) works; it saw the user's save summary on the load screen and aborted safely — flow reached "Load from Last Saved Data" "Sweep 11:04 base variant aborted-safe: the OCR guard (tools/sweep.py FORBID ) saw the user's save summary on the load screen. The guard works; the flow reached \"Load from Last Saved Data\"" (src: lab/2054970/APPROACHES.md)
- Fix needed: reach New Game on an empty lab slot; Change Save Slot can overwrite Player's save, so the slot must be checked first (src: lab/2054970/APPROACHES.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[i64-atomics-apple7]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
