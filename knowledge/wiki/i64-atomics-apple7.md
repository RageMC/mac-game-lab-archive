---
type: problem
title: 64-bit atomics on Apple7 (M1) GPUs
aliases: ["i64 atomic", "int64 atomic", "64-bit atomic", "atomic_ulong", "apple7"]
tools: ["d3dmetal", "dxmt", "mullion"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-17
sources: ["knowledge/m1-apple7-metal-pitfalls.md", "knowledge/m1-apple7-dxmt-d3dmetal-check.md", "knowledge/dragons-dogma-2-2054970.md"]
---
# 64-bit atomics on Apple7 (M1) GPUs

## Current
- Mullion emulates 64‑bit atomics on Apple7 GPUs and reports the capability as supported. (src: knowledge/dragons-dogma-2-2054970.md)
- Apple7 (M1) GPUs lack native 64‑bit atomic support. (src: knowledge/dragons-dogma-2-2054970.md)
- Dragon's Dogma 2 requires the OPTIONS11 capability `AtomicInt64OnDescriptorHeapResourceSupported`. (src: knowledge/dragons-dogma-2-2054970.md)
- Spoofing the capability to TRUE without Mullion’s emulation lets the check pass but causes the game to abort. (src: knowledge/dragons-dogma-2-2054970.md)
- The abort manifests as a UD2 illegal‑instruction exception (c000001d) after the capability check. (src: knowledge/dragons-dogma-2-2054970.md)
- 64-bit atomics do not work on Apple7 ("none on Apple7 (compile error "Unsupported i64 atomic")"). (src: knowledge/m1-apple7-metal-pitfalls.md)
- 64-bit atomics are partially supported on Apple8. (src: knowledge/m1-apple7-metal-pitfalls.md)
- Emulation of 64-bit atomics via locks is possible, but the compiler can crash on joined 32-bit loads. (src: knowledge/m1-apple7-metal-pitfalls.md)
- The lack of 64-bit atomics support matters for D3D12 SM6.6 64-bit atomics. (src: knowledge/m1-apple7-metal-pitfalls.md)
- The issue is related to Nanite-like UE5 paths. (src: knowledge/m1-apple7-metal-pitfalls.md)
- A fix for the Wine foreign-thread hang is to check the TEB in segv/trap/fpe handlers and restore the default action. (src: knowledge/m1-apple7-metal-pitfalls.md)
- 64‑bit atomics are unsupported on Apple7 GPUs: **“AGXMetalG13X: Unsupported i64 atomic operation for given target.”** (src: knowledge/m1-apple7-dxmt-d3dmetal-check.md)
- On this M1 Max the device query reports family apple7 only (it is an Apple7 GPU; this is not a statement about what Apple8 hardware supports, so it does not contradict the Apple8 line above): **“supportsFamily apple7 true, apple8/9 false.”** (src: knowledge/m1-apple7-dxmt-d3dmetal-check.md)
- DXMT forwards 64‑bit atomic RMW unchanged, so a SM6.6 64‑bit atomic min/max would trigger the same error on Apple7: **“DXIL AtomicRMW is passed through unchanged (dxil_converter_base.cpp ~580, EmitAtomicRMW) -> a 64-bit atomic min/max in SM6.6 DXIL would hit the same compiler error on Apple7.”** (src: knowledge/m1-apple7-dxmt-d3dmetal-check.md)
- D3D12 reports Int64ShaderOps as TRUE even though the operation fails: **“Int64ShaderOps=TRUE is reported though.”** (src: knowledge/m1-apple7-dxmt-d3dmetal-check.md)
- D3D12 caps HighestShaderModel at 6.0, so SM6.6 titles are not expected to use 64‑bit atomics yet: **“D3D12 CheckFeatureSupport caps HighestShaderModel at 6.0 (d3d12_device.cpp:277) so SM6.6 titles are not expected to take this path yet.”** (src: knowledge/m1-apple7-dxmt-d3dmetal-check.md)
- Native 64-bit atomic min/max in Metal needs Apple8 (A15/M2) or newer; community tests list M1 Max as unsupported and M2 Max as supported, so on M1 the only route is emulation (Mullion). (src: https://github.com/philipturner/ue5-nanite-macos/blob/main/AtomicsWorkaround)

## Superseded
- (none yet)

## Sources
- knowledge/m1-apple7-metal-pitfalls.md
- knowledge/m1-apple7-dxmt-d3dmetal-check.md
- knowledge/dragons-dogma-2-2054970.md
Related: [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[mullion]]
