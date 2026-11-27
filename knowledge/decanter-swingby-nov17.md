# Decanter + Swingby Wine (2026-11-17)
- Decanter (github.com/ricardothesillyllama/Decanter, GPL-3, 1295 CI checks): per-game runtime/renderer chooser. Rules worth borrowing: D3DMetal has no ID3D11Multithread → games playing video need WineD3D; Unity 6 (il2cpp load failure) only runs on DXMT; DXVK 2.x/3.x need Vulkan 1.3 features MoltenVK lacks so DXVK 1.10.3 is the default Vulkan choice; black/garbled 3D → try DXVK 1.10.3 then WineD3D.
- Swingby Wine (github.com/tsukasa-art/swingby-wine): Wine 10.0 + Rosetta-aware wow64cpu and ntdll executable-memory patches (conceptually ported from Sikarugir), winemac.drv/win32u/DirectDraw changes; sibling swingby-dxvk (2.4.1+MoltenVK patches). Relevant to our 32-bit Rosetta x87 work (ffxi notes). Source only; check SWINGBY_PATCHES.md for ntdll exec-memory diff.
- Jimmuji guide: Sikarugir template 1.0.27, engine WS12WineSikarugir11.0_1, D3DMetal works on macOS 26.5.1.
Open: diff swingby ntdll exec-memory patch vs our Wine for 32-bit crashes.

- 2026-11-17: swingby wow64cpu patch = already in our CX27 wow64cpu (objdump verified); delay-IAT ntdll patch absent (low priority); see [swingby-patches-decanter-rules-nov17.md](swingby-patches-decanter-rules-nov17.md)
