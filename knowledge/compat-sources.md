# Compat sources (imported 2026-11-03)

Machine-readable output: `lab/compat-db.json` (built by `tools/compat-import.py`, read by `tools/game-lab.py`).
Shallow clones (data only, scripts never run): `~/src/compat-sources/<repo>`. Check `compat-db.json` `sources` for commits.

## Sources and what was taken

| source (trust rank) | repo @ commit | used | entries |
|---|---|---|---|
| highball | gauthierpiarrette/highball-db @ 84c4e32 | `recipes/games/*.json` (44 recipes): `renderer`, `environment` and `dlloverride` steps; other step types kept as "unapplied" notes. Title→appid via `db/derived/derived.json` | 35 (9 unmapped) |
| bridgeplay | raymondchins/Bridgeplay @ 7fbe905 | `compat/games.json` (47 appids): `backend`, status, notes | 47 |
| metalsharp | metalsharp/MetalSharp @ a8d2772 | `configs/mtsp-rules.toml` `[overrides.<appid>].pipeline` → backend (dxmt/dxmt_32/d3d9→dxmt, d3dmetal, vkd3d; fna_*/wine_bare → none) | 717 |
| metalsharp-fex | same | `configs/mtsp-rules-fex.toml` (generated from the regular file by its own tool; dxvk for d3d9) | 718 |
| macgamefix | MathiasKowoll/MacGameFix @ 550a5c2 | `process-features.json` (31 exe-keyed, title→appid) + 3 README launch settings (Nioh, Nioh 2, God of War) | 20 |
| whisky | frankea/Whisky (main, shallow) | `GameDB.json` entries with `steamAppId`, default variant `graphicsBackend` (d3dMetal→d3dmetal, dxvk, wined3d; recommended→none) | 69 |
| NotProton | NotProtonNot/NotProton @ 4df944f | no per-appid quirk data found (grep for 6–7 digit ids in its docs and JSON/conf files: none). Not imported. | 0 |

Result: 794 appids, 1,606 entries. Backends across entries: dxmt 1286, dxvk 112, d3dmetal 93, vkd3d 65, none 43, wined3d 7.

## Rules applied
- Entries are ordered by trust (highball > bridgeplay > metalsharp > metalsharp-fex > macgamefix > whisky). `game-lab.py` uses the first entry it can run.
- Only `CX_GRAPHICS_BACKEND` and `DXMT_CONFIG` env names are applied as Steam launch options; other env (e.g. Highball's FEX/MoltenVK tuning) is recorded in the result as `not_applied_env`.
- `dll_overrides` are applied as `WINEDLLOVERRIDES`. Any DLL name matching anti-cheat, DRM, Steam/licence or launcher patterns is dropped at import (`DENY_DLL` in the importer).
- Lanes the lab cannot run (dxvk, vkd3d, wined3d) are recorded, not applied.
- Binary patches, install scripts (`fixes/install-*.sh`), and Highball winetricks/registry/file steps are not copied.
- MacGameFix README entries are kept only if their quote appears verbatim in the README (`lab/compat/macgamefix-verified.json`; the importer re-checks each quote). Free-model extraction gave 13 kept / 22 dropped claims; the 3 used rows were checked by hand against the README lines 76, 280 and 490. Nioh and Nioh 2 are not in the derived title list, so they are unmapped and not applied.
- Learned state wins: if `lab/state.json` already has a `backend` for an appid, compat is not applied.

## game-lab behaviour
- `compat_apply()` runs before the first `run_once` in `run()`. It quits Steam, writes launch options with `set_launch_option`, starts Steam (same as the DXMT retry), and is skipped while Wine runs.
- Each result json has `compat_source`: `{source, backend, tokens, applied, not_applied_env, notes}`, or `{"source": null}`.
- `python3 tools/game-lab.py compat APPID` prints the plan without touching anything.
- Test: `tests/game-lab-compat-test.sh`.

## Caveats
- metalsharp pipeline data says `dxmt` for ~600 games. Applying `CX_GRAPHICS_BACKEND=dxmt` to them is a change from the lab's default, so the first real run of each game must be checked.
- For God of War (1593500) metalsharp (CX token only) outranks MacGameFix (which also has `DXMT_CONFIG=d3d11.defuseFma=True`), so the MacGameFix config is not applied yet.
- Bridgeplay and Whisky are not the same dataset as highball; disagreements are visible in `compat-db.json` (`games[appid]` lists every source).

## Sources (web)
- The WebSearch queries for MacGameFix/`CX_GRAPHICS_BACKEND`, MetalSharp `mtsp-rules.toml` and Bridgeplay `games.json` returned nothing relevant. The repos were read directly (see the commits above).
- https://github.com/gauthierpiarrette/highball-db · https://github.com/raymondchins/Bridgeplay · https://github.com/metalsharp/MetalSharp · https://github.com/MathiasKowoll/MacGameFix · https://github.com/frankea/Whisky · https://github.com/NotProtonNot/NotProton

Related: [[game-compat-patterns]] · [[highball-db-reports-oct29]] · [[game-lab-auto-remediation]] · [[gamedb-profiles]]
