---
type: problem
title: Anti-cheat on Mac/Wine (EAC, BattlEye, ...) (continued: anti-cheat-part-2)
aliases: ["anti-cheat-part-2"]
tools: ["crossover", "dxmt", "notproton"]
games: []
status: partial
updated: 2026-11-13
sources: ["knowledge/eac-on-mac-via-fex-vm.md", "knowledge/game-lab-preflight.md", "knowledge/satoru-packs-aoe4-rosetta-anticheat.md", "knowledge/anticheat-matrix.md", "knowledge/dxmt-cx-probes-pr221.md", "knowledge/free-repro-candidates.md", "knowledge/free-pool-steam-free-games-nov06.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "steam-lab-signals.md", "lab/1771300/SWARM.md", "inbox/SPEEDUP-VERIFIED.md"]
---
# Anti-cheat on Mac/Wine (EAC, BattlEye, ...) (continued: anti-cheat-part-2)

## Current
- CrossOver Mac generally cannot run Windows kernel anti-cheat. CodeWeavers documents exceptions by game. Linux Proton support for EAC or BattlEye depends on a separate developer-enabled Linux runtime. (src: https://www.codeweavers.com/blog/mjohnson/2026/8/31/why-do-most-games-with-anti-cheat-not-work-with-crossover-mac)
- StonkGuy/eac-arm64-emulation-poc includes 50+ FEX patches fixing EAC issues. (src: knowledge/eac-on-mac-via-fex-vm.md)
- The macOS route uses a steamac fork with libkrun on Hypervisor.framework, requiring 8 GiB RAM for the VM. (src: knowledge/eac-on-mac-via-fex-vm.md)
- DXMT provides better graphics performance compared to DXVK in the guest environment. (src: knowledge/eac-on-mac-via-fex-vm.md)
- The method supports only EAC and carries risks such as account bans and GPU limitations on fanless M2 devices. (src: knowledge/eac-on-mac-via-fex-vm.md)
- The M1 Max trial status indicates that no EAC titles have been tested due to the need for a throwaway Steam account and potential EAC ban risks. (src: knowledge/eac-on-mac-via-fex-vm.md)
- CrossOver has no official CodeWeavers statement on EAC or BattlEye (“no CodeWeavers statement found on EAC/BattlEye”). (src: knowledge/anticheat-matrix.md)
- Linux‑supported EAC/BattlEye rely on Linux‑only runtimes that don’t exist for macOS Wine (“those do not exist for macOS Wine, so Linux Supported != Mac works”). (src: knowledge/anticheat-matrix.md)
- VAC errors appear in NotProton but run fine in CrossOver’s Steam bottle (“VAC errors under NotProton, fine in CrossOver's Steam bottle”). (src: knowledge/anticheat-matrix.md)
- Vanguard (Valorant), Ricochet (CoD MP), ACE (Delta Force), XIGNCODE3 (The Quinfall), and Denuvo Anti-Cheat (Dead by Daylight trials, ARC Raiders) block titles on Mac/Wine; CodeWeavers does not fix kernel/server anti-cheat, only the developer can. (src: game-compat-patterns.md)
- The Steam top-25 (steamcharts 2026-10-29) includes numerous anti-cheat-protected titles: CS2, PUBG, CoD, FiveM, R6S, ARC Raiders, Overwatch, Apex, Marvel Rivals, Warframe, Rust, Enshrouded, VRChat. (src: engine-coverage-oct2026.md)
- Kernel/server anti-cheat is a hard blocker; CodeWeavers does not fix it, only the developer can. Blocked titles include Valorant (Vanguard), Fortnite/Apex/Rust/VRChat/WARDOGS (EAC; no Mac EAC runtime), PUBG/Tarkov/R6 Siege/DayZ (BattlEye), CoD MP (Ricochet), Delta Force (ACE), The Quinfall (XIGNCODE3), Dead by Daylight (EAC; Denuvo AC trials from 2026-09-02), Marvel Rivals (long bans reported). (src: game-compat-patterns.md)
- ARC Raiders reportedly requires Denuvo Anti-Cheat for all players; no Mac report exists. (src: game-compat-patterns.md)
- Battlefield 6 uses EA Javelin anti-cheat which requires Secure Boot; bypasses lead to account loss. (src: game-compat-patterns.md)
- CS2 (VAC) carries ban risk on Mac/Wine. (src: game-compat-patterns.md)
- The game lab skips AreWeAntiCheatYet Broken/Denied titles and any game with EAC, BattlEye, Vanguard, or EA AC; Linux  status requires Linux-only runtimes absent on macOS. Cache refreshed weekly from https://raw.githubusercontent.com/AreWeAntiCheatYet/AreWeAntiCheatYet/HEAD/games.json. "Anti-cheat filter: lab skips AreWeAntiCheatYet Broken/Denied and anything with EAC/BattlEye/Vanguard/EA AC (Linux  needs Linux-only runtimes; see anticheat-matrix.md). Cache: lab/awacy-games.json (weekly refresh)." (src: steam-lab-signals.md)
- Disabling in‑game Easy Anti‑Cheat can be achieved by keeping the Wine prefix clean and not overriding EAC DLLs. (src: lab/1771300/SWARM.md)
- FEX_NEEDSSECCOMP=1 must be enabled for games with anti‑tamper/anti‑cheat syscall traps (e.g., THE FINALS) otherwise integrity checks fail. (src: inbox/SPEEDUP-VERIFIED.md)
- Using FEX in‑process profiling (FEX_PROFILESAMPLEHZ, etc.) avoids ptrace/perf detection by EAC and other anti‑cheat systems while providing performance metrics. . (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Anti‑cheat is not supported on macOS for Wine/Proton (“anti‑cheat not supported on macOS; macOS is not Linux”). (src: knowledge/anticheat-matrix.md)
- CrossOver 24+ includes a built‑in Easy Anti‑Cheat compatibility layer for launching EAC‑protected games. (src: lab/1771300/SWARM.md)
- (none yet)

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
Related: [[anti-cheat]] [[crossover]] [[dxmt]] [[notproton]]
