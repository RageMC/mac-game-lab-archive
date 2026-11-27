---
type: problem
title: Anti-cheat on Mac/Wine (EAC, BattlEye, ...)
aliases: ["anti-cheat", "anticheat", "easy anti-cheat", "battleye", "eac"]
tools: ["crossover", "dxmt", "rosetta"]
games: []
status: partial
updated: 2026-11-21
sources: ["knowledge/eac-on-mac-via-fex-vm.md", "knowledge/game-lab-preflight.md", "knowledge/satoru-packs-aoe4-rosetta-anticheat.md", "knowledge/anticheat-matrix.md", "knowledge/dxmt-cx-probes-pr221.md", "knowledge/free-repro-candidates.md", "knowledge/free-pool-steam-free-games-nov06.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "steam-lab-signals.md", "lab/1771300/SWARM.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# Anti-cheat on Mac/Wine (EAC, BattlEye, ...)

## Current
- AWACY lacks Steam ids for some games (Battlefield REDSEC passed the check); anticheat_block now falls back to name match and treats NEAC/Anti-Cheat Expert/Arkos/XIGNCODE/nProtect/Hyperion/miHoYo like EAC/BattlEye. (src: knowledge/free-pool-steam-free-games-nov06.md)
- Kernel anti-cheat does not work under Wine/CrossOver on macOS, so the lab's preflight blocks such games before launch (policy: the lab never bypasses anti-cheat). EAC in a Linux VM (libkrun, below) is a different route that runs the genuine anti-cheat, not a Wine one. (src: knowledge/game-lab-preflight.md)
- The preflight scanner detects anti-cheat by matching imported DLL names and file/folder names against a specific list including EasyAntiCheat, BattlEye, and others. (src: knowledge/game-lab-preflight.md)
- Raw byte strings containing anti-cheat identifiers are intentionally ignored by the scanner. (src: knowledge/game-lab-preflight.md)
- When an anti-cheat hit is detected, the game is immediately blocked with a "blocked-ac" verdict and never launched ("A hit gives verdict blocked-ac: it writes result-<stamp>.json with stage "blocked" and launched false, and never touches Steam, compat or launch options."). (src: knowledge/game-lab-preflight.md)
- The scanner has a limit of 400 PE files, meaning anti-cheat files in larger installations might go undetected. (src: knowledge/game-lab-preflight.md)
- Many Unreal Engine games carry EAC interface strings within `EOSSDK-Win64-Shipping.dll`. (src: knowledge/game-lab-preflight.md)
- User‑mode Valve Anti‑Cheat (VAC) is reported as supported in Wine/CrossOver on Apple Silicon (e.g., Counter‑Strike 2, Dota 2, Team Fortress 2). (src: knowledge/free-repro-candidates.md)
- Kernel-level Easy Anti-Cheat (EAC) has no Mac runtime; games requiring it are blocked or crash (Fortnite, Apex Legends, Rust, VRChat, WARDOGS, Dead by Daylight, Marvel Rivals, Rocket League, Lost Ark). (src: game-compat-patterns.md)
- Genshin Impact’s anti‑cheat mhyprot is kernel‑mode on Windows and has no functional support in macOS Wine. (src: knowledge/free-repro-candidates.md)
- Marc Ibrahim's Wine patch delivers #UD in-process (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- FEX does not have the Rosetta exception-server trap problem (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- The Rosetta exception-server trap problem applies to Rosetta-path (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- x87sidecar hooks Rosetta decoder per process (src: knowledge/satoru-packs-aoe4-rosetta-anticheat.md)
- DXMT v0.80-261 (PR #221 merged 2026-10-06) fixes UE5 `pollquery` violations when `d3d11.coherentEventCompletion = True` is set, reducing violations from 131 to 0. (src: knowledge/dxmt-cx-probes-pr221.md)
- DXMT backend requires explicit DLL override to function correctly in Wine; using `CX_GRAPHICS_BACKEND=dxmt` alone may default to DXVK. (src: knowledge/dxmt-cx-probes-pr221.md)
- DXMT v0.80 shows significant D3D11 interface/refcount issues in conformance tests, specifically QI returning `E_NOINTERFACE` where 0 is expected. (src: knowledge/dxmt-cx-probes-pr221.md)
- Halo MCC (Reach) is not confirmed broken by DXMT; a tester reported "No regressions measured in Halo MCC" on v0.80. (src: knowledge/dxmt-cx-probes-pr221.md)
- Genuine EAC on Mac via patched FEX in a libkrun guest is possible. (src: knowledge/eac-on-mac-via-fex-vm.md)
- Continued in [[anti-cheat-part-2]].
- Highball's CC0 compatibility database includes a kernel-anti-cheat blocklist as part of its per-game renderer verdicts and verified runs, with provenance on every claim. (src: inbox/SPEEDUP-VERIFIED.md)
- highball-db's prediction layer (ODbL) combines recent ProtonDB verdicts with anti-cheat knowledge to produce a macOS likelihood for ~12,500 more games. " — **prediction layer** (ODbL): recent ProtonDB verdicts × anti-cheat knowledge → a macOS likelihood for ~12,500 more games." (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-21 verified — FEX-Emu patches at https://github.com/StonkGuy/eac-arm64-emulation-poc make aarch64 emulation faithful enough to run an x86-64 EAC game under Proton. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Kernel‑level Easy Anti‑Cheat (EAC) is not supported; games that require it are blocked or crash (Fortnite, Apex Legends, Rocket League, Lost Ark). (src: knowledge/free-repro-candidates.md) - superseded 2026-11-08 by game-compat-patterns.md
- Vanguard, Ricochet, and ACE are explicitly listed alongside EAC/BE as anti-cheats that block most titles on Mac/Wine, with the clarification that this blocking is publisher policy. (src: engine-coverage-oct2026.md) - superseded 2026-11-08 by game-compat-patterns.md

## Sources
- knowledge/eac-on-mac-via-fex-vm.md
- knowledge/game-lab-preflight.md
- knowledge/satoru-packs-aoe4-rosetta-anticheat.md
- knowledge/anticheat-matrix.md
- knowledge/dxmt-cx-probes-pr221.md
- knowledge/free-repro-candidates.md
- knowledge/free-pool-steam-free-games-nov06.md
- engine-coverage-oct2026.md
- game-compat-patterns.md
- steam-lab-signals.md
- lab/1771300/SWARM.md
- inbox/SPEEDUP-VERIFIED.md
Related: [[crossover]] [[dxmt]] [[rosetta]]
