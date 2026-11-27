# Game Mode hard-link cause, FEX 32-bit QPC=0, Mullion DXR/DLSS numbers (2026-11-17)

## Game Mode flakiness: one inode, many names (Bridgeplay #3795, closed 2026-11-15)
- Cause (measured by reporter): the per-game launcher bundle's `Contents/MacOS/wine` is a hard link to the runner loader; CrossOver ntdll also starts every process from hard links `$TMPDIR/winetemp-<inode>-*/<exe>`. One file, 28 names. `proc_pidpath()` returns whichever name was used last; gamepolicyd checks at process start, and a winetemp path has no Info.plist, so it is "not a game". Game Mode is luck.
- Same bug as NotProton #228; NotProton 1.2.6 fix = per-game APFS clone of the runner with a `wine.app` inside `lib/wine/x86_64-unix/` carrying `LSSupportsGameMode` (macOS 26+), game runs from that loader (`install_game_runner` in dylib/feats/compat_run.sh).
- Implication for the lab: a CrossOver/Preview runner (not NotProton 1.2.6) still has the flaky Game Mode; the clone-with-wine.app trick is the portable fix. Workaround: `gamepolicyctl` launch-option wrapper (needs Xcode; NotProton #156 idea). Ties to task 20261117-0800-mullion-nan-wukong-gamemode.
- src: https://github.com/raymondchins/Bridgeplay/issues/3795

## FEX / arm64 Wine: 32-bit QueryPerformanceCounter returns 0 (MetalSharp-Wine #32, open)
- i386 process on the arm64 (FEX) build: QPC stays 0 (NtQueryPerformanceCounter too); GetTickCount, QPF (10 MHz), rdtsc fine. x86_64/Rosetta build correct. Symptom: 2005 D3D9 game 70-78 fps but slow-motion world. Likely WoW64/i386 path of the call. Repro script in the issue.
- Relevance: any 32-bit game timing via QPC under FEX (FFXI lab task). Check if lab FEX path is affected.
- src: https://github.com/metalsharp/MetalSharp-Wine/issues/32

## Mullion data points
- Dying Light: The Beast (D3D12+DXR) on M5 Ultra, macOS 27.3, 1440p XeSS: ~14 fps menu, ~9 fps in-world with RT GI+shadows (~40 fps w/o RT); GPU time is one ~55 ms compute block/frame; FSR crashes the Metal compiler (#238). RT is not yet usable. src: https://github.com/dttdrv/mullion/issues/239
- PR #251: DLSS jittered-MV jitter removal for MetalFX (Overwatch 2 shake), startup/feature-level work, NVAPI loads wherever DXGI enables NVEXT; tested on Wine 11.17 x86_64. src: https://github.com/dttdrv/mullion/pull/251
- jdrly/dxmt fork (Claude-maintained, tracks 3Shain/dxmt): env `DXMT_METALFX_SPATIAL_SWAPCHAIN=1` (exact value) enables a MetalFX spatial swapchain (tested for GW2, not run on Mac in PR). src: https://github.com/jdrly/dxmt/pull/290
- Other: VRmin #20 (Half-Life: Alyx hangs on first antlion hit, Mac GPU queue stops accepting work; M5 Air, Quest 3S) https://github.com/thevermin/VRmin/issues/20 ; utmapp/mesa (Neptune D3D11/Venus for UTM Windows VMs; not applicable to Wine) https://github.com/utmapp/mesa/issues/2 ; athei/mach9 KK issues #116/#123/#131/#160; athei/mtld3d#1220 nativeDrawable.
