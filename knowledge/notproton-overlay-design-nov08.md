# NotProton overlay design (2026-11-08)
Source request: user 2026-11-06 (every lab change to NotProton/CrossOver/compat tools must survive updates).
- Recipe: knowledge/notproton-overlay.json (owner lab | record | user). Tool: tools/notproton-overlay.py (--check, --apply; Wine-running guard; state in lab/notproton-overlay-state.json).
- Mullion lane is a handler (tools/notproton-mullion.py); overlay also restores lib/dxmt (archive-off build) from the previous Mullion runner when the newest one lost it.
- Test: tests/notproton-overlay-test.sh (scratch update: new fex runner 41099 + NotProton 1.2.2, deleted runner/tool/dxmt; --apply restores; 2nd apply is a no-op).
- Not yet: CrossOver / CrossOver Preview fixes need a verification run in a lab bottle; launcher wrapper inventory; per-game env inventory.
Sources: local code and lab notes only (no web source this run). Mullion: https://github.com/dttdrv/mullion
