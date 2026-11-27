---
type: tool
title: Rosetta 2 (x86_64 on Apple Silicon): Part (3)
aliases: ["rosetta-part-3"]
tools: ["d3dmetal", "moltenvk", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["wine-macos-rosetta-perf-fixes-fh2.md", "witcher3-lab-292030.md", "lab/1022310/APPROACHES.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/292030/APPROACHES.md", "inbox/SWARM-SELF.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/SWARM.md", "lab/2054970/APPROACHES.md"]
---
# Rosetta 2 (x86_64 on Apple Silicon): Part (3)

## Current
- D3DMetal on Apple silicon does not support 8× MSAA; requests are clamped to 4×. (src: wine-macos-rosetta-perf-fixes-fh2.md)
- Using two GPU queues with a single fence under Rosetta can cause a cross-queue wait deadlock; a fix was added in version 0.1.7. (src: wine-macos-rosetta-perf-fixes-fh2.md)
- Rosetta-lane cxcompatdb fix is required for NotProton/FEX to work with D3DMetal on arm64 Wine. . (src: witcher3-lab-292030.md)
- Rosetta can replace FEX as the translation layer, offering faster CPU‑bound load times because it uses AOT + hardware TSO instead of JIT. (src: lab/1022310/APPROACHES.md)
- Running the game with CX_GRAPHICS_BACKEND=d3dmetal is only valid when using Rosetta as the translation layer. (src: lab/1022310/APPROACHES.md)
- Switching the CompatToolMapping to notproton-fex-rosetta-41073 moves the prefix to a Rosetta‑compatible prefix, enabling Rosetta translation. (src: lab/1022310/APPROACHES.md)
- WINEMSYNC=1 improves fps by ~28-39% on Rosetta for Crime Scene Cleaner, raising average fps to 50.8 (source: ) (src: lab/1040200/APPROACHES.md)
- The CPU translator is not the bottleneck for Crime Scene Cleaner on Rosetta; performance limits stem from sync latency (source: ) (src: lab/1040200/APPROACHES.md)
- The Rosetta prefix for Crime Scene Cleaner resides in compatdata/1040200 and is mapped to the notproton-fex-rosetta-41073 tool (source: ) (src: lab/1040200/APPROACHES.md)
- As of the 2026-11-04 source, Valve also ships a native macOS build (x86_64 under Rosetta, Source 2 Vulkan running on MoltenVK). (src: lab/1046930/APPROACHES.md)
- Rosetta lane fails to load D3DMetal because the  rpath misses, causing “Library not loaded: @rpath/libgnutls. (src: lab/292030/APPROACHES.md)
- NotProton supports both FEX and Rosetta Wine versions, recommending Rosetta as default but allowing per‑game selection to test which backend handles GPU behavior better  (src: inbox/SWARM-SELF.md) (src: inbox/SWARM-SELF.md)
- The  environment variable is required for Diablo II: Resurrected's loader which requires AVX instructions; without it the game freezes forever at ~86 MB RSS with 0% CPU before any graphics init. "ROSETTA_ADVERTISE_AVX=1 : D2R's loader requires AVX instructions. Without this env var, the game freezes forever at ~86 MB RSS with 0% CPU, before any graphics init." (src: inbox/SPEEDUP-VERIFIED.md)
- Spoofing a modern NVIDIA/AMD GPU via Wine registry (VideoMemorySize, FeatureLevel) forces D3DMetal to report a feature‑rich adapter, making the game’s AtomicInt64OnDescriptorHeapResourceSupported check succeed. (src: lab/2054970/SWARM.md)
- Upgrading D3DMetal to version ≥ 4.0b4 (or current master) adds MoltenVK residency‑set support, enabling the AtomicInt64OnDescriptorHeapResourceSupported query to return TRUE. (src: lab/2054970/SWARM.md)
- Switching the DX12 translation layer to VKD3D‑Proton (CX_GRAPHICS_BACKEND=vkd3d) bypasses D3DMetal capability reporting and exposes the full DX12 1.2 feature set, including atomic‑int‑on‑descriptor‑heap, allowing the check to succeed. (src: lab/2054970/SWARM.md)
- Profiling runs under Rosetta using notproton-mullion-rosetta-41073 show avg fps 22.0 (menu only) but are not comparable to unprofiled runs. (src: lab/2054970/APPROACHES.md)
- The Mullion lane benchmark used the fex-rosetta/d3dmetal translation path. " says fex-rosetta/d3dmetal" (src: lab/2054970/APPROACHES.md)
- Using the notproton-fex-rosetta-41073 tool with the d3dmetal backend achieved a 71.1 fps average (menu only) in a 300‑second test, marked “ok”. (src: lab/2054970/APPROACHES.md)
- The frame chain under Rosetta is  with ~16.5 ms/frame not GPU work. "The frame chain is CPU(game, Rosetta) + GPU in series. The title scene cannot show gameplay cost -> A2 is the priority." (src: lab/2054970/APPROACHES.md)
- Game's CPU frame under Rosetta shows main thread at ~77% utilization. (src: lab/2054970/APPROACHES.md)
- ROSETTA_ADVERTISE_AVX is currently enabled in the test environment but has never been A/B tested during gameplay. (src: lab/2054970/APPROACHES.md)

## Superseded
- (none yet)

## Sources
- Parent: [[rosetta]]
Related: [[d3dmetal]] [[dragons-dogma-2]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
