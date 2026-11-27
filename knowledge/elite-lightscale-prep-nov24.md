# Elite Dangerous + Lightscale lab prep (2026-11-24)
Desk research only. Nothing was run, because lab/PAUSE was on and the user was active.
- Ownership, checked with game-lab.py owned():
  - Elite Dangerous is owned on Epic (legendary app_name 9c203b6ed35846e8a4a9ff1e314f6593, not installed).
  - Steam 359320 is not owned.
  - Lossless Scaling (Steam 993090) is owned and in the library.
- Correction to lightscale-elite-mac-nov21.md: AppleGamingWiki's "CrossOver Perfect 60+ (dips 38-45)" entry is for CrossOver 24.0.4 on an **M1 Ultra** at High settings (2024-07-17), not an M1 Max. It needs the `/autorun` launch option. The Parallels entry is M1 iMac, 20-30 fps. The page has no note about the planetary-generation crash. (src: https://applegamingwiki.com/wiki/Elite_Dangerous:_Odyssey)
- ED-Unofficial-Patch-Mac macos-v0.23.1 (2026-11-22) needs the bottle on **DXMT**. It ships an optional patched DXMT, ProbabilityEngineer/dxmt `elite-mac-v0.23.0` (2026-11-19), which is 5 commits on top of DXMT main:
  - partial colour write masks emulated in pixel shaders that discard ("an Apple driver loses the discard otherwise")
  - idle MetalFX temporal scalers freed
  The install edits CrossOver's lib/dxmt, so in the lab it goes into a lab runner copy only, never CrossOver Preview.app. (src: https://github.com/ProbabilityEngineer/ED-Unofficial-Patch-Mac , https://github.com/ProbabilityEngineer/dxmt/releases/tag/elite-mac-v0.23.0)
- Planetary-generation crash: no 2026 report found for CrossOver or DXMT. The CodeWeavers forum page returns 403 to fetchers, so the nov21 claim is still unverified. The same crash has been reported on Intel Arc drivers, fixed there by a driver update, which suggests a GPU/driver-sensitive path. (src: https://community.intel.com/t5/Intel-ARC-Graphics/Elite-Dangerous-crash-on-B580-with-6559-drivers/m-p/1668226)
- Lightscale v0.22 (2026-11-18, MIT, 36 stars):
  - It works on regular CrossOver 26.2 with a D3D11 game (7 Days to Die, issue #2). It expects CrossOver bottles.
  - Under CrossOver Preview it found GPTK only from v0.17 (Preview keeps it in lib/, not lib64/), and the hook still did not load under Preview at the end of issue #1.
  - This Mac has **only CrossOver Preview 20261111**; regular CrossOver.app is not installed. The lab uses NotProton runners, which Lightscale does not know about.
  - Trial path: a lab bottle in Preview, or the lab-modified Preview backup copy. Expect the hook to fail. If it does, read ~/Library/Logs/Lightscale.log, and do not install regular CrossOver without checking the licence/trial terms.
  (src: https://github.com/MaximKotliar/lightscale/issues/1 , https://github.com/MaximKotliar/lightscale/issues/2 , https://github.com/MaximKotliar/lightscale/issues/3)
- Benchmark reference for "perfect": no controlled Odyssey GPU benchmark for RTX 3060 Laptop / RX 6600 class was found. GamersNexus covers only the 2015 base game. A player guide reports a desktop 3060 Ti at 35-50 fps at 1080p in ground conflict zones on an i7-8700K, and >100 fps at 1440p on a 9800X3D. That makes Odyssey CPU/RAM-bound on foot, so compare like-for-like scenes: space, station, on-foot settlement. (src: https://www.spacejock.com.au/EliteFPS.html , https://gamersnexus.net/game-bench/1738-elite-dangerous-gpu-benchmark-4k-fps)
- Open: which backend works on M1 Max (D3DMetal vs DXMT vs elite-mac DXMT)? Does the planetary crash reproduce? Lightscale hook under Preview? An Odyssey benchmark with fixed settings for 3060 Laptop-class cards (try PCGH "Grafikkarten-Benchmarks", gamegpu.com, YouTube "RTX 3060 laptop Elite Odyssey").
