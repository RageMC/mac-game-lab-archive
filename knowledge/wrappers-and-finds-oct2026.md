# Wrappers and finds, Oct 2026 (merged from new-wrappers-oct2026 + new-finds-oct2026-r2)
- **highball-db** (CC0 + ODbL derived): per-game JSON with status (verified-local/reported-upstream/community/blocked-anticheat) and arch; anticheat.json from AreWeAntiCheatYet; per-appid API https://gethighball.com/data/steam/<appid>.json. Use to check games before trying. 
- **KosmicKrisp on pre-M5**: truwa/doom2016-launcher ships patched KK because stock KK fails vkCreateDevice on M4 (game enables depthBounds without querying). Likely same on M1 Max; KK needs macOS 26+ / Metal 4. Wine's own VC++ runtime crashes DOOM; use Microsoft's. Audio static fixed by 48 kHz in Audio MIDI Setup.
- **Arknights runtime** (LuMiSxh): WineCX 11.17 + post-0.80 DXMT; patches: audio follow default output, hardware cursor (hide cursor sprite), DXMT command-helper init + skip present stats (perf), ACE anti-cheat compat routes. Patch registry docs/patch-registry.md worth mining.
- **Skyrim SE**: WMA/xwm music not decoded by Wine -> convert to wav; FUZ voice format needs handling.
- Other: Stepover (CrossOver-source Wine, picks backend by exe bitness: 64-bit DX11/12 D3DMetal, 32-bit DX10/11 DXMT), Sili, Uncork, Positron, sevoflurane: nothing new technically.

- **Xbox/Game Pass on Mac:** Xodus (open source, reverse-engineered Xbox PC/Game Pass) claims Xbox auth and MSIXVC decryption work on Linux and Mac (Aug 2026 news, early stage). Xodus Nexus is a Linux/SteamOS launcher; no confirmed Mac build. MACxus (fladnaG86) wraps it for Mac via CrossOver or Highball + D3DMetal. Open: is there a working Mac Xodus build?
- **Metro 2033 Redux next-gen (update 23 Oct 2026):** the next-gen build runs DX11 for rendering plus a DX12 device for DLSS/FSR, joined by a DX11->DX12 bridge needing D3D11 extended resource sharing. D3DMetal lacks it, so FSR setup dereferences a null DX12 device. Fix amithm3: a dinput8.dll proxy that patches one byte. Old DX11 settings tip: tessellation off fixes walls (CX 24.0.5). Owned? unknown.
- **FH2/Azimuth on Mac:** CrossOver + D3DMetal, D3D12 layer, M1 Max ~60 fps at 1440 lines, GPU 11-13 ms (video in repo). Needs own Azimuth copy.
- **Galactic Racer (Steam 4078430):** GPTK 4 beta 3 works with a Rosetta-patched winecx 26.2 (Denuvo debug registers emulated in software, CPUID leaf 7 extension, clwb/rdpid emulated). Stock CX 26.3 and Apple Wine fail. Tested on M5.
- **Native Steam for Mac beta:** Steam's Mac app runs natively (beta channel). WovenGames (BabyJoda420, beta, FOSS) plugs Windows Steam games into the Mac Steam app via Rosetta 2. Untested.
- **PixelPort:** Wine + DXMT Windows Steam tool, claims 11,000+ titles (smartworld.it news). Untested.
- **UO Outlands:** Wine + Sikarugir + D3DMetal, M4 Pro, macOS 26.3, works.

## MACxus status (checked 2026-10-28)
- MACxus (fladnaG86, beta, 443 commits, unsigned DMG, needs CrossOver 26.x + Rosetta + MS account owning game/Game Pass; optional Highball engine for D3D12/UE). Works: TUNIC, Deep Rock Galactic, Minecraft Dungeons II, Nine Sols, Vampire Survivors, Space Marine 2 (offline), Halo (M1 glitches). Not working: Forza Horizon 6 (150-300 ms freezes every ~1.3 s, copy protection under Rosetta), Gears E-Day (DXR, M3+?), EAC games. Mostly tested on M1 Max, macOS 27.2.
- docs/DISCOVERIES.md: RAM-disk overlay instead of WINE_DLL_FILE_MAP; AF_UNIX bridged over loopback; %gs:0x68 last-error fix; ROSETTA_ADVERTISE_AVX set by default; winhttp opt 140 + libnghttp2 for PlayFab.
- Upstream Xodus (xodus-gaming/xodus): Aug 2026 coverage says no build launches a game end-to-end; no Mac-specific upstream build. Only relevant if user owns Game Pass PC titles (unknown). No install done.
- Sources: github.com/fladnaG86/MACxus, raw .../docs/DISCOVERIES.md, techspot thread, gamingonlinux 2026/08 Xodus article.
