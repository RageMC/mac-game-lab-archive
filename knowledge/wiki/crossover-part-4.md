---
type: tool
title: CrossOver / CrossOver Preview: Part (4)
aliases: ["crossover-part-4"]
tools: ["crossover", "dxmt", "moltenvk", "mullion", "notproton"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["mods-on-mac.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "fex-lto-build-test-nov10.md"]
---
# CrossOver / CrossOver Preview: Part (4)

## Current
- Vortex 1.16.7 runs in a CrossOver 26.0 Win10 bottle on macOS 26.3 Apple Silicon (src: mods-on-mac.md)
- Vortex requires VC++ redistributables and .NET Desktop Runtime installed in the bottle (src: mods-on-mac.md)
- CrossOver updates regenerate the app’s Info.plist, so custom nxm handler registrations must be re‑applied (src: mods-on-mac.md)
- CrossOver 25 lists Dragon’s Dogma 2 as supported on Apple Silicon; no macOS fps numbers found. (src: lab/2054970/APPROACHES.md)
- An auto‑sweep test of DXMT_METALFX=1 and DXMT_SHADER_CACHE=1 was queued on 2026‑11‑09. (src: lab/2054970/APPROACHES.md)
- The Mullion fix rewrites  (ExecuteIndirect) so the indirect resolver writes lock‑pipeline parts directly into the indirect command buffer. "the indirect resolver writes a lock pipeline's parts straight into the indirect command buffer" (src: lab/2054970/APPROACHES.md)
- To revert the Mullion patch, copy Windows DLLs back into the CrossOver path after backup. . (src: lab/2054970/APPROACHES.md)
- CrossOver has a  toggle when creating a new bottle that enables a pre‑configured MoltenVK+DXVK DX12 implementation "Create new CrossOver bottle, enable  toggle, install Steam+DD2 inside. CrossOver's pre-configured MoltenVK+DXVK DX12 implementation may satisfy caps out-of-the-box." (src: lab/2054970/SWARM.md)
- CrossOver provides a DirectX 12 bottle option with a pre-configured MoltenVK+DXVK DX12 implementation (src: lab/2054970/SWARM.md)
- CrossOver runner 27.0.0.41073 includes a prebuilt FEX binary (src: fex-lto-build-test-nov10.md)
- NotProton 1.2.1 ships only prebuilt FEX binaries, no source tree (src: fex-lto-build-test-nov10.md)

## Superseded
- (none yet)

## Sources
- Parent: [[crossover]]
Related: [[crossover]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]] [[mullion]] [[notproton]]
