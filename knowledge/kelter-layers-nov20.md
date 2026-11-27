# Kelter layer versions and checksums vs the lab (2026-11-20)

Source repo: https://github.com/blankfourdigits/Kelter (GPL-3.0, 2 stars, last push 2026-11-16).
Release: https://github.com/blankfourdigits/Kelter/releases/tag/v0.1.0 (Kelter-0.1.0.zip).
Config read (not run): Resources/runtimes.json, schemaVersion 15, fetched via `gh api repos/blankfourdigits/Kelter/contents/Resources/runtimes.json` on 2026-11-20.
Nothing from Kelter was installed or executed. Its Wine/Steam/winetricks downloads are not used by the lab.

## Kelter's config (runtimes.json)
| Layer | Version | Upstream URL | sha256 (config) | sha256 (GitHub asset digest, verified) |
|---|---|---|---|---|
| Wine Staging (Gcenx build) | 11.21 | https://github.com/Gcenx/macOS_Wine_builds/releases/download/11.21/wine-staging-11.21-osx64.tar.xz | d7bcd5abf4df27aae397a7898aef074fea4a2e0b51e0a55aa9659517bbf9d452 | same (sha256:d7bcd5ab...) |
| Kelter wine patches | v2 (wine 11.21) | https://github.com/blankfourdigits/Kelter/releases/download/wine-files-11.21-2/kelter-wine-files-11.21-2.tar.xz | 1dccca8809f9c6493fa4ee3f797c9675330a3a807a2d329c9615007eb9ac115c | same (sha256:1dccca88...) |
| DXMT | 0.80 | https://github.com/3Shain/dxmt/releases/download/v0.80/dxmt-v0.80-builtin.tar.gz | 8f260e36b5739e68f3bad613381441385c4dc7b85b78ba8de653d5a6a264529d | same (sha256:8f260e36...) |
| D3DMetal (Game Porting Toolkit) | 3.0 (Game-Porting-Toolkit-3.0-3) | https://github.com/Gcenx/game-porting-toolkit/releases/download/Game-Porting-Toolkit-3.0-3/game-porting-toolkit-3.0-3.tar.xz | d377683937340f914823dbb2e1252b329cbf834ff58907d0293db8cebf0e392e | same (sha256:d3776839...) |
| winetricks | 20260125 | https://raw.githubusercontent.com/Winetricks/winetricks/20260125/src/winetricks | 431f82fc74000e6c864409f1d8fb495d696c03928808e3e8acffc45179312a7b | not checked |

- D3DMetal is paused in Kelter: "Steam stürzt mit D3DMetal unter Wine 11 ab" (Steam crashes under Wine 11 with D3DMetal; Apple's dxgi.dll starts a thread in steam.exe that crashes macOS). Kelter's own note, not verified by the lab.
- KosmicKrisp: not present in Kelter (no config entry, no mention in the repo file list).
- Kelter releases are 0.1.0 (2026-11-16, assets Kelter-0.1.0.zip + .sha256) and wine-files-11.21-2 (2026-11-16).

## Lab's current builds
- DXMT: lab uses 0.80 (same version as Kelter), but the installed files are the lab's Mullion build, not stock 0.80. Installed at notproton/runners/crossover-27.0.0.41073-mullion/CrossOver/lib/dxmt. File sha256 prefixes (first 16 hex): x86_64-unix/winemetal.so ad55b2bc84fb704b (29011992 bytes), aarch64-unix/winemetal.so 9411114c7ec4460a, x86_64-windows/d3d11.dll 2639e3e7b28d4dec, d3d12core.dll 2daaca5f835babc8, dxgi.dll ae28ede1a58f129e, d3d10core.dll 5da51253a18c84e1. Upstream 0.80 tarball sha256 is in the table above; the lab's extracted files cannot be compared to it byte-for-byte because they are patched.
- D3DMetal: lab runs GPTK 4.0 beta 3 (BuildVersion 1, D3DMetal sha a64950e8...), per knowledge/notproton-overlay.json. Apple re-released beta 3 as BuildVersion 2 (sha b16aab78..., not fetched, needs the user's Apple download). Kelter's 3.0-3 is a different, older line (GPTK 3.0). So lab is ahead of Kelter on D3DMetal.
- KosmicKrisp: Homebrew mesa 26.3.0. libvulkan_kosmickrisp.dylib at /opt/homebrew/Cellar/mesa/26.3.0/lib, sha256 824687fba63f2d40c704b85b41c338330647511515bdc76fe2d209b6f0f6db87. ICD manifest kosmickrisp_mesa_icd.aarch64.json. Kelter has no KosmicKrisp build to compare.
- Wine: lab's CrossOver 27.0.0.41073 runners (fex, mullion) vs Kelter's Gcenx Wine Staging 11.21. Different base; not compared file by file.

## Verdict
- DXMT: same release number (0.80); lab's files are patched (Mullion), so Kelter's build is not a drop-in for lab.
- D3DMetal: Kelter is behind (3.0-3 vs lab's 4.0 beta 3); Kelter's own note says it crashes Steam under Wine 11.
- KosmicKrisp: nothing to learn from Kelter.
- Nothing in Kelter changes lab work. No overlay change needed.

## Recheck
Due after 2026-11-27, for release changes only: new Kelter release or new runtimes.json schemaVersion, or DXMT/Game-Porting-Toolkit release changes.

Sources:
- https://github.com/blankfourdigits/Kelter
- https://github.com/blankfourdigits/Kelter/releases/tag/v0.1.0
- https://github.com/blankfourdigits/Kelter/releases/tag/wine-files-11.21-2
- https://github.com/3Shain/dxmt/releases/tag/v0.80
- https://github.com/Gcenx/game-porting-toolkit/releases/tag/Game-Porting-Toolkit-3.0-3
- https://github.com/Gcenx/macOS_Wine_builds/releases/tag/11.21
