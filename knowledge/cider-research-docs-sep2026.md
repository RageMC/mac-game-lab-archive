# Cider research docs (CervantesHallo/Cider docs/research, written 2026-09-26/27; read 2026-10-29)
Chinese-language, source-cited, confidence-tagged. M3/macOS 26.5 author. Docs 02,05,08,17,18,19,20 read (summaries); 21-26 (mihoyo/winemac frame feasibility) unread.
## Winemac / CEF (Steam black window class)
- Upstream cross-process *top-level* Metal swapchain: wine-11.11 (MR !10935). *Child-window* cross-process swapchain NOT implemented (FIXME + VK_ERROR_INCOMPATIBLE_DRIVER). Wine bug 60263 (patch 82030 vs 11.16). Forks with impl: dappermint d81a288, Highball 0007. ExtEscape alt MR !11058 open. => explains Gcenx#174 Steam black window on 11.x (see oct29-winemac-surface-metalsharp.md).
- CX 26.3 public winemac has no CAContext/CALayerHost; how CX draws Steam CEF is unknown (maybe closed cxcompatdb.so, CW Hack 24067).
- Upstream DXMT returns E_FAIL for HWND of other process; Highball fork env `DXMT_ALLOW_CROSS_PROCESS_SWAPCHAIN=1` removed Battle.net libcef int3 on Wine 11 engines (login area then black). Doc says check may not be the blocker for standard Chromium (GPU proc owns child HWND) - verify via logs.
- CX applies binary patches to libcef/Qt5WebEngine (gs:[8] -> gs:[0x30] TEB); upstream Wine >=10.5 swaps GSBASE (MR !6866) so not needed upstream. CEF command_line_args_disabled patches for Epic/Ubisoft launchers.
- WebView2 apps: Wine-detect flags (`--no-sandbox --disable-gpu --single-process`) + software GL can cause first-frame-only rendering.
## Graphics
- KosmicKrisp: Vulkan 1.3 conformant 2025-10-30, 1.4 conformant 2026-09-25; SDK 1.4.357 (2026-07-28) Metal 4 encoding, needs macOS 26, up to 2.35x. Lacks geometryShader, fillModeNonSolid, XFB, sparse, RT, mesh => cannot run upstream DXVK (needs GS+fillMode) or vkd3d-proton (needs transformFeedbackQueries AND single-texel buffer alignment; two blockers). libpoly (Mesa src/poly) has GS/XFB lowering; kk uses it for tessellation (Mesa 26.2). No GS/XFB MR as of 2026-09-27; Draft RT MR !43303. squidbus kk sparse buffer binding (shadPS4).
- wined3d Vulkan renderer needs no GS/fillMode => only upstream Vulkan D3D9 path runnable on KosmicKrisp.
- D3DMetal 4.0b2: x86_64 only; works on macOS 26 via Metal3 backend (philippremy script, fixes UE5.6 MaximumSamplerHeapSize assert); `D3DM_MTL4=1` only effective macOS 27+, Highball found MTL4 timing bug on 27.0 -> default D3DM_MTL4=0. DX12->Metal4, DX11->Metal3. D3DMetal DLSS->MetalFX: `D3DM_ENABLE_METALFX=1`.
- DXMT d3d12: 9 PR parts merged Jul-Sep 2026, DXBC SM5.1 only, DXIL = E_NOTIMPL, no GS/HS/DS/SO, FL11_1, only Animal Well known working; v0.80 (2026-04-23) relicensed MIT->LGPL.
- CX 27 Jul preview: "No D3DMetal in this build".
## 32-bit / x87 / legacy
- CX wine has `mach_vm_remap` alias in opengl32 wow64_map_buffer (since 23.5); upstream (11.18) lacks it -> shadow-buffer copy "expect performance issues". Upstream MR !8907 refactor.
- Highball HL2 demo (M1 Pro, macOS 27): Sikarugir Wine10 wined3d 38fps (DXVK 17); CX26.3-based Wine11 wined3d 131fps; +x87sidecar 174fps. Gain from CX tree (msync/winemac), not renderer.
- macOS 27 `sudo game-test-tool enable` (beta): legacy Intel games, disables Rosetta, new system behaviour; not in release.
- WoW 3.3.5a: x87 loops 87-90% frame time.
## Launchers/anticheat/DRM
- Steam client 64-bit only since 2025-12-19 (win64 prefix needed). Native macOS Steam + compat bridges: macos-steam (AGPL, v0.5.0 2026-09-05), ullage, kaon (flip m_bCompatEnabled / appinfo.vdf, lsteamclient-like).
- Highball recipes (highball-db, CC0 JSON): Epic launcher ACL audit hang on Wine10; GOG Galaxy black/crash Qt6WebEngineCore+0x292ada; Ubisoft Connect needs Wine11+DXMT.
- Denuvo: Irdeto blog 2026-08-27 says fixed multi-Proton-version fingerprint behaviour; WINE_CPU_TOPOLOGY changes can trigger lockout; keep fingerprint settings per game fixed.
- Per-game fix data layers: umu-database (CSV), protonfixes, CrossTie XML, Highball JSON.
## Wine baseline
- Upstream has no stable 10.0.x/11.0.x maintenance releases; Cider uses wine-11.18 + CX 26.3 patches + msync; 11.17 had startup regressions #60327/#60331/#60337 fixed in 11.18.
## Open
- Docs 21-26 (winemac frame feasibility, mihoyo) unread. Check Cider releases (cider-cx26.3 engine, Highball patches 0001-0013, msync for inproc_sync).

## Steam #174 log check (2026-10-29)
Grepped ~/scratch-steam174/{cx11.17,ms4,w10c}.log.gz for FIXME/INCOMPATIBLE_DRIVER/cross-process/swapchain: no match for the child-window swapchain FIXME or VK_ERROR_INCOMPATIBLE_DRIVER. Logs hold only +win traces (window_surface_flush, "using parent window surface") plus MoltenVK init; no +macdrv/+vulkan channel, so absence is inconclusive. Steam (CEF) in these logs renders through wine window surfaces (software path), not a Vulkan child-window swapchain. DXMT env/patch 82030 build NOT done (gate not met). To decide properly: rerun with WINEDEBUG=+macdrv,+vulkan,fixme and grep the FIXME.
