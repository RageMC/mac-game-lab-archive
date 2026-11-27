# Wiki lint (2026-11-26 03:02)
Supervisor: act on these. STALE/CONTRADICTION/REVIEW.md items need a decision; gaps -> web search or a task in tasks/.

- DEAD SOURCE MetalSharp-Wine README in [[metalsharp-archive]]
- DEAD SOURCE patches/ and docs in [[metalsharp-archive]]
- DEAD SOURCE docs/games-supported.md in [[metalsharp-archive]]
- DEAD SOURCE configs/mtsp-rules-fex.toml in [[metalsharp-archive]]
- DEAD SOURCE both files in [[metalsharp-archive]]
- DEAD SOURCE MetalSharp-Wine docs in [[metalsharp-archive]]
- COVERAGE: 125 of 379 dumps cited by no wiki page (compile candidates)
- CONTRADICTION? [[anti-cheat-part-2]] A "CodeWeavers documents exceptions by game" vs B "no CodeWeavers statement found on EAC/BattlEye"
- CONTRADICTION? [[anti-cheat-part-2]] A "StonkGuy/eac-arm64-emulation-poc includes 50+ FEX patches fixing EAC issues" vs B "Fortnite/Apex/Rust/VRChat/WARDOGS (EAC; no Mac EAC runtime)"
- CONTRADICTION? [[anti-cheat-part-2]] A "Disabling in‑game Easy Anti‑Cheat can be achieved by keeping the Wine prefix clean and not overriding EAC DLLs" vs B "Fortnite/Apex/Rust/VRChat/WARDOGS (EAC; no Mac EAC runtime)"
- CONTRADICTION? [[anti-cheat-part-2]] A "CrossOver Mac generally cannot run Windows kernel anti-cheat" vs B "StonkGuy/eac-arm64-emulation-poc includes 50+ FEX patches fixing EAC issues"
- CONTRADICTION? [[anti-cheat-part-2]] A "The M1 Max trial status indicates that no EAC titles have been tested due to the need for a throwaway Steam account and potential EAC ban risks" vs B "StonkGuy/eac-arm64-emulation-poc includes 50+ FEX patches fixing EAC issues"
- CONTRADICTION? [[assist-hook-quota-burn-and-fanout-per-provider-cap-2026-11-2]] A "410 and 402 were never marked dead." vs B "mark_dead also covers 410 and 402."
- CONTRADICTION? [[dragons-dogma-2-part-5]] A "D3D12 texture creation fails with E_INVALIDARG for 3D textures (dimension 3) across multiple DXGI formats" vs. "D3D12 texture creation fails repeatedly with E_INVALIDARG for 3D textures across multiple DXGI formats, preventing volume texture allocation." (both state failure, not contradiction)
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "Successful launch shows no dialog and reaches the title screen." vs. "Installer fails with System.TypeLoadException missing Windows.Foundation.UniversalApiContract Version=14.0.0.0." Contradiction: one indicates success, other indicates failure.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "Resource allocation refused for 3D textures (dimension 3) for formats 71, 72, 80, 98, 99 at various sizes" vs. "Resource allocation is refused for several texture formats (98,71,72,80,99) at various dimensions and mip levels, causing texture creation failures." Same, not contradiction.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "WINEMSYNC=1 and D3DM_SUPPORT_DXR=1 provide no measurable FPS improvement for DD2; base 20.1 fps avg vs 19.6/18.6/19.6 with env vars." vs. "D3DM_SUPPORT_DXR=1 does not improve fps and is rejected for the benchmark end‑scene." Both same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "Mullion/dxmt digest number (25.7) is a different backend." vs. "MetalSharp’s DD2 rule uses pipeline=dxmt on Mullion, identical to our current routing, so no performance gain is expected from routing alone." Not contradiction.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "Set CX_GRAPHICS_BACKEND to vkd3d to use VKD3D‑Proton instead of D3DMetal." vs. "MetalSharp v6.0 arm64 tarball has been downloaded to /tmp/ms-dl and SHA256 verified OK, but not yet installed." Not contradiction.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "D3D12 3D texture allocation refused for multiple formats (98, 71, 80, 72, 99) with" vs. "D3D12 3D texture allocation is refused by the Metal backend, causing missing assets and rendering breakdowns." Same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "WINEMSYNC=1 and D3DM_SUPPORT_DXR=1 provide no measurable FPS improvement for DD2; base 20.1 fps avg vs 19.6/18.6/19.6 with env vars." vs. "D3DM_SUPPORT_DXR=1 does not improve fps and is rejected for the benchmark end‑scene." Same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "D3D12 texture creation fails with E_INVALIDARG for 3D textures (dimension 3) across multiple DXGI formats" vs. "D3D12 texture creation fails repeatedly with E_INVALIDARG for 3D textures across multiple DXGI formats, preventing volume texture allocation." Same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "Resource allocation refused for 3D textures (dimension 3) for formats 71, 72, 80, 98, 99 at various sizes" vs. "Resource allocation is refused for several texture formats (98,71,72,80,99) at various dimensions and mip levels, causing texture creation failures." Same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "WINEMSYNC=1 and D3DM_SUPPORT_DXR=1 provide no measurable FPS improvement for DD2; base 20.1 fps avg vs 19.6/18.6/19.6 with env vars." vs. "D3DM_SUPPORT_DXR=1 does not improve fps and is rejected for the benchmark end‑scene." Same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "D3D12 3D texture allocation is refused by the Metal backend, causing missing assets and rendering breakdowns." vs. "D3D12 3D texture allocation refused for multiple formats (98, 71, 80, 72, 99) with" same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "WINEMSYNC=1 and D3DM_SUPPORT_DXR=1 provide no measurable FPS improvement for DD2; base 20.1 fps avg vs 19.6/18.6/19.6 with env vars." vs. "D3DM_SUPPORT_DXR=1 does not improve fps and is rejected for the benchmark end‑scene." same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] - "D3D12 texture creation fails with E_INVALIDARG for 3D textures (dimension 3) across multiple DXGI formats" vs. "D3D12 texture creation fails repeatedly with E_INVALIDARG for 3D textures across multiple DXGI formats, preventing volume texture allocation." same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] Thus only clear contradiction is success vs failure. Also "MetalSharp’s DD2 rule uses pipeline=dxmt on Mullion, identical to our current routing, so no performance gain is expected from routing alone." vs. "Mullion/dxmt digest number (25.7) is a different backend." They conflict on whether same back
- CONTRADICTION? [[dragons-dogma-2-part-5]] Also "WINEMSYNC=1 and D3DM_SUPPORT_DXR=1 provide no measurable FPS improvement for DD2; base 20.1 fps avg vs 19.6/18.6/19.6 with env vars." vs. "D3DM_SUPPORT_DXR=1 does not improve fps and is rejected for the benchmark end‑scene." same.
- CONTRADICTION? [[dragons-dogma-2-part-5]] Thus answer: two contradictions.A "Successful launch shows no dialog and reaches the title screen." vs. "Installer fails with System.TypeLoadException missing Windows.Foundation.UniversalApiContract Version=14.0.0.0."
- CONTRADICTION? [[dragons-dogma-2-part-5]] A "MetalSharp’s DD2 rule uses pipeline=dxmt on Mullion, identical to our current routing, so no performance gain is expected from routing alone." vs. "Mullion/dxmt digest number (25.7) is a different backend."
- CONTRADICTION? [[dragons-dogma-2-part-8]] A "InstallerMessage.exe references WinRT contract Windows.Foundation.UniversalApiContract v14, which is missing in Wine, causing a TypeLoadException" vs B "InstallerMessage helper is non‑blocking and only shows a codec info dialog; its failure does not affect game rendering or FPS"
- CONTRADICTION? [[dragons-dogma-2-part-8]] A "Game process exits with status 143 (SIGTERM) after the WinRT TypeLoadException" vs B "The game launches without an  dialog, reaches the title screen, and logs ≥ 30 fps"
- CONTRADICTION? [[dxmt-archive-4]] - “Use native ARM64 Wine + FEX + DXMT runtime to avoid Rosetta for launcher/helpers” vs “Prefer Rosetta 2 + binfmt_misc for x86_64 translation on Apple Silicon, achieving 3–5× faster workloads than QEMU.”
- CONTRADICTION? [[dxmt-archive-4]] - “Use ARM‑native Wine + box86/box64 instead of x86_64 Wine under qemu emulation” vs “Prefer Rosetta 2 + binfmt_misc for x86_64 translation on Apple Silicon, achieving 3–5× faster workloads than QEMU.”
- CONTRADICTION? [[fex-part-4]] A "FEX fixes for D3DMetal UAV hangs, EAC faults, and black windows were validated; reserved UAV bugs are UTM‑specific, not general." vs B "EAC on FEX has no fixes applied because CrossOver uses mixed prologues and no video tests have run."
- CONTRADICTION? [[local-model-only-pause-pause-local]] A "why is it paused i only wanted the local model to be paused" vs B "The main chat had paused the local model by booting out local.claude-llama-cpu AND local.claude-localworker and unloading Ollama (18:55). That stopped the worker's cloud-only jobs too (heartbeat 156 min old, health check queued a 
- CONTRADICTION? [[macos-26-27-prefix-init-hang-and-d3dmetal-occlusion-lab-stat]] A "wineboot prefix init hangs on macOS 26 (FEX and Rosetta) in winemac run_cocoa_app; MacBottle PR #198 workaround WINEDLLOVERRIDES=winemac.drv=d until .update‑timestamp exists."
- CONTRADICTION? [[moltenvk]] A "Serialize Vulkan pipeline caches to disk with at shutdown and reload with vkCreatePipelineCache() at startup so MoltenVK skips SPIR-V→MSL shader conversion on subsequent launches" vs B "every launch re-pays a MoltenVK shader compile that cannot be persisted"
- CONTRADICTION? [[moltenvk]] A "Use / vkCreatePipelineCache() to save pipeline binary data to disk between application runs, avoiding repeated shader compilation" vs B "every launch re-pays a MoltenVK shader compile that cannot be persisted"
- CONTRADICTION? [[notproton-part-6]] A "Result: Vortex window (1536x7" vs B "window 1536x787 drawn"
- CONTRADICTION? [[notproton-part-8]] A "NotProton updates its bundled DXMT to version 0.80, enhancing Direct3D 10/11 support and performance." vs B "The DXMT 0.80 update was rejected/paused on 2026-11-15 pending the Triptych project; further releases are logged in WATCH.md and no game will be tested until the lab restarts."

## Gaps to research on the web
- none

## REVIEW.md open items: 1
