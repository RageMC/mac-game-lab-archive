# Mods on Mac (Vortex / Nexus / alternatives) — phase 1 research, 2026-11-09
Status: research only. Nothing installed or verified on this Mac yet (a game's Wine was running; phase 2 not started).

## Ranked options
1. **Vortex in a CrossOver Win10 bottle** (anecdotal, working reports): Vortex 1.16.7 on CrossOver 26.0 / macOS 26.3 Apple Silicon. Needs VC++ redists + .NET Desktop Runtime in bottle; blank window fixed by launching `Vortex.exe --no-sandbox --disable-gpu --in-process-gpu`. nxm:// via bottle registry key (command = Vortex.exe with same flags + `-d "%1"`) plus a macOS URL-scheme handler (SwiftDefaultApps pointing at the CrossOver-generated ~/Applications/CrossOver/Vortex.app). WebView2 not mentioned. (src: https://www.codeweavers.com/support/forums/general?t=27%3Bmsg%3D349356 [403 to scripts, read via search summary]; https://forums.nexusmods.com/topic/13533212-fixed-vortex-loads-not-displaying-macos-how-to-fix-and-a-simple-patch-process/ [403, same])
2. **Mod Organizer 2 in CrossOver**: CodeWeavers lists MO2 2.4.4 "Runs Well" on Mac, 2.2.1 and 2.5.2 reported working. nxm: add `CFBundleURLTypes` nxm entry to the MO2 .app Info.plist in ~/Applications/CrossOver, run `lsregister -f` on it, set bottle `HKCR\nxm\shell\open\command` = nxmhandler.exe "%1" (use regedit, not editing .reg files). CrossOver updates regenerate Info.plist -> must re-apply. (src: https://gist.github.com/alanshutko/522231fa428c778273b7b3af221121ea ; https://www.codeweavers.com/compatibility/crossover/mod-organizer-2-v244)
3. **Game-specific loaders, no manager needed** (most robust, work by DLL override): 
   - RE Engine (DD2): REFramework = `dinput8.dll` override native,builtin (Proton launch option `WINEDLLOVERRIDES="dinput8.dll=n,b"`); some Proton crash reports on nightlies (src: https://www.nexusmods.com/dragonsdogma2/mods/8/?tab=docs ; https://www.github.com/praydog/REFramework/issues/1045). Fluffy Mod Manager (DD2 PAK mods) is a Windows .NET app, untested under Wine (no source found).
   - Unity: BepInEx = `winhttp` override native,builtin in bottle Libraries tab (src: https://docs.bepinex.dev/articles/advanced/proton_wine.html ; https://www.codeweavers.com/compatibility/crossover/tips/r2modman/add-winhttp-library-override-to-wine-settings).
   - Manual file drops into game folder always work (with backup).
4. **Nexus Mods App (cross-platform .NET)**: DEAD END. Never shipped macOS; Nexus stopped development in favour of Windows-only Vortex (src: https://www.pcgamer.com/games/nexus-mods-kills-its-multiplatform-mod-manager-in-favour-of-its-windows-only-vortex-app-we-were-competing-with-ourselves-instead-of-solving-the-actual-problems/).

## Deployment
Vortex hardlink deployment needs staging folder and game on the same drive; under Wine the same-drive check can misfire (Z: vs C:). Lutris Vortex-wine installer only tested hardlink. Put staging inside the same bottle drive as the game (or inside the Steam library path mapped to one drive letter); verify APFS hardlinks actually work through Wine before trusting (TODO phase 2). (src: https://lutris.net/games/install/34705/view ; https://forums.nexusmods.com/topic/13462001-deployment-methods-documentation-possibly-incorrect/)

## Per game type
RE Engine: REFramework (dinput8) first, Fluffy/manual PAK. Unity: BepInEx (winhttp). Bethesda: MO2 or Vortex + script extenders (SKSE etc. are Windows exes, expected to run in Wine; unverified). Nexus downloads need the user's own login (free account OK for non-premium manual/“Mod Manager Download” with slow speed).

## Perfect-goal checklist (all UNVERIFIED)
nxm one-click | install | deploy/enable/disable | load order | profiles | updates | collections (premium-gated for auto) | game launch with mods at unmodded fps.

## Next (phase 2)
tools/mods.py: per-runner bottle, deps, Vortex flags, nxm registry + Info.plist/URL handler (re-apply after CrossOver update, hook into notproton-overlay), backup/restore of game folder, test with REFramework (free, no login needed from GitHub) on a lab-installed game; measure fps with/without. Note lab games run under NotProton/Steam, so Vortex must see the Steam prefix, not a separate CrossOver bottle (open question).

## Phase 2 status, 2026-11-10 (tools/mods.py built; live test queued)
Sources used this run: https://www.github.com/praydog/REFramework/issues/1045 (DD2 crash reports on Proton), https://www.github.com/praydog/REFramework/issues/1056 (dinput8-only setup crashes), https://www.nexusmods.com/dragonsdogma2/mods/8/?tab=docs (dinput8.dll install), https://www.codeweavers.com/support/forums/general/?msg=349356&t=27 (search summary only; forum returns 403 to scripts), https://lutris.net/games/install/34705/view (Vortex-wine installer nxm script).
- Tool: `tools/mods.py` (status, reframework-install --dll/--zip, restore, vortex-plan [--apply], launch-env). Backs up the first original dinput8.dll, keeps sha256 in `~/Library/Application Support/notproton/mods/manifest.json`, refuses to write while a Wine process runs (checked by process name, not command line). Overlay entry `mods-reframework-loader` in knowledge/notproton-overlay.json (record-only). Regression line `mods-tool-test` in tests/tests.list.
- Checklist (only items with evidence are ticked):
  - [x] install/restore of a loader file with backup: scratch-dir test passed (existing file restored byte-for-byte; added file removed).
  - [x] Wine-running guard: refuses while Wine runs (tested with status; the old command-line match was a false positive and was replaced).
  - [x] dry-run of Vortex nxm registry plan: prints flags + `reg add` command only.
  - [ ] REFramework loads in DD2 under NotProton: NOT RUN (DD2 lab run was active; queued as a -lab- task).
  - [ ] fps with/without REFramework: NOT MEASURED.
  - [ ] nxm one-click, Vortex launch, deploy/enable/disable, load order, profiles, updates, collections: NOT TESTED (no Vortex install yet; the registry write is untested).
  - [ ] Vortex sees the Steam prefix vs a separate bottle: open question, untested.

## 2026-11-10 live test: REFramework v1.5.9.1 in DD2 under NotProton (Mullion + D3DMetal)
- Asset DD2.zip (5,282,392 B), sha256 986a7330ba762dd6d3a9cc2d8965aca0d512f1364eff6ce96b2d5a34c508181c (GitHub lists no digest; computed locally). Zip also ships openvr_api.dll/openxr_loader.dll; mods.py installs only dinput8.dll (sha 25b8f3cf...ac58). (src: https://github.com/praydog/REFramework/releases)
- Launch option WINEDLLOVERRIDES=dinput8.dll=n,b was applied; dinput8 IS loaded: re2_framework_log.txt written (REFramework v1.5.9, Windows 10 build 19045 reported, IntegrityCheckBypass hooked VirtualProtect). Log copy: lab/2054970/re2_framework_log-20261110-175521.txt.
- Log ends at "[IntegrityCheckBypass]: Scanning DD2..." after thread suspend/unlock; game window stayed black, 0 presented frames in 300 s (stage launcher-or-menu-no-frames). So REFramework loads but hangs the game here. Untested hypothesis: the VR DLLs are missing (praydog/REFramework#1045: crash on Proton when openvr_api.dll/openxr_loader.dll are deleted; no fix given; #1056 is RE7 on Deck, not DD2). 
- Baseline without it (same settings, loader restored/removed): 29.8 fps avg, min 0.2, p99 frame 67.4 ms, GPU 17.8 ms, stage gameplay (run 20261110-180721).
- Next: retry with openvr_api.dll + openxr_loader.dll copied too; try a nightly; try the scan with more time.

## 2026-11-11 run (NotProton fex runner, lab prefix)
- Prefix: ~/Library/Application Support/notproton/mods/prefix-notproton-fex (lab-owned, created with runner wine loader `lib/wine/x86_64-unix/wine`, wineboot -i OK).
- Vortex 2.10.1 (lab/mods/installers, sha256 verified) installed silently with `/S` into `C:\Program Files\Vortex\`. Harmless error: wineshelllink Perl module missing (shortcuts only).
- Launch with `--no-sandbox --disable-gpu --in-process-gpu`: process stays alive ~100 s, ~46-66% CPU, but GPU process logs "Failed to create shared context for virtualization" / "NOTREACHED" in gl_factory_win.cc. No Vortex window captured by screencapture (the screenshot showed the user's Ollama app, not Vortex). UI NOT verified.
- Not done: CrossOver stable runtime is not installed on this Mac (only CrossOver Preview.app and NotProton); DD2 detection, mod deploy/purge, nxm handler, CrossOver Preview run.

## 2026-11-11 19:18 — Vortex 2.10.1 UI RENDERS on NotProton (fex runner, lab prefix)
- Stack (one test): `--no-sandbox --disable-gpu --disable-gpu-compositing --in-process-gpu --use-angle=swiftshader --disable-software-rasterizer`, env WINESERVER=<runner>/CrossOver/bin/wineserver-x86 WINEMSYNC=1 WINEPREFIX=<lab mods prefix>. (Without WINESERVER the runner wine says "could not exec wineserver".)
- Result: Vortex window (1536x787) drawn, Games page: "No installed games detected" (expected: prefix cannot see Steam). GPU log still prints "Failed to create shared context for virtualization" but it is non-fatal with these flags. Screenshot: lab/mods/vortex-notproton-ui-20261111.png. Window captured via CGWindowList id + `screencapture -l` (game-lab.py shot only shows the Lab Screen, not this window).
- Not bisected which flag matters (stack passed). Sources: CodeWeavers forum t=27 msg=349356 (flags / --in-process-gpu), WineHQ bug list (--in-process-gpu fixes blank).
- Still TODO: DD2 detection (add game manually / Steam path in prefix), deploy+purge a local file, nxm registration, CrossOver Preview run.

## 2026-11-11 19:35 — Vortex on NotProton: nxm registered, DD2 NOT detected yet
- Done: nxm:// handler written to lab prefix via `mods.py vortex-plan --vortex-exe 'C:\Program Files\Vortex\Vortex.exe' --wine <runner>/CrossOver/lib/wine/x86_64-unix/wine --prefix <mods prefix> --apply` (fixed wrong default exe path in tools/mods.py). Fake Steam in prefix: `C:\Program Files (x86)\Steam\steamapps\{libraryfolders.vdf (Z:\Users\...\Steam), appmanifest_2054970.acf}` + HKLM\Software\Wow6432Node\Valve\Steam InstallPath. DD2 files are at ~/Library/Application Support/Steam/steamapps/common/2054970 (Z:\Users\<private>\Library\Application Support\Steam\steamapps\common\2054970).
- Result: Games page still "Games detected 0" (screenshots lab/mods/vortex-notproton-games-20261111.png). Only bundled plugin is game-dragons-dogma (DD1); the DD2 game extension (Nexus "Dragon's Dogma 2" support) is probably not installed and must be fetched via Vortex Extensions (network, maybe Nexus login). Retry-scan click via CGEventPostToPid (/tmp/clk.swift, pid, x y in screen points) had no visible effect; unverified whether the click landed.
- Next: Extensions > find "Dragon's Dogma 2" (or sideload extension from GitHub into AppData\Roaming\Vortex\plugins), then Browse games > manual path; deploy/purge test; then CrossOver Preview.

## 2026-11-12 02:30 — Vortex + Nexus FULLY working on NotProton and CrossOver Preview ("Everything" bottle)
Result table (test mod: REFramework v1.5.9.1 DD2.zip, sha256 986a7330…181c, from github.com/praydog/REFramework/releases; game folder = lab-installed DD2, never launched; folder hash list before = after).
| Step | NotProton (fex runner, lab prefix) | CrossOver Preview, Everything bottle |
|---|---|---|
| Vortex 2.10.1 runs, UI renders | PASS (flags below) | PASS after in-place upgrade 2.0.2 -> 2.10.1 (installer sha256 01d62323…6030 = GitHub release digest). Backups: lab/everything-bottle/vortex-userdata-backup-20261112 (config only, 85 MB; skyrimse/ 54 GB staging + downloads/ 65 GB not copied, untouched) and vortex-programfiles-2.0.2-backup-20261112 |
| 1 DD2 detected | PASS with lab DD2 extension (lab/mods/vortex-ext/game-dragonsdogma2; the Nexus-hosted extension needs login; Vortex offers to replace it: answer Later) | PASS (same extension in AppData\Roaming\Vortex\plugins) |
| 2 install zip, deploy, files in game folder, purge, folder byte-identical | PASS: dinput8.dll hardlink, sha256 matches the zip, purge -> identical | PASS (same) |
| 3 synthetic nxm:// reaches Vortex, stops at login | PASS (`wine start nxm://…` -> "handling url", Nexus login prompt) | PASS (`open nxm://…` -> "handling url", login prompt) |
| 4 stability | PASS 25+ min idle, 0.3% CPU, no crash | PASS 11+ min idle, no crash |
Fixes found (each also in knowledge/notproton-overlay.json, entries vortex-notproton-mods-prefix and everything-vortex-nxm-handler-app):
1. Wine fake device ids: staging on C: and game on Z: hide "Hardlink Deployment" (Vortex 2.10 then only offers Symlink). Fix: put the staging folder on Z: (Z:\Users\<you>\Library\Application Support\notproton\mods\vortex-staging\{GAME}) -> Hardlink Deployment appears.
2. Symlink deployment is unusable on macOS: Wine emulates symlinks as 0-byte `name?` files with xattr user.WINEREPARSE (readable only inside Wine; Steam/macOS see junk). Hardlinks are real (link count 2). Always use Hardlink. If symlinks were ever deployed, delete the `*?` files (and the vortex.deployment.*.json) from the game folder.
3. Select dropdown of Vortex cannot be driven by the XPostToPid clicks used before; real HID clicks (CGEvent post to cghidEventTap, tools in /tmp/clk3.swift pattern) plus keyboard Up/Return on the focused <select> work. Window must be frontmost.
4. A second `Vortex.exe -i file:///…` launch hung the first start; installing a local archive works through the UI ("Install From File" -> Wine file dialog, type Z:\path, Enter). nxm links (-d) are forwarded fine to the running instance.
5. CrossOver's generated ~/Applications/CrossOver/Vortex.app (Menu Helper) starts Vortex but NEVER forwards a clicked nxm:// URL, even with CFBundleURLTypes. Replaced by ~/Applications/Vortex NXM (CrossOver Preview).app (AppleScript applet, source lab/mods/nxm-handler/handler.applescript) that runs `wine --bottle Everything Vortex.exe <flags> -d <url>`. The nxm URL type was removed again from CrossOver's Vortex.app (original Info.plist restored; copy with it in lab/everything-bottle/Info.plist.with-nxm-20261112); macOS default for nxm set in com.apple.launchservices.secure (ONLY the LSHandlerURLScheme=nxm entry; backup lab/mods/nxm-handler/launchservices-secure.plist.bak-20261112). Test: tests/vortex-nxm-handler-test.sh. CrossOver updates may regenerate Vortex.app's Info.plist; that test fails if an nxm type comes back.
6. The Vortex nxm registry command gets rewritten by Vortex on every start (port task note); flags live in the handler app / launcher instead.
User guide (NotProton): start with `tools/vortex-notproton.sh` (flags --no-sandbox --disable-gpu --disable-gpu-compositing --in-process-gpu --use-angle=swiftshader --disable-software-rasterizer, WINESERVER=<runner>/CrossOver/bin/wineserver-x86). Games page -> Add game (Dragon's Dogma 2) -> Game settings: staging on Z:, method Hardlink -> Mods -> Install From File or Nexus nxm links. Sign in to Nexus once in Vortex (user step).
User guide (Everything bottle): start Vortex with `tools/vortex-everything.sh` (same flags via Preview wine --bottle Everything). Click "Mod Manager Download" on nexusmods.com -> macOS opens "Vortex NXM (CrossOver Preview)" -> Vortex. Per game: set staging to a Z: path and Hardlink once (done for DD2 only). The user's Skyrim SE setup was not changed (still on its own staging/method). Vortex asks "Authentication failed, please log in again": sign in yourself (NEEDS-USER).
Not verified: a real Nexus download (needs the user's login), REFramework actually working in DD2 (hangs the game, see 2026-11-10; lane G busy), Steam-side behavior with hardlinked files.
Sources: https://api.github.com/repos/Nexus-Mods/Vortex/releases/tags/v2.10.1 (asset digest), https://github.com/Nexus-Mods/Vortex tree (src/renderer/src/extensions/hardlink_activator exists), https://github.com/praydog/REFramework/releases (v1.5.9.1 DD2.zip), earlier notes: CodeWeavers forum t=27 msg=349356.
