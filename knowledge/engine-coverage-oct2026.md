# Engine/API/anti-cheat coverage (2026-10-29)
Canonical table: ~/src/GAME-COMPAT.md "Coverage by engine/API/anti-cheat" (16 groups, ~40 titles from steamcharts top-25 + popular broken). Not tested locally.
- Top layer bugs by games blocked: (1) D3DMetal 3.0 vs 4 / missing D3D12 caps; (2) DXMT D3D11 query order #230/PR#251 (+#246 #228 #229 #141); (3) winemac cursor-warp discard + gs:0x20 fiber slot. Anti-cheat (EAC/BE/Vanguard/Ricochet/ACE) blocks most titles but is publisher policy.
- Tasks queued: 20261029-1300-d3dmetal4-caps-matrix, -1310-dxmt-ue-dx11-realgame-validate, -1320-winemac-warp-fiber-cx27.
- Evidence gaps: Unity 6 ID3D11Fence need is one itch.io report (https://itch.io/post/15344879); no confirmed UE5 DX12 crash regression statement.
- Steam top-25 (steamcharts 2026-10-29): CS2 468k, Dota 2, PUBG, CoD, FiveM, Cyberpunk, WARDOGS, TF2, R6S, ARC Raiders, Valheim, Overwatch, DbD, Apex, Marvel Rivals, StS2, Warframe, Rust, Enshrouded, VRChat, Geometry Dash, Project Zomboid.
