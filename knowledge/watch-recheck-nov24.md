# WATCH recheck 2026-11-24 (5 changed items)

Queue note said "local date 2026-11-21", but the Mac's clock says 2026-11-24 and the upstream changes are from 11-22..11-24, so this dump and the WATCH dates use 2026-11-24. No tasks were queued: the lab is paused (lab/PAUSE, FOCUS empty) and nothing below moves a lab game right now.

## Mullion main: no action
- Head moved 574d397a to 11e77a85 (2026-11-22). PRs #334-#336: `d3d12: TemporalUpscale upscales inputs DLSS would not be given, as before, and logs each once` (714304ae), a string-move perf tweak in util (c58fc208), and test renames. Files: src/d3d12/d3d12_command_list.cpp, src/util/util_string.hpp, tests only.
- Nothing touches atomics, dispatch or the archive. Latest release is still v0.5-alpha.4 (2026-11-18). DD2 is done. (src: https://github.com/dttdrv/mullion/compare/574d397a...11e77a85, https://github.com/dttdrv/mullion/releases)

## MoltenVK: no merge, no release
- The change is #2874 "Add deprecation notice", a PR closed back on 2026-10-13. It came back because of new comments on 2026-11-23 about feature parity with KosmicKrisp (KK):
  - MennoVink: KK is missing import of Metal images.
  - aitor-lunarg (LunarG): KK needs VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLTEXTURE_BIT_EXT for parity, now tracked as mesa work item 16974.
- This is a signal that MoltenVK is heading toward deprecation in favour of KK. #2891 and #2892 are still open (#2893 is an issue, not a PR). The release is still v1.4.2.
- (src: https://github.com/KhronosGroup/MoltenVK/pull/2874, https://gitlab.freedesktop.org/mesa/mesa/-/work_items/16974)

## Enshrouded: the watch row was stale (patch 1.0.1 plus hotfixes #4 and #5)
- Patch 1.0.1 included:
  - "Fixed incorrect dark areas in regions such as desert sand in certain graphical settings"
  - several random crash fixes
  - better water performance on deep slopes
- Hotfix #4 (v1.0.1.1, version 1285601, 2026-11-03):
  - "Fixed an issue that could lead to incorrect textures on voxel walls"
  - "Fixed a crash connected to the water simulation"
  - fixed log spam that hurt performance
- Hotfix #5 (v1.0.1.2, version 1287369, 2026-11-04): pinned recipes stay pinned.
- Enshrouded is the user's own game, so the lab does nothing here. If the user notices any rendering change, the Enshrouded tunings in their mvk-perf MoltenVK may need a recheck; that is the user's call.
- (src: https://enshrouded.com/en-US/news/category/hot-fixes, https://enshrouded.com/en-US/news/category/patch-notes)

## MacGameFix: no new release (still v1.6.7), but notable pushes on 2026-11-23/24
- **NotProton rows** (d394d02b):
  - frame-rate cap via `NOTPROTON_ENV_D3DM_MAX_FPS`, D3DMetal 4 (Preview) only. Measured: a cap of exactly 60 holds 48 fps on a 120 Hz-step display, and a cap of 70 holds 60.00.
  - a "ray tracing off" row
  - a fans row whose id must start with `NOTPROTON_` (b51b0f64)
  - (src: https://github.com/MathiasKowoll/MacGameFix/commit/d394d02b, https://github.com/MathiasKowoll/MacGameFix/commit/b51b0f64)
- **NotProton plugins carried before NotProton releases them** (359d567a). The NotProton author ported 4 MacGameFix fixes to the unreleased `plugin-pt3` branch; the commit is cited as 4912693, but that SHA is not on the branch now, which was probably rebased. The plugins are:
  - `40-unreal-video.conf`: winegstreamer patched in memory to offer NV12 (Unreal videos stay black otherwise)
  - `50-d3dmetal-freeze.conf` (d3dmetal-freeze.dylib)
  - `55-d3dmetal-notifier.conf`: D3DMetal video crash fix
  - `60-red-dead-online.conf`: tcp-noopt
  - They need NotProton's plugin host. The last release, v1.2.7, does not ship them; the plugin-pt3 head is 0478ab6f (2026-11-23).
  - (src: https://github.com/MathiasKowoll/MacGameFix/commit/359d567a, https://github.com/NotProtonNot/NotProton/tree/plugin-pt3)
- **Wine 11.21 engine patch 0038, "ntdll low allocations first"** (aa64c027). This matters for our 41303 runners (crossover-27.0.0.41303-fex/-mullion) and for CrossOver Preview 41303, which is installed here.
  - The regression: Wine 11.21 reserves 0x10000-0x200000000 and 0x7ff000000000-0x7ff600000000. It searches them bottom-up, so once the low area is full, allocations with no address requested get 0x7ff0... pointers. Wine 11.0 (CrossOver 26.3) got low addresses, as Windows does.
  - F1 25 on Preview 41303 crashed 42-62 s into 11 of 11 sessions, reading a pointer with bit 47 set. With the patch, objects land at 0x4../0x5../0x6.. and the game plays.
  - Their own open items: no `WINE_LOW_ALLOCATIONS_FIRST=0` control run yet, and the FEX-side ntdll.so does not include 0038.
  - **Lab note:** a game that dies about a minute in on a 41303 runner, with 0x7ff0..-0x7ff5.. addresses in the fault, is probably hitting this. Try 41073 or build 0038.
  - (src: https://github.com/MathiasKowoll/MacGameFix/commit/aa64c027)
- New catalog entries F1 25 and EA SPORTS FC 27 are not lab games.

## fsr4-native-macos: crossover-v3.3 (2026-11-22), checked on this Mac
- v3.3 brings new Lossy weight importers and a **macOS 27 hook fix** (PR #22 by liunice). On macOS 27.2.1 with an M5 Max, `s.depthReversed` in hook/fsr4_metalfx.m threw "unrecognized selector -[_MFXTemporalScalingEffectBBR isDepthReversed]" inside hooked_encode, which aborted the process.
- The user's own install at ~/fsr4-mac (v2.2, used by their mvk-perf agent) has the same line (hook/fsr4_metalfx.m:153).
- **Checked here (macOS 27.2, M1 Max)** with a small probe in /tmp that creates the public MTLFXTemporalScaler (1280x720 to 1920x1080):
  - the scaler class is `_MFXTemporalScalingEffectV4`
  - it responds to `isDepthReversed` (1); it does not respond to `depthReversed` (0)
  - So the BBR class from the crash is not what M1 Max gets from the public API, and the user's hook should not hit this crash here.
  - Not checked: which class D3DMetal's own NGX path creates in a real game.
- v3.3 has no NotProton support. (src: https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos/releases/tag/crossover-v3.3, https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos/pull/22)
