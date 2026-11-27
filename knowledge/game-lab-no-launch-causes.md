# game-lab `no-launch` cause breakdown (2026-10-30)
Verified from lab/<appid>/result-*.json, shot-*.png, appmanifest StateFlags. Steam is up ("UI mode" log lines are normal); the rungameid URL reaches Steam but a Steam dialog stops it before wine.
| appid | game | cause |
|---|---|---|
| 1158310 | Crusader Kings III | Steam EULA dialog (Paradox) — screenshot confirms; StateFlags 4 |
| 1091500 | (name not checked) | EULA (NEEDS-USER marker); no appmanifest now |
| 1086940 | Baldur's Gate 3 | EULA (Larian); StateFlags 4 |
| 1133870 | – | EULA marker; StateFlags 4 (screenshots not re-read) |
| 1149460 | Icarus | launch-option dialog (DX11/DX12) AND StateFlags 6 (update pending) |
| 1190000 | Car Mechanic Sim 2021 | launch-option dialog (5 options); no appmanifest (lab removed install) |
1022310/1040200/1046930 had no EULA/option dialog, hence wine_started=true.
Fix: `nolaunch_cause()` in tools/game-lab.py writes `no_launch_cause` into result JSON; run_once warns if StateFlags != 4. Dialog dismissal untried: needs Accessibility via the `ui()` helper; one-time user click (Accept EULA / "Always use this option") is the reliable fix. Test: tests/game-lab-nolaunch-cause-test.sh.
