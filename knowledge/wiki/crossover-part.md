---
type: tool
title: CrossOver / CrossOver Preview: Part
aliases: ["crossover-part"]
tools: ["crossover", "d3dmetal", "dxmt", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/crossover27-32bit-audit.md", "knowledge/notproton.md", "knowledge/crossover26-baseline.md", "macos27-steam-pcblist-transport-error.md", "knowledge/upscaling-fsr4.md", "knowledge/free-repro-candidates.md", "knowledge/wine-mf-video-white-screen.md", "knowledge/d3dmetal-crossover.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/crossover27-arm64-opengl-misc.md"]
---
# CrossOver / CrossOver Preview: Part

## Current
- CrossOver 27 does not support 32-bit bottles (src: knowledge/crossover27-32bit-audit.md)
- CrossOver 27 requires macOS Sonoma or later ("macOS Sonoma+", (src: knowledge/crossover27-32bit-audit.md)
- Most 32-bit apps run fine in 64-bit bottles via WoW64 (src: knowledge/crossover27-32bit-audit.md)
- CrossOver 26 is still available for Intel and older macOS (src: knowledge/crossover27-32bit-audit.md)
- CrossOver 27 was released on 2026-06-11 (src: knowledge/crossover27-32bit-audit.md)
- The official CrossOver 27 post returned HTTP 403, but information was confirmed via search snippets and macmagazine (src: knowledge/crossover27-32bit-audit.md)
- NotProton’s current runner is based on CrossOver 27.0.0.41073‑fex (“`notproton-fex-41073` = crossover-27.0.0.41073-fex”). (src: knowledge/notproton.md)
- NotProton 1.1.8 added support for the CrossOver Preview build 20261015 (“1.1.8 added CrossOver Preview 20261015 support”). (src: knowledge/notproton.md)
- The deadlock described in issue #264 does **not** occur on CrossOver 26.3 (“works on CX 26.3”). (src: knowledge/notproton.md)
- Lara Croft and the Guardian of Light runs correctly in plain CrossOver/Preview, unlike the NotProton 1.2.2 crash (“works in plain CrossOver/Preview”). (src: knowledge/notproton.md)
- DMC3 shows a loading‑screen hang because stock CrossOver lacks required GStreamer codecs (“missing GStreamer codecs in stock CrossOver”). (src: knowledge/notproton.md)
- Setting SDL_JOYSTICK_MFI=0 via a LaunchAgent fixes double controller input in CrossOver runners (“SDL_JOYSTICK_MFI=0 via LaunchAgent fixes double controller input”). (src: knowledge/notproton.md)
- CX26 released 2026-02-10 with Wine 11.0, D3DMetal 3.0, DXMT 0.72, VKD3D 1.18, and Wine Mono 10.4.1. (src: knowledge/crossover26-baseline.md)
- CX26.3 is the current release as of 2026-07-21, fixing Diablo IV, Epic downloads on Mac, and GOG Galaxy load. (src: knowledge/crossover26-baseline.md)
- DXMT covers D3D10/11 while D3DMetal covers D3D11/12, matching the system's layer routing. (src: knowledge/crossover26-baseline.md)
- CX27 drops Intel Wine support, targeting Apple Silicon only with 64-bit bottles. (src: knowledge/crossover26-baseline.md)
- CX27 blog states Rosetta largely gone in macOS 28. (src: macos27-steam-pcblist-transport-error.md)
- The CX26 blog returns 403 to fetches, requiring the changelog page as the next check. (src: knowledge/crossover26-baseline.md)
- Latest release is `crossover-v2.2` (2026-10-26) using default model FSR 4.1.2 INT8 Lite. (src: knowledge/upscaling-fsr4.md)
- v2.2 fixes pixelization (2x2 blocks) by adding a strength slider. (src: knowledge/upscaling-fsr4.md)
- The hook mechanism patches DXMT `lib/dxmt/{x86_64,aarch64}-unix/winemetal.so` and rebuilds the FSR4 D3DMetal copy. (src: knowledge/upscaling-fsr4.md)
- v2.3 introduces FSR 4.1.2 Lossy weights which are ~10% faster than Lite. (src: knowledge/upscaling-fsr4.md)
- v2.4 adds support for CX26+ by patching the D3DMetal binary inside CrossOver.app. (src: knowledge/upscaling-fsr4.md)
- This system has only CrossOver Preview.app (old layout), so v2.4's in-app patch path is N/A and requires CX 26.3 installed. (src: knowledge/upscaling-fsr4.md)
- Path of Exile 2 is rated "Very Good" (Playable) in CrossOver 25/26 with 80fps on Ultra at M5 Max, supporting DX11, DX12, and Vulkan APIs for backend testing. (src: knowledge/free-repro-candidates.md)
- Warframe runs at 60-144fps with D3DMetal or DXVK on M2 Max in CrossOver 25-26, but suffers from severe stutters requiring optimization. (src: knowledge/free-repro-candidates.md)
- Counter-Strike 2 shows mixed results in CrossOver 25-27b (avg 2.7/5) with D3DMetal performing best (12-250fps) but suffering map-load shader stutters, while DXMT/DXVK are inconsistent. (src: knowledge/free-repro-candidates.md)
- Team Fortress 2 achieves 60-120fps with D3DMetal or DXVK in CrossOver 5 reports (4.2/5 rating), with a native Metal renderer also available. (src: knowledge/free-repro-candidates.md)
- CrossOver 26.2 fixed UE4/UE5 white/black cutscenes on macOS by un-hiding the NV12 output format on "Darwin" and setting MF_SA_D3D_AWARE / MF_SA_D3D11_AWARE to 0. (src: knowledge/wine-mf-video-white-screen.md)
- The white video issue is caused by output_plane_align being set to 15, which aligns 1920x1080 to 1088, causing the frame to not fit the game buffer and returning STATUS_BUFFER_TOO_SMALL. (src: knowledge/wine-mf-video-white-screen.md)
- CrossOver stable 26.3.0 (2026-07-21) includes fixes for "Helldivers 2", "Diablo IV", "Epic launcher downloads", and "GOG Galaxy". (src: knowledge/d3dmetal-crossover.md)
- CrossOver Preview 20261015 bundles "D3DMetal 4.0b3" and "DXMT v0.80-279-g8f06be3". (src: knowledge/d3dmetal-crossover.md)
- UE5.6 games like Satisfactory crash on D3DMetal 3.0 (stable 26.3) but work on "Preview 4.0b3 and NotProton". (src: knowledge/d3dmetal-crossover.md)
- GTA V Enhanced story mode fails on stable 25/26 but "works on Preview 20260717/20260821 with D3DMetal". (src: knowledge/d3dmetal-crossover.md)
- Rosetta support is ending as "first native ARM64 CrossOver Preview build in testing" is reported. (src: knowledge/d3dmetal-crossover.md)
- CrossOver Preview 26.3 (20261015) on M1 Max reports ColorSpace=0 (sRGB) via IDXGIOutput6::GetDesc1, but Witcher 3 DX12 forces HDR due to rewritten settings; fix requires proxying dinput8.dll to return SDR. (src: knowledge/d3dmetal-probes-oct29.md)
- D3DMetal 4.0b3 supports in-place vtable hooks as VirtualProtect succeeds, whereas D3DMetal 3.0 fails silently, requiring private vtable copies for hooks on stable CX 26.3. (src: knowledge/d3dmetal-probes-oct29.md)
- Owned DX12 games (Terraria, Necesse, tModLoader, Geometry Dash) are not affected by the HDR issue, and Enshrouded uses Vulkan. (src: knowledge/d3dmetal-probes-oct29.md)
- CrossOver 27 includes **arm64 bottles**. WineMetalGL 3.7.0 provides an ARM64X winemetalgl.dll/opengl32 forwarder for these bottles. (src: knowledge/crossover27-arm64-opengl-misc.md)
- Steam lobbies/multiplayer hang issue under Gcenx Wine 11.0 was fixed by building CrossOver 26.3 OSS Wine ("Steam lobbies/multiplayer hang under Gcenx Wine 11.0 fixed by building CrossOver 26.3 OSS Wine"). (src: knowledge/crossover27-arm64-opengl-misc.md)
- The CX27 Preview arm64 bottle path compatibility with D3DMetal/DXMT remains an open question. (src: knowledge/crossover27-arm64-opengl-misc.md)

## Superseded
- (none yet)

## Sources
- Parent: [[crossover]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[notproton]] [[rosetta]]
