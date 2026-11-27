# Unity 6000.3 startup crash 0xc06d007e (2026-11-16)
- Symptom: Unity 6000.3 games (UNBEATABLE, How to Fish 4001890) die at kernelbase+0xd887, exception 0xc06d007e, any backend.
- Initial guess (missing FlsGetValue2 export) was WRONG. 0xc06d007e = delay-load "module not found" (0x7e ERROR_MOD_NOT_FOUND); missing function would be 0xc06d007f. The FlsGetValue2 warning is a harmless UCRT probe (appears in working runs too).
- Real cause: Unity 6000.3 delay-loads d3d12.dll at startup; Whisky 3.7.0 set d3d12=disabled under DXVK/DXMT, load fails c0000135, exception follows. With Wine's own d3d12 present Unity logs "failed to create D3D12 device (0x80004002)" and falls back to D3D11.
- Fix (Whisky 3.8.0, #285): only disable d3d12 when GPTK payload imported; else leave builtin d3d12. FlsGetValue2 now exported in Wine 11.19 (Whisky 3.10.0) - cosmetic.
- Lab rule: never set d3d12="" / disabled in DXMT/DXVK per-game overrides for Unity 6000.3 titles; use builtin (or D3DMetal). Check overlay entries for d3d12 disables.
- Src: https://github.com/frankea/Whisky/issues/258 , /257 . Also: Whisky PR #389/#391 Rockstar launcher (wined3d GL, per-exe override since GPTK replaces system32 d3d11); highball-db #69 Kunitsu-Gami needs HB_TSSHIM_ATOMIC64=1.
