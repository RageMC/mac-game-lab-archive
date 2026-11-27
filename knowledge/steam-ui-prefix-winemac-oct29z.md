# Steam UI / prefix / D3DMetal-hook findings (2026-10-29)
- Steam steamwebhelper only draws on macOS Wine with `--in-process-gpu` (Adega patches kernelbase to append args via ADEGA_APPEND_ARGS).
- winemac bug: CAContextSwapChain setContainer:frame: ran on a thread without run loop (CA changes never committed) and used Win32 pixels as CALayer points. Symptoms: blank Steam menus, black store, 2x/quarter UI with RetinaMode=y. Fixed upstream in dappermint/winecx d711b81 (runtime 4.7.4/4.8.1); same symptom Whisky#163/#248.
- Incomplete prefix (few reg keys, no wineboot -u): rsaenh unregistered -> Steam cert error 0x28; nsiproxy missing -> Steam 0x3008. Fix: `wine wineboot -u`. Normal system.reg ~17k keys.
- CX 26.2 D3DMetal: ID3D12Device vtable is in macOS memory, VirtualProtect fails (err 87); in-place vtable hooks (e.g. SpiderMan2Fix) need a copied writable vtable. Older CX had it in PE d3d12.dll.
- ARC Raiders (Denuvo AC) on FEX/steamac still dies (NtContinue SIGSYS storm); no Mac path.

## Local prefix check (2026-10-29, measured)
- system.reg key counts ('^[' lines): CX bottles Everything 18544, Heroic 17527, NativeArm 17485, WinOpen 17480, cso-test/d9mt-scratch 17481, ms-base 17496, mullion-scratch 17495; NotProton/Steam compatdata 1203620 18597, 3393110 17483, 3586806470 17599, notproton-template 17477; Whisky bottle 15622. All healthy (>>1000); no wineboot -u copy test needed.
- Steam ran in CX bottle Everything on 2026-10-29 03:12 (logs/bootstrap_log.txt, cloud_log.txt). Only CrossOver Preview.app is installed (no stable CrossOver 26.3 app); did not launch Steam again.
- UNTESTED here: whether UI is blank on CX 26.3 and whether `--in-process-gpu` fixes it (needs visual check; user). Try: launch steam.exe with `-cef-... ` not needed: add `--in-process-gpu` via steam launch option `steam.exe -cef-in-process-gpu`  (Adega uses kernelbase arg append instead).
