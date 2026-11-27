# Witcher 3 DX12 MetalFX via GGG (2026-10-30)
Source: texcut/Good-Gameble-Games v0.14.1 (docs/GRAPHICS.md). Confirms lypiut Witcher patch bytes work on GOG 5.01 (same SHA 2df765…).
- Streamline NGX discovery fails with the stock Wine nvngx.dll placeholder (passes direct LoadLibrary only); fix = replace with D3DMetal's NGX bridge, keep original as backup, add NGX model manifest if missing. Check this in our DLSS/MetalFX recipe (tasks 20261029-0158/1500).
- Patch is applied to a COPY exe (witcher3-gggmac-metalfx.exe), original untouched; HUD must show scaling input/target to count as active.
- Perf (M3 Max, one-off): LPM on 17 FPS@1440p vs off ~35; 1344x756 58 FPS; MetalFX 1707x960->2560x1440 41 FPS. MSync, Metal3/4, presets: no clear gain. Lesson: Low Power Mode must be off when benchmarking.
- Other finds this round (already in SOURCES): pedrosimoess/wine-macos27-steam-build (CX26.3 source build fixes Steam lobbies vs Gcenx Wine 11.0), CrossMac26, MacNdCheese PR #227 (AArchX bottle on FEX-Emu, signal-frame fix removes Steam webhelper crashes).

## Recipe check vs GGG (2026-10-29)
- Our recipe (NotProton#1 / Positron notes) already swaps placeholder nvngx.dll+nvapi64.dll for D3DMetal's; add two GGG items: keep backups (.orig) and create the NGX model manifest if missing (we have no documented manifest step/location yet; read GRAPHICS.md in the GGG repo when a W3 copy exists).
- Our "Everything" bottle still has the 1,032-byte placeholders (Oct 19) = not swapped. Witcher 3 (292030) not owned (no appmanifest, no witcher3.exe in any bottle/Steam dir), so the hash 2df765… cannot be checked locally. Untested. Test when owned: swap, D3DM_ENABLE_METALFX=1, HUD shows input/target res, Low Power Mode off.
