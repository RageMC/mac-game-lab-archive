# Wine on Mac: PearSilicon survey (checked 2026-11-01)

Repo: https://github.com/denizomer10/PearSilicon (MIT, active). Not installed or run here.

## What it pins
- Wine build: no version pinned. Automatic engines come from `Gcenx/macOS_Wine_builds` release feed (SHA-256 checked). Community engines resolve from a GitHub repo URL (newest release or source ZIP).
- DXMT: no version pinned. Optional per-engine overlay from `3Shain/dxmt`. Needs a Wine build exporting winemac's Metal view symbols; Gcenx release builds hide them, so the launch plan refuses DXMT instead of aborting.
- DXVK: pinned to DXVK 1.10.3 x64 from `Gcenx/DXVK-macOS`, used with MoltenVK. Mirrored into each game's prefix under `<engine>/Graphics/DXVK`.
- GPTK no longer supported. KosmicKrisp removed (arm64-only; automatic WineHQ engines are x86_64).
- Wine entries: private prefix, self-contained engine, `pear-app.json` manifest. Kernel-driver and anti-cheat games are out of scope.

## Per-game settings (CLI, docs/CLI.md)
- Keymapper: `--keys` / `--no-keys`; `keys <id> [on|off]`. Opt-in; per-app overrides global default.
- Metal HUD: `--metal-hud` / `--no-metal-hud`; `hud <id> [on|off]`.
- Pointer lock: `--pointer-lock` / `--no-pointer-lock`; `pointerlock <id> [on|off]`.
- Logging: `--log` writes `Logs/<id>.log`; `--wait`, `--background`, `--trace` (sets `PEAR_DEBUG_TOUCH=1`), `--lldb` (debug only).
- Env: `--env KEY=VALUE` (repeatable). `--env-injection` and `--sandboxed` are experimental.
- Device profile env vars: `PEAR_DEVICE_MODEL` (iPhone15,2), `PEAR_DEVICE_NAME`, `PEAR_DEVICE_IDIOM`, `PEAR_FAKE_IOS_VERSION` (16.0), `PEAR_FAKE_IOS_BUILD`, `PEAR_FAKE_DARWIN` (22.6.0). Several spoof flags are off by default.
- No dedicated per-game profile system is documented. The per-game items are graphics backend choice, private prefix, and a `g:` drive mapping of that game's `Payload/Program`.

## Compared with CX26 baseline (knowledge/crossover26-baseline.md)
Baseline: Wine 11.0 base, D3DMetal 3.0, DXMT 0.72, VKD3D 1.18. The baseline has no per-game settings section.

Per-game settings we lack (none are recorded in the baseline):
1. Keymapper toggle per game (`--keys`) and its global default.
2. Metal HUD toggle per game.
3. Pointer-lock permission per game.
4. Per-game log file and trace switch.
5. Per-game `--env` injection list.
6. Device-profile spoof values for iOS-app (Mac Catalyst) entries. Only relevant if we run iOS apps.
7. DXVK 1.10.3 overlay under MoltenVK as a per-game graphics option (we route D3D10/11 to DXMT and D3D11/12 to D3DMetal).

Gap to note: PearSilicon's DXMT requirement (Metal view symbols) differs from Gcenx release builds. Check our Wine build before enabling DXMT.

## Sources
- https://github.com/denizomer10/PearSilicon/blob/main/docs/ARCHITECTURE.md (fetched via WebFetch and raw.githubusercontent.com)
- https://github.com/denizomer10/PearSilicon/blob/main/docs/CLI.md
- https://github.com/Dino0005/Silo/releases (WebSearch hit; unrelated Wine launcher, context only: per-game Depth fix switch, DXMT reinstall note)
- Baseline: knowledge/crossover26-baseline.md

## notproton-fpslimit evaluation (2026-11-03)
- Verdict: **watch** (not use). Repo: 2 commits, 0 stars, no releases, 0 issues; claims ("eliminates micro-stutter") rest on one screenshot (Deadlock, 30 FPS on 120Hz, flat 33.75 ms on Metal HUD). No independent benchmark found.
- Code (fpslimit.m): caps frame rate by sleeping in `CAMetalLayer nextDrawable` (mach_wait_until + spin-yield, 0.75 ms margin, Bresenham remainder), then swaps `present` for `presentAfterMinimumDuration:(1/fps - 2 ms)`. Resets cadence if more than a frame behind. More a frame cap than a jitter fix.
- Build check: both slices (arm64, x86_64) compile with `-Wall -Wextra -Werror=unguarded-availability-new`, no warnings; lipo universal OK. Imports only ObjC runtime, mach and pthread symbols.
- Caveats: `presentAfterMinimumDuration` has reported early-present/long-gap glitches (Apple forums 695591, no Apple reply). `present` is swizzled on the concrete drawable class; `orig_present` is overwritten if a second drawable class appears (used only on re-entry, low risk). README one-liner pipes a remote script to bash and downloads an unpinned zip; use a local build only.
- A/B frame-time test: **not run**. Needs a stuttering owned game launched through NotProton and a verified plugin-load path; no game was launched this session. To revisit: pick a game with confirmed judder, record Metal HUD frametimes, compare before/after `NOTPROTON_FPS_LIMIT=60`.
- Sources: https://github.com/Ghostkwebb/notproton-fpslimit ; https://developer.apple.com/forums/thread/695591 ; https://developer.apple.com/forums/thread/733033 (search hit, not read in full).
