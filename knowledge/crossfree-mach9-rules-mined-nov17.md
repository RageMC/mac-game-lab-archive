# crossfree + mach9 per-game rules mined (2026-11-17, read-only, no game launched)
Sources: https://github.com/athei/mach9 (compatdb/core/src/builtin.rs, docs/internals.md, README.md), https://github.com/LitHaxor/crossfree (crates/launcher/src/profile.rs). Extends knowledge/crossfree-mach9-launcher-nov17.md.

## What the repos actually contain
- crossfree has NO shipped per-game table: profile.rs is only the schema (exe | steam:<appid>, d3d9 mtld3d|wined3d, dxgi dxmt|wined3d, env, arguments) and a unit test. Rise of Nations d3d9=wined3d + FEX_HARDWARE_TSO=0 is a test fixture, not evidence the game needs it.
- mach9's built-in table (builtin.rs) is small. Global defaults: dxgi=dxmt, d3d9=mtld3d, dpi_aware, gcmouse (raw-input mouse from GCMouse), FEX_X87REDUCEDPRECISION=1, opengl=egl (Zink/KosmicKrisp), force_nx (NX kept on in all 32-bit processes; avoids FEX retranslation on W^X changes), mshtml= (no Gecko prompt), rundll32 mscoree off (no Mono prompt).
- Per-game: GTAIV.exe `-availablevidmem 2048.0`; NostaleClientX.exe and AoK HD.exe dpi_aware=false; WoW.exe (1.12.1/3.3.5a) large_address_aware=true; steam:220 and steam:440 `-noassert` (Source ~CThread race, ValveSoftware/source-1-games#7391); steamwebhelper.exe dxgi=dxmt + `--in-process-gpu` + MTL_HUD_ENABLED=0; Rockstar launcher/Social Club helper dxgi=wined3d.
- FEX_HARDWARE_TSO is NOT stock FEX: it is athei/FEX (default on = hardware TSO via thread_set_x86_64_compat, needs entitlement on the loader app). 0 = software-emulated ordering. Stock FEX equivalent is FEX_TSOENABLED. FEX reads options from the Windows env block, so a per-exe env entry works.

## Compare to lab
- Lab NotProton lane = Rosetta (D3DMetal) or stock FEX; wiki says FEX_TSOENABLED/X87 apply only to the FEX build. FEX_HARDWARE_TSO does nothing on our runners (no athei FEX). No lab game uses mach9-style per-exe env yet.
- Lab per-game failures that are 64-bit (DD2 done, GoWR 2322010, Satisfactory 526870): X87/force_nx/LAA rules do not apply (64-bit). Nothing in mach9's table targets them.

## Rules worth testing (all UNVERIFIED; queue as one stacked test per RULES, bisect if worse)
1. FEX lane, 32-bit games only: FEX_X87REDUCEDPRECISION=1 (mach9 default; lab saw it help Mirror's Edge with mtld3d). Overlay: per-game env on fex runner; Everything bottle: bottle-env only for 32-bit titles, else runner-only.
2. FEX lane: FEX_TSOENABLED=0 (stock analogue of HARDWARE_TSO=0) as an A/B for CPU-heavy titles; expect crashes/races for lock-free code, so per-game only.
3. 32-bit games crashing on launchers/configurators (ATL thunks) or with slow retranslation: force_nx analogue = NX/exec-permission behaviour; no lab equivalent knob found, check ntdll patch in athei Wine (not portable to CrossOver).
4. 32-bit memory-hungry old games: set LargeAddressAware via patched exe flag is binary modification: skip (rule: fix the layer, not the binary); use Wine's WINE_LARGE_ADDRESS_AWARE-style layer only if CrossOver has it.
5. Source-1 games (HL2 220, TF2 440): `-noassert` launch arg avoids quit assert dialog. Cheap, safe, Steam LaunchOptions.
6. GTA IV: `-availablevidmem 2048.0`. Only if GTA IV ever enters the lab.
7. Launcher/browser helpers (Steam/Rockstar/EA CEF): `--in-process-gpu` plus MTL_HUD_ENABLED=0 (already in our Vortex Electron flags; reuse for CEF launchers).
8. dpi_aware=false for fixed-UI old games on retina (AoE2 HD, NosTale): Wine reg key per-exe (AppCompatFlags HIGHDPIAWARE), applicable in CrossOver/Preview bottles.
9. mtld3d (D3D9->Metal) vs wined3d choice per game is the biggest lever for D3D9 titles; relevant only to a D3D9 lab game (none active).

## Not worth testing
FEX_HARDWARE_TSO (athei-FEX only); opengl=egl (Zink/KK on macOS 26 only); gcmouse (winemac patch, not in our runners).
