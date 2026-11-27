# Mavrik engine + deadlock-mac (found 2026-11-20)
- camsteinberg/mavrik-engine: Wine 11.0 on CX 26.3.0 sources, 44 patches, x86_64 under Rosetta; DXMT from source (+2 patches); D3D12 via D3DMetal. Notable: Valve lsteamclient bridge (patch 0004/0005) lets games use the Mac Steam client with no Windows Steam; wined3d auto renderer OpenGL-first for D3D9/32-bit games (patch 0002, from gauthierpiarrette/highball-engine). Known: Figment black window (#1).
- Qabrix/deadlock-mac: Deadlock (Windows-only) 60fps cap on M4 Air at 1710x1068 DLSS Perf/low. DLSS works through MetalFX only if signed nvngx.dll from GPTK dmg is present. Two modes: Rosetta (smooth) vs arm64 Wine + FEX built on neutron (hitches ~15 min while FEX fills its code cache; needs Mac Steam running).
- Ideas: test wined3d OpenGL-first for 32-bit D3D9 games; DLSS-nvngx-via-GPTK path for other DLSS titles; Steam bridge as Windows-Steam-free launch. Sources in SOURCES.md.

## 2026-11-20 static check (no game run: lab/PAUSE on, user active, no Lab Screen)
- Runner crossover-27.0.0.41073-fex already ships wined3d.dll/.so, opengl32 and winemac.so (all 4 arches), so wined3d OpenGL renderer is selectable without a patch: registry HKCU\Software\Wine\Direct3D "renderer"="gl" (or WINE_D3D_CONFIG=renderer=gl) in a lab prefix. Needs a live A/B on a D3D9/32-bit game.
- Runner also ships CrossOver/lib/apple_gptk{,3}/wine/x86_64-{windows,unix}/nvngx.dll/.so: the GPTK nvngx is present, so the deadlock-mac DLSS->MetalFX path is testable with D3DMetal (D3DM_ENABLE_METALFX=1 already set); DXMT side is the open question (DXMT_ENABLE_NVEXT=1 per game).
- Not verified: any fps/bug result. Follow-up queued: tasks/20261120-1200-lab-wined3d-gl-ab.md.
