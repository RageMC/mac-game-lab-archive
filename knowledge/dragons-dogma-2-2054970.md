# Dragon's Dogma 2 (2054970) on NotProton
Full older detail: archive/knowledge/dragons-dogma-2-2054970-20261107.md (D3DMetal lane runs, 11-05/06 logs).

## Status 2026-11-07: gameplay reached on Mullion main 78509d7 + archive-off
- Intro cutscene 28-38 fps, GPU 13-29 ms. Menu (1080p) earlier 13-16 fps, GPU 28-63 ms (GPU-bound).
- Perf target ("runs perfectly", same settings): ComputerBase 1080p max details + DLSS/FSR Quality, no RT, open world near Melve, day:
  RTX 3060 47.3, RTX 4060 48.3, RX 7600 46.9, RX 6700 XT 49.2 fps avg -> M1 Max target ~47-49 fps
  (https://www.computerbase.de/artikel/gaming/dragons-dogma-2-benchmark-test.87472/seite-2). Next real step: A2 = fps at those settings.
- Replay safety: one timed START GAME click only; a second click at the same spot hovers "Select Saved Data to Load" (Load from Last at y 713).
  User cloud save exists (data001Slot.bin 2026-10-18): game-lab backs it up, never auto-clicks New Game/Continue.
- A2 run 20261107-081129 was stopped by a macOS "Developer Tools Access" password prompt (NEEDS-USER.md). Never attach debuggers/`sample`.
- Archive hang root cause + PR #175: [mullion-main-pipeline-archive-hang-dd2].

## Working lane (since 2026-11-06)
- Steam tool `notproton-mullion-rosetta-41073` (Rosetta; runner root crossover-27.0.0.41073-mullion = symlinks to 41073 runner with lib/dxmt replaced by Mullion),
  launch option `CX_GRAPHICS_BACKEND=dxmt`, no d3d12 proxy, pinned via lab/2054970/TOOL.
- NotProton wraps launches only for tools named notproton* listed in ~/Library/Application Support/notproton/tools (else Steam AppError_46 "OS Error 260").
- Why it works: DD2 needs 64-bit atomics on descriptor-heap resources (OPTIONS11 AtomicInt64OnDescriptorHeapResourceSupported). M1 (Apple7) has none;
  D3DMetal reports FALSE ("Unsupported graphics card" dialog); a spoofed cap passes the check but the game then aborts (below).
  Mullion (dttdrv/mullion, PR #11 merged 2026-10-19) emulates 64-bit atomics with locks below Apple8 and reports TRUE. Probe: FL 12_2.
- First launch compiles ~33k PSOs ("Compiling shaders...", ~5 min; cache $TMPDIR/../C/mullion/DD2.exe/shaders_400.db, 122 MB).
- Known: ~190x `GetResourceAllocationInfo ... BC1/BC4/BC7 512x512 ... is refused`: Mullion refuses 4 KB small-alignment requests whose estimate >64 KB
  (d3d12_texture.cpp PopulateWMTTextureInfo); vkd3d-proton accepts and pads (libs/vkd3d/resource.c). Local patch candidate.
- Kernel: IOGPUCommandDescriptor::prepare "remainingBytes = -425984" at ~7.1 GB required (wired-memory edge), seen once.
- The 13:40/13:56 exits (status 143) were the user stopping the game (Wine hid their cursor), not crashes.

## Dead lanes (why)
- RE Engine, DX12-only (config.ini Capability/TargetPlatform=DirectX12; Agility SDK D3D12Core.dll; DLSS/FSR3 dlls; no anti-cheat found). EULA + "Grab a controller" accepted 2026-11-05 (lab/AGREEMENTS.md).
- FEX + `CX_GRAPHICS_BACKEND=dxmt`: NotProton drops D3DMetal on aarch64-unix; CodeWeavers ARM64 builds ship no D3DMetal; bundled DXMT v0.80-279 has no d3d12.dll.
- Rosetta + D3DMetal 4.0b3 (fresh x86_64 prefix): "Unsupported graphics card / AtomicInt64..." Vendor/device spoof (D3DM_VENDOR_ID=4318 D3DM_DEVICE_ID=10118) does nothing: check is the OPTIONS11 cap.
  A d3d12.dll proxy answering TRUE passes the check, then the game aborts: c000001d (UD2) at DD2.exe+0xf67eff0 (end of .rex, filled at runtime by game protection;
  deliberate abort, not analysed further per DRM rule). Not the cause (A/B): MHW profile, ROSETTA_ADVERTISE_AVX=0, FSR4 hook/MetalFX, proxy diagnostics, xctrace.
  Renderer uses a visibility buffer + software rasterizer with 64-bit atomics (RW64BitDepthVisibilityBuffer) -> unrunnable on Apple7 without emulation (Mullion).
- REFramework VisibilityBufferEnabled toggle / DXIL i64 emulation tasks: obsolete (Mullion emulates). Search found no toggle (praydog/REFramework v1.5.4 notes only).
- MoltenVK #2884 is Diablo II Resurrected, not DD2.

## Lab fixes and gotchas
- game-lab.py `dx12_rosetta_plan()` (2026-11-05): preflight dx12 + runner lib/dxmt lacks d3d12.dll -> Rosetta tool + d3dmetal; sets replace_prefix for aa64 prefixes
  (replace_dx12_prefix moves pfx aside); test tests/game-lab-dx12-rosetta-test.sh; backup backups/game-lab.py.pre-dx12-rosetta-20261105.
- Tests that call compat_apply must set m.CONFIG to a temp file (an unisolated run once wrote a bogus app "3" into the real Steam config.vdf).
- Steam launch-option env DOES reach NotProton; verify in the current run's section of notproton-run log ("avx: ... from environment") or notproton.log "[launch] handed to /bin/sh -c".
- Session env sets D3DMETAL_FRAMEWORK_PATH to the FSR4-hooked copy for every Rosetta game; A/B with stock (runner lib/apple_gptk/external/D3DMetal.framework/Versions/A/D3DMetal).
- Install-script InstallerMessage.exe TypeLoadException under Mono: harmless.

## Sources
github.com/dttdrv/mullion (PR #11, v0.5-alpha.2); github.com/HansKristian-Work/vkd3d-proton (resource.c); github.com/NotProtonNot/NotProton (dylib/feats/compat.c);
steamcommunity.com/app/2246340/discussions/0/720115848603321971, /app/2054970/discussions/0/4352239547059820085, /4289187252719307834;
learn.microsoft.com/en-us/windows/win32/api/d3d12/ns-d3d12-d3d12_feature_data_d3d12_options11;
codeweavers.com/blog/mjohnson/2024/9/25/but-wait-theres-more-preview-wine-917-d3dmetal-20-now-available; github.com/KhronosGroup/MoltenVK/issues/2884

## 2026-11-07 11:45 deep dive (Opus): run 20261107-081129 collapse = local model on the GPU
- Menu frame time was 25-89 ms until 08:23, then 280-550 ms/frame from 08:24 to the end; at 08:37 macOS killed a command
  buffer with `kIOGPUCommandBufferCallbackErrorImpactingInteractivity` (0x0e) -> DXGI_ERROR_DEVICE_REMOVED.
- ~/.ollama/logs/server.log: agent-fast loaded 08:17:53, MLX runner started 08:24:02, 4-min generations until 08:29+.
  Exact time match. Caller: `~/.local/bin/la` (local Ollama, no game guard; digest.sh falls back to it, Claude runs call it).
  llm.py/fanout.py/local-worker/swarm already skip local while Wine runs; la did not.
- Fix: la now execs la-cloud while a wineserver(-x86|-arm64)/wine-preloader process exists (test: tests/la-game-guard-test.sh).
- Lesson: `pgrep -f '^[^ ]*wineserver( |$)'` (the RULES check) does NOT see NotProton Rosetta runs: the binary is
  wineserver-x86 under "Application Support" (space in path). Use `wineserver(-x86|-arm64)?( |$)`.
- That run's fps (12.1) is invalid as a measurement; earlier clean menu runs: ~25 fps.
- Mullion upstream: no commits after 78509d7 (2026-11-05) as of 11:50; open PRs worth A/B: #155 (specialize pipelines
  that differ only in targets), #167 (indirect draw with known count), #173 (tessellation via Metal tessellator).
  Source: https://github.com/dttdrv/mullion/pulls
