# Late 2026-10-29 repo finds
- **Metro 2033/LL Redux next-gen crash on D3DMetal** (null deref ~RVA 0x831E55): game runs DLSS/FSR on a separate D3D12 device via DX11->DX12 bridge needing D3D11 shared resources; D3DMetal lacks it, game marks DLSS off but still runs FSR setup. Fix: dinput8.dll proxy patches `80 3D`->`83 3D` (cmp byte->dword) at RVA 0x831E1F in memory (SteamStub encrypts exe). Generic lesson: D3DMetal lacks extended resource sharing; check games with FSR/DLSS-on-DX12 bridges. Source: amithm3/metro2033-redux-nextgen-crossover-fix.
- **utmapp/d3dmetal-native** reimplements GFXT host and cross-process shared textures/fences/keyed mutex itself because D3DMetal stubs them: reference for what D3DMetal is missing under Wine.
- **Rocket League + EAC online** works on M5 Pro via StonkGuy steamac (libkrun VM + patched FEX + Proton + DXMT), Linux EAC mode enabled by Psyonix; ban risk, use alt.
- **CS2 macgameport**: Wine 11+DXMT 10 patches; alt-tab freeze fixed by stock wine 11.16; Rosetta end in macOS 28 -> arm64 plan docs/plans/arm64-migration.md.
- Skyrim: WMA/xwm audio not decodable in Wine; convert to wav (pattern for other Bethesda/WMA games).
