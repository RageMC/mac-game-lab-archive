---
type: tool
title: D3DMetal / GPTK: Part
aliases: ["d3dmetal-part"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["knowledge/d3d12-proxy-over-d3dmetal.md", "lab/2054970/SWARM.md", "knowledge/d3dmetal-shader-cache.md", "knowledge/d3dmetal-crossover.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/apple-forum-d3dmetal-bugs-2026.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/d3dmetal-on-upstream-wine.md", "knowledge/d3d12-caps-probe.md"]
---
# D3DMetal / GPTK: Part

## Current
- GPTK 4.0b3 is the current matched release, with the proxy's `apd12.dll` hash verified only for this version. (src: knowledge/d3d12-proxy-over-d3dmetal.md)
- D3DMetal 3.0/4.0 does not work for timestamp heaps because `EndQuery` and `ResolveQueryData` are non-functional. (src: knowledge/d3d12-proxy-over-d3dmetal.md)
- D3DMetal uses a 24-byte descriptor stride for CBV/SRV/UAV, which does not work with games expecting the 32-byte NVIDIA/Mullion standard. (src: knowledge/d3d12-proxy-over-d3dmetal.md)
- Spoofing via Wine Reg keys (, `FeatureLevel`) forces Wine/D3DMetal to report a feature‑rich adapter. "Spoofing a modern NVIDIA/AMD GPU forces Wine/D3DMetal to report a feature‑rich adapter, making the check succeed." (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- Dragon's Dogma 2 requires the ntdll fiber-TSD patch from dappermint/winecx-gptk PR #25 to prevent crashes. "The patch fixes that, preventing crashes that can" (src: lab/2054970/SWARM.md)
- Newer GPTK 4.0b3 builds with  enable `AtomicInt64OnDescriptorHeapResourceSupported`, allowing 64‑bit atomic operations on M1 Metal. "the capability query for `AtomicInt64OnDescriptorHeapResourceSupported` fails. Newer builds implement the missing residency‑set path, allowing the check to succeed." (src: lab/2054970/SWARM.md)
- Measured cache search: (src: knowledge/d3dmetal-shader-cache.md)
- CrossOver 26.3.0 includes D3DMetal 3.0 and supports various games; "Changelog tops at 26.3.0." (Changelog tops at 26.3.0). (src: knowledge/d3dmetal-crossover.md)
- GPTK 4 beta requires macOS 27 and is not finalized; "GTA V +66% perf with GPTK 4." (ithinkdiff headline: GTA V +66% perf with GPTK 4). (src: knowledge/d3dmetal-crossover.md)
- UE5.6 games like Satisfactory crash at startup on D3DMetal 3.0 in CrossOver 26.3; "UE5.6 games (Satisfactory) in `-dx12` crash at startup on D3DMetal 3.0 (stable 26.3)." (webmonarch/crossover-dx12-fix swap). (src: knowledge/d3dmetal-crossover.md)
- GTA V Enhanced story mode fails on stable versions but works on Preview with D3DMetal; "GTA V Enhanced story mode: stable 25/26 fail (ERR_GFX_D3D_NOD3D12); works on Preview 20260717/20260821 with D3DMetal." (GTA V Enhanced story mode). (src: knowledge/d3dmetal-crossover.md)
- Rosetta's end is approaching, pushing for native ARM64 builds; "Rosetta end is approaching (AppleInsider 07-31 headline); first native ARM64 CrossOver Preview build in testing then." (AppleInsider 07-31 headline). (src: knowledge/d3dmetal-crossover.md)
- D3DMetal 3.0 vtables are not writable: VirtualProtect(RW) fails with error 87 (INVALID_PARAMETER) on all three vtables. (src: knowledge/d3dmetal-probes-oct29.md)
- D3DMetal 4.0b3 vtables reside in a low-Wine-managed range with WRITECOPY protection. (src: knowledge/d3dmetal-probes-oct29.md)
- D3DMetal 3.0 vtables show state FREE with protection 1, meaning memory Wine doesn't track. (src: knowledge/d3dmetal-probes-oct29.md)
- D3DMetal 4 enables in-place hooks for command lists, removing the need for a private-copy workaround. (src: knowledge/d3dmetal-probes-oct29.md)
- HDR probe on CX Preview 27 (M1 Max) reports ColorSpace=0 (sRGB), 8-bit, MaxLum 100 on both d3dmetal and dxmt backends — no HDR10 via GetDesc1. (src: knowledge/d3dmetal-probes-oct29.md)
- **Oct 2026 – GPTK 4.0b2 on macOS 27.0.1 crashes when a D3D12 border‑less window is occluded** – rendering stops with a fatal error and the process stays alive; the suggested (untested) workaround is to run headless via `D3DM_NO_WINDOW=1`. (src: knowledge/apple-forum-d3dmetal-bugs-2026.md)
- **Aug 2026 – Cmd‑Tab out of fullscreen D3D11 causes a crash** because `DXGIOutput::FindClosestMatchingMode` reads an empty mode list (count 0), leading to an invalid address; work‑arounds are to stay windowed or use a DXGI proxy DLL that returns `DXGI_ERROR_NOT_FOUND`. (src: knowledge/apple-forum-d3dmetal-bugs-2026.md)
- **Jun 2024 – Call of Duty: Black Ops 4 on GPTK 2 crashes** because `IDXGISwapChain3::SetColorSpace1` and D3D11 timestamp queries are unsupported. (src: knowledge/apple-forum-d3dmetal-bugs-2026.md)
- MetalSharp Wine 4.0 (wine-11.20-87, 2026-10-28) is a native arm64 app using FEX for x86_64/i386, with Mullion (DXMT fork) as the default D3D10/11/12 backend. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- Dragon's Dogma 2 requires spoofing a supported GPU (NVIDIA RTX 3080) to bypass the  block. "Spoofing a high‑end NVIDIA card forces Wine/D3DMetal to report a feature‑rich GPU, making the check pass." (src: lab/2054970/SWARM.md)
- D3D12 vsync cap issues (capped at 60 Hz) are resolved in version 4.0, which removes the cap and achieves ~110-115 fps. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- GPTK4 b2/b3 black screen/launcher crash fixes require swapping both redist/lib/external dylibs AND the corresponding x86_64-windows DLLs together. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- Debug logging for Mullion is enabled via MULLION_TRACE_<gpu|sync|resource|memory|shader|present|pass|api|cpu>=1|heavy, writing to ~/Library/Logs/Mullion/<exe>/mullion.log. (src: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md)
- On CrossOver Preview 20261015 (M1 Max), D3D12GetInterface export availability differs by D3DMetal version; Agility SDK wrapper relevance depends on backend. (src: knowledge/d3dmetal-on-upstream-wine.md)
- D3DMetal 4.0b3 D3D12GetInterface functionality for Agility SDK interfaces is unconfirmed. (src: knowledge/d3dmetal-on-upstream-wine.md)
- On current Preview/NotProton setups, Agility SDK d3d12 wrapper is generally unnecessary; it matters mainly for stable CrossOver 26.3. (src: knowledge/d3dmetal-on-upstream-wine.md)
- The MacX upstream-Wine D3DMetal fixes do not address Dragon's Dogma 2 failure mode observed on D3DMetal 3.0. (src: knowledge/d3dmetal-on-upstream-wine.md)
- Unwinder personality routine support in builtin modules is not fixed upstream or in CrossOver Wine 9.0/10.0; no small patch exists. (src: knowledge/d3dmetal-on-upstream-wine.md)
- D3DMetal 4.0b3 (CrossOver Preview 20261015, M1 Max, macOS 27.2) fixes D3DMetal 3.0 init-abort gaps: DXGI `ALLOW_TEARING` reports 1 and `DepthBoundsTestSupported` is TRUE, resolving Decima/DS2-type tearing/depth-bounds crashes. (src: knowledge/d3d12-caps-probe.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[mullion]] [[notproton]] [[rosetta]]
