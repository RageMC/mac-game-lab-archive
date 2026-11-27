---
type: tool
title: FEX-Emu on macOS: Part (2)
aliases: ["fex-part-2"]
tools: ["d3dmetal", "dxmt", "kosmickrisp", "metalsharp", "moltenvk", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/eac-on-mac-via-fex-vm.md", "knowledge/wine-builds-kosmickrisp.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "endfield-hadron-steamwine-oct29.md", "madeira-ios-dxmt-fixes.md", "oct29-winemac-surface-metalsharp.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "wine-build-lessons-cave-sogen-oct30.md", "witcher3-gggmac-metalfx.md", "witcher3-lab-292030.md"]
---
# FEX-Emu on macOS: Part (2)

## Current
- "macOS route = steamac fork (libkrun on Hypervisor.framework, Valve ARM64 SteamOS guest, Steam's FEX tool swapped)" (src: knowledge/eac-on-mac-via-fex-vm.md)
- "Graphics in guest: DXVK->Venus->KosmicKrisp (29-44 fps VRChat) vs DXMT over virtio-gpu context (76-78)" (src: knowledge/eac-on-mac-via-fex-vm.md)
- "DXMT lacks D3D11 stream output (Superposition black shadows)" (src: knowledge/eac-on-mac-via-fex-vm.md)
- "Relevance: only known route to genuine EAC on Apple Silicon; NotProton/CX can't do ptrace-faithful FEX on macOS natively" (src: knowledge/eac-on-mac-via-fex-vm.md)
- athei/wine-build renamed to `athei/mach9` (Zlib; author Alexander Theissen). (src: knowledge/wine-builds-kosmickrisp.md)
- arm64-native Wine with FEX emulating only game x86_64 code as ARM64EC. (src: knowledge/wine-builds-kosmickrisp.md)
- KosmicKrisp is declared Vulkan 1.4 conformant. (src: knowledge/wine-builds-kosmickrisp.md)
- MoltenVK requires `is_portability_driver:false` in ICD json to avoid `VK_ERROR_INCOMPATIBLE_DRIVER`. (src: knowledge/wine-builds-kosmickrisp.md)
- No evidence FEX beats Rosetta for Enshrouded; performance gains attributed to MoltenVK vs KosmicKrisp differences. (src: knowledge/wine-builds-kosmickrisp.md)
- Recent FEXCore commit on macOS fixes JIT protection and memory ordering but does not address POP/SMC double‑consume bug. (src: LOCAL-INDEX.md)
- A Steam launch‑option wrapper can replace a broken Windows launcher executable (e.g., LariLauncher.exe) with the game’s main exe (bg3_dx11.exe) to bypass launcher crashes under NotProton FEX. CX_GRAPHICS_BACKEND=dxmt /path/wrapper.sh %command%`) that swaps `Launcher/LariLauncher.exe` -> `bin/bg3_dx11.exe` in argv." (src: bg3-launcher-bypass.md)
- Under NotProton FEX 41073, Baldur’s Gate 3’s LariLauncher.exe crashes after ~60 s with  and a SEH error, preventing the game exe from running. "Steam's only Windows launch entry is Launcher\LariLauncher.exe (.NET + WPF + CefSharp, v4.74.51.947). Under NotProton FEX 41073 it dies ~60 s in: runlog shows \"bgc is an invalid culture identifier\" ... then wine `err:seh:call_seh_handlers invalid frame ... not in stack limits`." (src: bg3-launcher-bypass.md)
- FEX disk cache defaults to 1 GiB and can be increased via the environment variable FEX_DISKCACHEMAXFILESIZE (e.g., set to 8 GiB)  (src: endfield-hadron-steamwine-oct29.md) (src: endfield-hadron-steamwine-oct29.md)
- On Hadron, FEX code‑generation dominates CPU usage, with the main thread spending about 92‑96 % of its time in translated x86 code  (src: endfield-hadron-steamwine-oct29.md) (src: endfield-hadron-steamwine-oct29.md)
- FEX hot SMC pages (FEX_HOT_SMC_PAGES=2) and SMC watchdog counting only identical back-to-back faults (Madeira #148) relevant to NotProton FEX SMC pattern. (src: madeira-ios-dxmt-fixes.md)
- ARM64EC ntdll fix for leaving syscall callback on exec-req return path (willfaust/wine #18) prevents anti-tamper code crash; check arm64ec-patches. (src: madeira-ios-dxmt-fixes.md)
- MetalSharp 4.0 uses FEX + Mullion for D3D12 translation on arm64. (src: oct29-winemac-surface-metalsharp.md)
- MetalSharp 4.0 (wine-11.20-87, arm64 FEX) shows zero  winemac client surface errors, only two use_window_client_surface lines, and successfully launches CEF webhelper child processes. "MetalSharp Wine 4.0 tar.xz (wine-11.20-87, arm64 FEX; https://github.com/metalsharp/MetalSharp-Wine/releases/download/v4.0/metalsharp-wine-4.0-arm64.tar.xz, 910MB): 0 \"detached already\", only 2 use_window_client_surface lines (use 1 then use 0, no detach-ignore); CEF webhelper child processes launched." (src: oct29-winemac-surface-metalsharp.md)
- MetalSharp 4.0 (FEX) wineboot prints c0000017 for mono installers and a virtual_alloc_first_teb assertion but the prefix works. (src: oct29-winemac-surface-metalsharp.md)
- Spider-Man Remastered and Need for Speed Most Wanted are reported to run well on MetalSharp (which uses FEX in version 4.0). (src: oct29-winemac-surface-metalsharp.md)
- Jedi Fallen Order UE4 fails on MetalSharp 4.0 (FEX) with CreateUnorderedAccessView E_INVALIDARG for R32_UINT UAV of R8G8B8A8_TYPELESS due to typeless cast rule differences. (src: oct29-winemac-surface-metalsharp.md)
- CX27 ARM64 preview (31 Jul 2026) uses FEX instead of Rosetta, has no D3DMetal, some launchers broken, no bottle migration, requires macOS 26.5+. (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- Wine commits 48e2d504 (winemac window.c zero-init style masks) and 6cfa941d (win32u get_visible_rect fix) are missing in winecx build. *style_mask = *ex_style_mask = 0`): MISSING, window.c:1695 still has `*style_mask = ex_style = 0;` (uninitialized *ex_style_mask). 6cfa941d (win32u window.c get_visible_rect: use full window rect if client rect extends outside visible rect): MISSING." (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- winecx opengl.c has client_surface_present on GL_FLUSH_PRESENT plus macdrv_flush_opengl_context = extra native exchange that Cyder removed (regresses BlueCG). extra native exchange" Cyder removed in a later commit (regresses BlueCG); only relevant if we ship that path." (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- CX27 FEX runner (wineserver-arm64) was running with CK3 launcher during verification. (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- A recent Darwin commit to FEXCore resolves JIT protection and memory ordering bugs. (src: LOCAL-INDEX.md)
- Steam black window fix: steamwebhelper.exe replaced by tiny shim relaunching the real one with --no-sandbox --in-process-gpu --disable-gpu; Steam needs -noverifyfiles or it restores the original; Steam's Run registry Key autostarts it each bottle start (remove from user.reg). (src: wine-build-lessons-cave-sogen-oct30.md)
- Graphics per bottle: ntdll patch reads WINEDLLPATH_PREPEND, puts DXMT / apple_gptk dirs first; D3DMetal loads libd3dshared.dylib via CX_APPLEGPTK_LIBD3DSHARED_PATH. (src: wine-build-lessons-cave-sogen-oct30.md)
- MacNdCheese PR #227 adds a signal‑frame fix to FEX‑Emu on macOS, removing Steam webhelper crashes.  (src: witcher3-gggmac-metalfx.md) (src: witcher3-gggmac-metalfx.md)
- NotProton on arm64 Wine ignores the CX_GRAPHICS_BACKEND environment variable, causing DirectX 12 games to report missing GPU support. (src: witcher3-lab-292030.md)
- The HIDE_WINE_EXPORTS launch option is blocked by NotProton's environment allowlist and never reaches the game process. (src: witcher3-lab-292030.md)

## Superseded
- (none yet)

## Sources
- Parent: [[fex]]
Related: [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[metalsharp]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
