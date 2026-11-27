# People, repos and communities (updated 2026-10-28)
Who maintains what in the Mac Windows-gaming stack; check these via ~/claude-queue/WATCH.md.

## Current state
Repos (latest as of 2026-10-28):
- KhronosGroup/MoltenVK: v1.4.2 (07-24), maintenance mode; community maintained.
- nivogli/MoltenVK: `enshrouded-v19` @96793f1d (author of Enshrouded perf patches and #2841 numbers; M5 Pro).
- allquixotic: forks allquixotic/MoltenVK (`enshrouded-v19-audited`, commit 90d09291a422), allquixotic/mesa (`enshrouded-kk-investigation`), allquixotic/mach9 (`enshrouded-kk-integration`); KosmicKrisp/HDR testing.
- athei/mach9 (was athei/wine-build; Alexander Theissen): arm64 Wine + FEX + KosmicKrisp; release arm64-11.20-4.
- aitor-lunarg (LunarG): KosmicKrisp synchronization rework; asked for capture on #2841.
- 3Shain/dxmt: DXMT; maintainer 3Shain also hosts wine v8.16-3shain SDK. v0.80 latest (04-23).
- NotProtonNot/NotProton: v1.2.2 (10-27).
- UzenUPoZiTiV4ik/fsr4-native-macos: v2.2 (10-26).
- djnunocunhadev/enshrouded-mac-perfmod: v1.0.1 (10-23); issues #1, #2.
- MathiasKowoll/MacGameFix: v1.5.8, process-features.json (28 titles), contributor commits 10-26; MacGameVideoFix archived predecessor; webmonarch/crossover-dx12-fix (D3DMetal swap for CX 26).
- codeWonderland/neutron (d3dprobe tools), SergioB/d2r-macos-wine-fix (D2R vkd3d patches, patch 0002), Gcenx/game-porting-toolkit (GPTK builds), etang-cw (residency set change in #2873 PR).
- CodeWeavers staff blogs: mjohnson, jschmid; forum compat pages (403 to fetchers).
Communities/databases: MacGamingDB (macgamingdb.app), AppleGamingWiki, CodeWeavers compat DB/forum, GamingOnLinux, Phoronix, Steam discussions. r/macgaming and ProtonDB searches yielded nothing useful.

## Known bugs and fixes
- See per-topic files: moltenvk.md, dxmt.md, notproton.md, upscaling-fsr4.md.

## Local setup
- Registries: ~/claude-queue/SOURCES.md (URL registry), WATCH.md (16 recheck items), PROJECTS.md (user goals), knowledge/_sources-extracted.txt (all URLs seen).
- GitHub API via web fetch; `gh` not installed; API rate-limited once (10-28).

## Open questions
- Who else ports Mac-specific patches (new forks, people)? Research goal = discover new repos/people/communities, not recheck.
- Mach9 issue tracker not read; no Discord/Reddit communities found yet.

## Key links
https://github.com/KhronosGroup/MoltenVK upstream MoltenVK
https://github.com/nivogli/MoltenVK Enshrouded fork
https://github.com/allquixotic/MoltenVK allquixotic fork
https://github.com/athei/mach9 arm64 Wine+FEX
https://github.com/3Shain/dxmt DXMT
https://github.com/NotProtonNot/NotProton NotProton
https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos FSR4 native
https://github.com/djnunocunhadev/enshrouded-mac-perfmod perf mod
https://github.com/MathiasKowoll/MacGameFix MacGameFix
https://github.com/webmonarch/crossover-dx12-fix DX12 fix
https://github.com/SergioB/d2r-macos-wine-fix D2R patches
https://github.com/Gcenx/game-porting-toolkit GPTK builds (URL from /releases)
https://macgamingdb.app MacGamingDB
https://www.applegamingwiki.com/wiki/CrossOver AppleGamingWiki

## Wrapper ecosystem sweep (2026-10-28; READMEs only, issues unread: GitHub API rate-limited, no gh)
- JellyBean47/wyn: Whisky-derived, per-game profiles (`wyn play <profile>`, -dxmt variants), catalog wyn-dev.com flags verified/guessed. DXMT default, D3DMetal needs source build `./install.sh --with-d3dmetal --accept-gptk-licence`. Verify layer via log "Chosen D3D11 Adapter"; vendor IDs D3DMetal 0x1002, DXMT 0x106b, DXVK 0x10de. `scripts/doctor.sh` is a diagnostic idea for NotProton setup.
- Alien4042x/WineForge: Wine 11.20 tree; Steam bridge `WINEFORGE_STEAM_BRIDGE=1` (from NotProton); `GRAPHICS_BACKEND=d3dmetal|dxmt`, `WINEWFUSYNC=1`, `D3DMETAL_UPSCALER_PROFILE=amd|nvidia`, `D3DM_ENABLE_METALFX=1`, `DXMT_ENABLE_NVEXT=1`, `D3DM_VENDOR_ID/DEVICE_ID`. DLL overrides: AMD D3DMetal `atidxx64,amdxc64,amd_fidelityfx_upscaler_dx12,amd_fidelityfx_framegeneration_dx12=n,b` + dxgi,d3d10,d3d10core,d3d11,d3d12=n,b; NVIDIA adds `nvapi,nvapi64,nvngx=b`; DXMT `dxgi,d3d10,d3d10core,d3d11,d3d12,winemetal=b`. Validated launchers: Steam, Epic, EA, Rockstar (RDR2), Battle.net (D2R, D4), Ubisoft. Candidate for FSR/upscaler-spoofing comparison vs fsr4-native-macos.
- gxgl/Kegworks: Sikarugir fork; backend toggles only (WineD3D, VKD3D, D3DMetal, DXMT, DXVK); no recipes.
- devcheckra1n/dram: CLI; DXVK 3.x "No adapters found", 1.10.3 black screen on Apple Silicon. Recipes: FFIX Memoria `Backend=0` in [Audio] or `WINEDLLOVERRIDES=xaudio2_9=n,b`; Steam client `-cef-in-process-gpu` for black store pages; `winetricks d3dx9 corefonts dotnet48`.
- notpop/steam-on-m1-wine: DXMT fork (notpop/dxmt@debug/present-path-tracing, ~150 lines, fixes _CreateMetalViewFromHWND under Wine 11) for Steam UI; Unity launch opts `-force-d3d11-no-singlethreaded -screen-fullscreen 0`.
- frankea/Whisky: Wine 11.0, DXMT default, `GameDB.json` 80+ per-game configs (TODO read), Controller Compatibility Mode (SDL env vars), brew tap `frankea/whisky/whisky`.
- Lacks in NotProton/CX setup (ideas): per-game verified/guessed profile catalog, doctor script, log-based layer verification, WFUSync, GameDB.json import. Next: read frankea GameDB.json and wyn/WineForge issues once rate limit clears.

## GitHub breadth sweep 2 (2026-10-28; terms d3dmetal, gptk, metalfx, rosetta+game, wine+arm64ec+macos, moltenvk; READMEs only)
- metalsharp (org): MetalSharp-Wine (Wine 11.20 arm64 app + FEX ARM64EC/WoW64, signed .app, macOS 15+, i386 needs 26.4+) and VKD3D-Proton-MacOS (custom MoltenVK, SM6.8, optional RT via MVK_CONFIG_ENABLE_EXPERIMENTAL_RAY_TRACING=1; x86_64 and arm64+FEX packages). Relevant to MoltenVK/Enshrouded track: second custom-MoltenVK D3D12 path.
- McKack/overpass-runtime + overpass-wine: DXMT main with D3D12/NVAPI/NGX (DLSS->MetalFX) enabled, D3D9 via athei/mtld3d; no GPTK. D3D12 FL12_0 on macOS 26.4+.
- DLSS->MetalFX shims: DuolaD/MetalStream (Streamline replacement, via GPTK nvngx), AndrewTriesToCode/bg3mfx (BG3 frame-gen/upscale), klotzbrocken/MacShade (ReShade native).
- Wine builds: dappermint/winecx(-gptk) (CX 26.3 diff on Wine 11.19, M5-tested D3D12 FL12_2), playarchway/archway-wine (Wine 11.20 + D3DMetal macdrv_functions table, GS-base fix), Irz-Z/wine-macos-native + citi94/wine-macos-arm64 (native arm64 Wine, no x18 TEB), fourlexboehm/neutron (Steam compat tool, DXMT, FEX), koels-net/mcsoda (Rosetta Wine + msync; documents MAP_JIT/RWX EACCES blocker for ARM64EC on macOS 27).
- Many apps are AI-assisted (neutron, bg3mfx): verify claims by running. Console ports (Bloodborne, NFS recomps) are off-goal.
- Repo search with pushed:>2026-10-01&sort=updated works unauthenticated; "moltenvk+fork" gives mostly noise, plain "moltenvk" better.
