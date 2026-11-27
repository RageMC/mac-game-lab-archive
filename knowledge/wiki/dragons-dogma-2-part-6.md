---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (6)
aliases: ["dragons-dogma-2-part-6"]
tools: ["crossover", "d3dmetal", "moltenvk", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/SWARM.md", "lab/2054970/APPROACHES.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (6)

## Current
- A synchronization or resource request waits, directly contributing to frame stalls. (src: lab/2054970/SWARM.md)
- Slow/uneven frame delivery observed with a single frame sample spiking to ~138.76 ms. (src: lab/2054970/SWARM.md)
- Measure for overlay interference: launch succeeds with no overlay-related errors in console_log. console_log`." (src: lab/2054970/SWARM.md)
- Measure for windowed config: config persists after launch; game starts windowed, dialog gone. (src: lab/2054970/SWARM.md)
- Repeated log lines show the game process receives SIGTERM (exit code 143) and the wine prefix is killed immediately after.  ("game exited status=143") (src: lab/2054970/SWARM.md)
- A main-thread stall of 586 ms was recorded during the menu run, indicating a long pause that can cause noticeable lag. `: {"max_on_main_ms": 586}` (src: lab/2054970/SWARM.md)
- The game exits with status 143, causing the wine prefix to be killed. "\" (src: lab/2054970/SWARM.md)
- AppID 2054970 stops tracking the game process after exit, e.g., . "\"AppID 2054970 no longer tracking PID 86195, exit code 143\"" (src: lab/2054970/SWARM.md)
- forces `AtomicInt64OnDescriptorHeapResourceSupported` and all other option queries to TRUE, bypassing cap gate; `WINEDEBUG=+d3d12` shows each `D3D12_FEATURE_DATA_D3D12_OPTIONS*` returning TRUE; game passes dialog. "export D3DM_FORCE_D3D12_OPTIONS=1 D3DM_FORCE_D3D12_OPTIONS1=1 … D3DM_FORCE_D3D12_OPTIONS8=1 | Directly forces `AtomicInt64OnDescriptorHeapResourceSupported` and all other option queries to TRUE, bypassing cap gate. | `WINEDEBUG=+d3d12` shows each `D3D12_FEATURE_DATA_D3D12_OPTIONS*` returning TRUE. Game passes dialog." (src: lab/2054970/SWARM.md)
- CrossOver DX12 bottle with  toggle enabled uses pre-configured MoltenVK+DXVK DX12 implementation that may satisfy caps out-of-the-box; untried lane. "Create new CrossOver bottle, enable “DirectX 12” toggle, install Steam+DD2 inside. | CrossOver’s pre-configured MoltenVK+DXVK DX12 implementation may satisfy caps out-of-the-box. Untried lane." (src: lab/2054970/SWARM.md)
- Disabling Steam Overlay with  prevents overlay hooks from interfering with DX12 init/cap queries in Wine, which can cause false "Unsupported graphics card" dialog. "export GAMEOVERLAYENABLED=0 | Overlay hooks can interfere with DX12 init/cap queries in Wine, causing false “Unsupported”. | Launch; check `console_log` for overlay errors. Dialog gone." (src: lab/2054970/SWARM.md)
- Forcing windowed 1920x1080 in game config.ini (, `ScreenMode=0`, `Resolution=1920x1080`) avoids fullscreen-exclusive init failure on Mac and reduces initial GPU load for first launch. "Edit `Documents/CAPCOM/DRAGONSDOGMA2/config.ini`: , `ScreenMode=0`, `Resolution=1920x1080` | Avoids fullscreen-exclusive init failure on Mac; lower res reduces initial GPU load for first launch. | Config persists after launch. Game starts windowed, no dialog." (src: lab/2054970/SWARM.md)
- D3DMetal logs confirm DLLs loaded from D3DMetal path when overrides applied; GPU check then uses D3DMetal caps. (src: lab/2054970/SWARM.md)
- CrossOver's pre-configured MoltenVK+DXVK DX12 implementation may satisfy cap checks out of the box; game launches past dialog, reaches title screen, playable FPS (≥30).  "Game launches past dialog, reaches title screen, playable FPS (≥30)." (src: lab/2054970/SWARM.md)
- The game often terminates with exit code 143 (SIGTERM), as shown by logs like . (src: lab/2054970/SWARM.md)
- A main‑thread stall of up to 586 ms was observed during menu runs, indicated by `: {"max_on_main_ms": 586}`. `: {"max_on_main_ms": 586}` (src: lab/2054970/SWARM.md)
- Applying the ntdll fiber‑TSD patch (dappermint/winecx‑gptk #25) resolves SwitchToFiber crashes on Apple‑silicon Wine, as the patch . "The patch fixes that, preventing crashes that can" (src: lab/2054970/SWARM.md)
- Game exits with status 143, causing the wine prefix to be killed (src: lab/2054970/SWARM.md)
- AppID 2054970 no longer tracking PID 86195, exit code 143 (src: lab/2054970/SWARM.md)
- Game reports an unhandled exception during execution (src: lab/2054970/SWARM.md)
- DD2 exits with status 143, causing the wine prefix to be killed (src: lab/2054970/SWARM.md)
- F1 works: command buffers ending in the indirect resolver 14/frame (E1) -> 0.00 in every window; q1 cmdbufs/frame 30 -> 11-16; GPU busy (cmdbuf union) 62% -> 69-84%. (src: lab/2054970/APPROACHES.md)
- GPU ms/frame rose 20 -> 39 over the 42 min run: different pipelines appear late (ec60359e, b03488cc, 7f507f87...), pipeline 7432aeb8 stays 1.69 ms -> scene/workload change, NOT thermal throttling or a leak. (src: lab/2054970/APPROACHES.md)
- Profile mode itself forces waitUntilCompleted on every command buffer (d3d12_command_queue.cpp:875 ), so the profile's wait counts (20.6/frame) are an artifact; wall times under profile are not comparable to unprofiled runs. "Profile mode itself forces waitUntilCompleted on every command buffer (d3d12_command_queue.cpp:875 ), so the profile's wait counts (20.6/frame) are an artifact; wall times under profile are not comparable to unprofiled runs." (src: lab/2054970/APPROACHES.md)
- Pass GPU time sums to 14.7 ms/frame vs 21.1 ms cmdbuf busy: ~30% of GPU busy is between passes (130-195 encoders per frame). Profiled only; candidate for F4. (src: lab/2054970/APPROACHES.md)
- Mullion already encodes ExecuteCommandLists on its own queue threads (Hold(work)); 656/620 are queue threads, so  is ruled out. "Mullion already encodes ExecuteCommandLists on its own queue threads (Hold(work)); 656/620 are queue threads, so \"Mullion encode on the game thread\" is ruled out." (src: lab/2054970/APPROACHES.md)
- G1 DONE (SWEEP-20261110-0114, title, 120 s, A/B/A/B): DD2 config.ini UseComputeQueuePairing Enable 25.4 / 25.7 fps, Disable 25.4 / 25.3 (GPU 21.9-22.1 ms). No effect. Reverted to Enable. (src: lab/2054970/APPROACHES.md)
- Unprofiled title frame (HUD, notproton-wine-20261110-012233.log): present median 38.4 ms, GPU 21.9 ms, histogram centred 36-42 ms (not VSync quantized). ~16.5 ms of each frame is not GPU work and none of F1/G1/env A/Bs moved it: the frame chain is CPU(game, Rosetta) + GPU in series. The title scene cannot show gameplay cost -> A2 is the priority. (src: lab/2054970/APPROACHES.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
