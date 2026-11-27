# D3DMetal shader caches (as of 2026-11-01)

- **Symptom:** every launch of a DX12 UE5 game (Black Myth: Wukong, via MacadeKit/CX 26.3 engine 2.0.0) shows a near-full "compiling shaders" screen. Cache within one process works; next launch starts over.
- **Layers:** the game's own UE5 .ushaderprecache (keyed by driver version) only covers DXIL re-optimisation. The Metal-side translation output is held in process memory only.
- **Measured (single report, M5 Pro, macOS 27.2):** a time-bounded find over the MaPC folder, bottle, and ~/Library/Caches found no new cache files; no ~/Library/Caches/com.apple.metal growth.
- **libd3dshared.dylib:** no D3DM_*/MTL_* symbol or path setting for a cache location (strings check only).
- **Status:** unconfirmed on our M1 Max. Upstream reply not seen.
- **Open:** does CX 26.3 D3DMetal (the CodeWeavers build) persist anything? Compare the same game in a stock CX bottle.

Sources: https://github.com/abduzeedo/mapc-engine/issues/29

## Lab test 2026-11-01 (M1 Max, macOS 27.2, CX Preview 20261015) — INCONCLUSIVE
- Game: Megabonk (appid 3405340, Unity, DX11), bottle "Everything", `CX_GRAPHICS_BACKEND=d3dmetal`, WINEMSYNC=1. No in-game settings touched.
- Script: `tools/d3dmetal-cache-probe.sh`; output in `probes/d3dmetal-cache-20261101-0428/`.
- Bottle needs `CX_BOTTLE=Everything` (not just WINEPREFIX), else wine exits with "bottle 'default' not found".
- Two launches, both ran (game reached the FSR4/Metal init in logs). The CPU-settle timer never fired (summed wine+game CPU stayed above 10%) → no compile-time comparison. Discarded.
- File diff: no new D3DMetal/Metal cache files in bottle, ~/Library/Caches (only WineMetalGL, com.codeweavers.CrossOver dirs, unchanged), or $TMPDIR. Changed files are Steam client logs/httpcache (Steam's own `logs/shader_log.txt` grew; that is Steam's shader pre-cache log, not D3DMetal's).
- Bug in the script: the `comm` step used `awk '{print $3}'`, which truncates paths with spaces. Use `cut -d' ' -f3-` instead. The `changed_run2.diff` is complete.
- Verdict vs. pass/fail: no persisted D3DMetal file seen and no compile-time data → no evidence either way. Next: time to first frame via gameprocess log or a Metal GPU capture instead of CPU idle.
