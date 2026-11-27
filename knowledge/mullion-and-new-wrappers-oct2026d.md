# Mullion (D3D10/11/12→Metal, DXMT fork) + Cuvee + misc finds — 2026-10-28

## Mullion — https://github.com/dttdrv/mullion
- Fork of DXMT (from commit 7c8dee1, 16 Sep 2026) by dttdrv; created 2026-10-05, v0.4 on 2026-10-25 (v0.1-pre1, v0.2 10-19, v0.3 10-20). LGPL 2.1+. Not to be reported to DXMT.
- Adds a DXIL front end + most of D3D12 (~28k LOC, 78k LOC tests): FL 12_2, SM 6.7, RT tier 1.1, mesh/amp shaders, VRS tier 2, tiled resources tier 3, sampler feedback, D3D11On12, ExecuteIndirect. Metal 4 on macOS 26, Metal 3 before. 64-bit games only; stock x86_64 Wine, no patches.
- v0.4: M1/M2 (Apple7/8) supported (0.1 needed M3+); 4x MSAA cap below Apple10; `install.sh --crossover <bottle>` makes per-bottle CrossOver root in ~/Library/Mullion/CrossOver (links to CX files; rerun after CX update). Config via `mullion.conf` next to exe or MULLION_CONFIG_FILE; `d3d11.metalSpatialUpscale` (PR #66) MetalFX spatial; MULLION_TRACE_<CATEGORY> (#70).
- Claimed perf (own Mac, unspecified chip): Black Myth Wukong 28 fps vs D3DMetal 4b3 34; GoW Ragnarök D3D12 26-28 vs 29-40 (shader-compile-skewed); Fire Strike 7003. Games named: FH5 (#34 fix), Unity 6 on D3D12, GoW Ragnarök. Open: Onimusha WotS crash after save on M5 (#69), M1 Pro wrong shadow volumes/2D lights (#72), D3D9 layer in progress (#68).
- Value for this M1 Max: first open D3D12 path that claims M1 support; compare with D3DMetal 3 for DX12 titles. Treat as pre-release.

## Cuvee — https://github.com/YesStonksMan/cuvee
- Builds CX 26.3 OSS Wine 11.0 from CodeWeavers source + patches (macOS 27, via Rosetta). Useful patches to borrow: steamwebhelper `--no-sandbox --in-process-gpu --disable-gpu` (black Steam window), Battle.net same flags, gameoverlayui `-no-dwrite` (blank overlay text: DirectWrite renders nothing), EnumWarpAdapter fix, GPU LUID from MoltenVK (top bit cleared), `%gs:0x8` is not TEB stack base on macOS (CEF slow 0.4 fps → 60), VirtualAlloc MEM_RESET_UNDO refused (Chromium stutter).
- DX12 via vkd3d-proton on MoltenVK (build-vkd3d-proton.sh, "VKD3D-Proton-MacOS" fork): 3DMark Steel Nomad 2372 vs native Metal ~2990 vs Wine vkd3d 265. Time Spy black screen (MoltenVK limits). Ubisoft Connect window white; EA app unverified.

## Smaller finds
- rainler/witcher3-sikarugir-rt-workaround: D3DMetal 4 beta2 aborts compiling PTRGS_SharcUpdateFinal (`air.atomic.global.cmpxchg.weak.i64` unlowered = 64-bit atomics missing on GPU); shim substitutes inactive kernel when PT off. Insight: D3DMetal RT failures can be 64-bit-atomic shader compile errors; hook pipeline creation to stub.
- dannydiaz04/m5-wine-runner: per-title backend routing (D3DMetal / DXMT / MoltenVK-RT / XIV on Mac); notes GPTK 4 betas need newer Wine than GPTK Wine 7.7; D3DM_ENABLE_METALFX=1 hooks DLSS→MetalFX; ROSETTA_ADVERTISE_AVX=1.
- renancamm/ksa-macos-molten-patcher: KSA (Kitten Space Agency) on Sikarugir WS12WineSikarugir11.0_1 with patch-the-game-files mod (.patch/.replace).
- reF0o0/mac-galgame-notes (zh): visual novels on Sikarugir; Senren*Banka ED black: dyld replacing libiconv crashes GStreamer + krmovie.dll bounds byte + WMA Pro undecodable. D9VK for old D3D9 Artemis games.
- Other wrappers (all just launchers): UniveGame, Cellar (alimicious, KSWORK2001), irori, cave, windows-portal, BEER, Nightforge, EscApp-Runtime, corkscrew/mod-manager (mod managers for CX bottles), notproton-bottlepatch (armax9: native Steam games through CX bottle keeping NotProton per-game settings).
