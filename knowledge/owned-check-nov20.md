# Game ownership check without a model (2026-11-20 oversee)

- `python3 tools/game-lab.py owned <appid|name>`: exit 0 = owned, 1 = not owned. Steam: appcache/librarycache appid dirs
  (the signed-in library, 379 apps on 2026-11-20; same source as `candidates`) + installed manifests + any account's
  localconfig.vdf. Epic/GOG: Heroic store caches (legendary_library.json 311 games; gog_library.json empty = GOG not signed in,
  so GOG ownership stays unknown). Names go through the Steam store search API (top 5 appids) + word match on Heroic titles.
- Why: discovery queued runs for unowned games (Arma Reforger, Mafia 2002, Resident Evil Requiem 3764200); each cost a
  Claude run + verify to end in a NEEDS-USER "confirm you own it".
- Gates: discovery prompt (runner.py step 2) runs it before queuing a single-game task; runner.task_not_owned() skips a
  queued task without a run when it is conditional on ownership and every Steam appid it names is not owned.
  Test: tests/owned-gate-test.sh.
- ProtonDB Gateway (protondb.schelstraete.org) analysis/settings/versions APIs: HTTP 401 without a key (tested 2026-11-20);
  the public summaries API (protondb.com/api/v1/reports/summaries/<id>.json) works and is already used.
Sources: https://www.protondb.com/api/v1/reports/summaries/1245620.json, https://protondb.schelstraete.org/,
https://github.com/bschelst/protondb-decky/blob/main/types/gateway.ts
