---
type: tool
title: FEX-Emu on macOS: Part (5)
aliases: ["fex-part-5"]
tools: ["d3dmetal", "dxmt", "fex", "notproton"]
games: []
status: partial
updated: 2026-11-13
sources: ["knowledge/fex-wow64-darwin-low4gb-sogen.md", "knowledge/oct29-late-macgamefix-fex-pagesize.md", "knowledge/shadespire-1022310.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/wine-builds-kosmickrisp.md", "knowledge/arm64ec-macos-wine-bugs-oct2026.md", "knowledge/eac-on-mac-via-fex-vm.md", "knowledge/fex-aot-codemaps-winpad.md", "knowledge/fex-darwin-forks.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "endfield-hadron-steamwine-oct29.md", "madeira-ios-dxmt-fixes.md", "oct29-winemac-surface-metalsharp.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "wine-build-lessons-cave-sogen-oct30.md", "witcher3-gggmac-metalfx.md", "witcher3-lab-292030.md", "lab/1022310/APPROACHES.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SWARM-SELF.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/APPROACHES.md", "fex-lto-build-test-nov10.md", "lab/1771300/SWARM.md", "kcd2-eula-window-layer-nov12.md", "lab/2322010/SWARM.md"]
---
# FEX-Emu on macOS: Part (5)

## Current
- Wine fails to load the  (Bluetooth) driver on macOS, logging `00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5` (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- The  service auto‑start fails with `0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359` on macOS (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- MetalFX upscaling is ignored on ARM64 Wine, as shown by the log entry  (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- Enabling the DXMT/D3DMetal backend for DX12 games on macOS can be achieved by setting  or `d3dmetal_enabled=true` in the overlay (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- GPU vendor spoofing for macOS Wine/DXVK can use  and `dxgi.customDeviceId=2204` (RTX 3080) in `dxvk.conf` (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- FEX_CONFIG_OPT=cpu_features=+avx,+avx2 enables AVX/AVX2 translation for UE5 titles under FEX on macOS; updating RootFS to Ubuntu 22.04/24.04 provides current AVX2/AVX-512 translation libraries, reducing FEX fallback warnings and CPU instruction faults. FEX_CONFIG_OPT=cpu_features=+avx,+avx2`, update RootFS to Ubuntu 22.04/24.04 | Ensures AVX2/AVX-512 translation libraries are current for heavy CPU loads in UE5. | Fewer FEX fallback warnings in log; CPU instruction faults reduced." (src: lab/2322010/SWARM.md)
- FEX-Emu overhead may prevent matching PC GPU FPS exactly despite M1 Max raw power. (src: lab/2322010/SWARM.md)
- FEX CPU feature flags can be set via  to improve AVX2 translation in heavy CPU scenes for Windows games on macOS, reducing FEX fallback warnings and improving 1% lows. "notproton-fex-41073 may expose  for better AVX2 translation in heavy CPU scenes. Add to FEX config or launch env. Measure: fewer FEX fallback warnings in log; improved 1% lows." (src: lab/2322010/SWARM.md)
- Enabling FEX futex sync via WINEFSYNC=1 or WINEESYNC=1 and applying ntdll=n override reduces CPU overhead in multi‑threaded DX12 games on macOS Wine. (src: lab/2322010/SWARM.md)
- Updating FEX RootFS to Ubuntu 22.04/24.04 improves compatibility with notproton-fex-41073 for Windows game translation. notproton-fex-41073`." (src: lab/2322010/SWARM.md)
- FEX-Emu AVX translation reduces CPU overhead for heavy UE5 workloads on macOS. (src: lab/2322010/SWARM.md)
- Apple hardware TSO mode can be enabled via prctl(PR_SET_MEM_MODEL, PR_SET_MEM_MODEL_TSO), making x86 memory ordering cost nothing in the JIT output. (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling FEX Multiblock JIT () lets the JIT compile across basic blocks rather than one at a time, reducing translation overhead. "Enable FEX Multiblock JIT (`Multiblock: 1`) so the JIT compiles across basic blocks rather than one at a time, reducing translation overhead." (src: inbox/SPEEDUP-VERIFIED.md)
- Madeira's ARM64EC Wine build runs Wine natively on ARM64, so only the game's x86 code is translated by FEX, eliminating Wine's own translation overhead. (src: inbox/SPEEDUP-VERIFIED.md)
- In‑process profiling can be enabled with FEX_PROFILESTATS=1 and FEX_PROFILESAMPLEHZ to sample busy guest threads without ptrace, avoiding anti‑cheat detection. (src: inbox/SPEEDUP-VERIFIED.md)
- The launch option STEAM_FEX_TSOENABLED=0 disables TSO for a single game, allowing quick performance comparison without editing config files. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting FEX_NEEDSSECCOMP=1 enables Wine's seccomp syscall‑trapping filter, required for titles like THE FINALS that rely on NT syscall traps. (src: inbox/SPEEDUP-VERIFIED.md)
- FEX allows running x86 applications on ARM64 Linux devices, similar to qemu-user and box64. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Parent: [[fex]]
Related: [[d3dmetal]] [[dxmt]] [[fex]] [[notproton]]
