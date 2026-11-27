# Positron / Bridgeplay / DLSS->MetalFX frame-gen recipe (2026-10-29)
## Positron (RayAnd/Positron, MIT, SwiftUI + compat_run.sh)
- Per-game profile: translator (Rosetta vs FEX), graphics (D3DMetal/DXMT/DXVK/WineD3D), sync msync/esync, ROSETTA_ADVERTISE_AVX=1, retina, dllOverrides, extraEnvironment. Rule: DX12 -> Rosetta+D3DMetal+AVX; DX11 -> DXMT(+msync); Vulkan (DOOM) -> DXVK/MoltenVK. All fixes individually toggleable.
- Quirks worth reusing: RDR2 = nvngx=d, vulkan-1=n,b, D3DM_ENABLE_METALFX=0, D3DM_SAMPLE_NAN_TO_ZERO=1, D3DM_FLUSH_POS_INF_TO_NAN=1, esync (anti-flicker). Witcher 3 5.0 DX12 = PSO proxy dinput8 + amd_fidelityfx_loader_dx12 proxy (Resources/fixes/witcher3/ffxproxy.c, hdrfix.c), skip REDprelauncher, native vcruntime140/_1, msvcp140, d3dcompiler_47. Fallout 76 overflows stack under FEX -> pin CX 26.3 Rosetta. SWTOR/CEF launchers: WineD3D + builtin vulkan-1 so the launcher window shows. HoMM Olden Era: retina off. dxmt-fps-cap 120 for loading scenes. exFAT ._ AppleDouble files delete; keep prefix on APFS.
## DLSS -> MetalFX and frame generation (D3DMetal 3/4)
- DLSS: swap nvngx-on-metalfx.dll as nvngx.dll, copy nvapi64, registry HKLM\Software\NVIDIA Corporation\Global\NGXCore\FullPath, D3DM_ENABLE_METALFX=1 (DXMT: DXMT_ENABLE_NVEXT=1) (Heroic PR 5984).
- Frame gen needs gdi32 reporting hardware GPU scheduling (D3DKMTEnumAdapters2 / D3DKMTQueryAdapterInfo patch). Cap counts generated frames: don't use D3DM_MAX_FPS=60 with FG.
- Streamline-2 games (Witcher 3 5.0): NGX opens system32\_nvngx.dll first (add alias); game skips slInit if ntdll exports wine_get_version -> wine-staging HideWineExports (HKCU\Software\Wine HideWineExports=Y). MacGameFix #26: DLSS-G feature check also reads the "is Wine" flag; je->jmp one-byte patch enables FG (110-120fps on M5 Pro, CX Preview 20261006, D3DMetal 4.0b2, D3DM_MTL4=1).
- Bridgeplay (NotProton fork, M5 Max GPTK4b3): RE Requiem, Spider-Man 2, 007 First Light 90+ fps with MetalFX; compat data in repo compat/games.json.
## Misc
- Uncork: Retina mode vs bottle DPI mismatch caused cropped fullscreen (fix: matching settings, borderless).
- Highball #240: Where Winds Meet DXMT random NSInvalidArgumentException in newComputePipelineState (garbage MTLDevice receiver), cache not the cause.
## Retry 2026-10-29
- knownQuirks list (60 appids) has no owned game; extra quirks: Fallout 2 = ddraw/dinput/dinput8 n,b + WineD3D; Sekiro disableHidraw; xaudio2_7 n,b (FO4, Skyrim SE, FO76), xaudio2_9 n,b (Starfield, Atomic Heart); W3 also winspool.drv=d. Recipe untestable until a DX12+DLSS game is owned.
