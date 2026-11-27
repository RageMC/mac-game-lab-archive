# Core Keeper on CrossOver (learned 2026-10-28)
- Symptom (CX 26.3, Rosetta, Unity 6000.0.59f2): new characters/worlds vanish after quit; Player.log "Write failed: Success : '...pugbackup' (-2147024896)", "Failed to upload saves to Steam Cloud", startup "Init failed for Save Manager" with cloud saves.
- Cause: Mono reads Win32 last-error as 0 ("Success") so the game cannot see ERROR_FILE_NOT_FOUND on missing .pugbackup; save aborts. Mod workaround creates empty file first (wormeyman/core-keeper-crossover-save-fix).
- CX Preview 20261006 (27.0.0.41069, Wine 11.17, FEX): bug absent; needs bottle graphics = DXVK (wined3d crashed on new character). Unknown whether the fix is Wine 11.17 or FEX; Rosetta-Preview bottle and NotProton untested.
- General pattern: Mono/.NET last-error (GetLastError) via Rosetta thread state can be wrong → silent save failures in Unity games; check Player.log for "Success" error text.
- Other: SWGL (jdrly) uses CX26.3 WoW64 Wine + d9mt; ACC G920 FFB needs SDL_JOYSTICK_MFI=0 + HID++ SDL stand-in.
