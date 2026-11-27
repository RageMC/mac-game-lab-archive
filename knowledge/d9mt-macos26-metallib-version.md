# d9mt AIR metallib version tag (macOS 26 vs 27) — 2026-10-29
- d9mt (jdrly/d9mt, D3D9->Metal) issue #109: AIR compiler bitcode declares air.version 2.7 but writeMetallib tags every function VERS=AIR 2.9/Metal 3.0.
- macOS version -> AIR: 15=2.7, 26=2.8, 27=2.9. A metallib tagged newer than the OS supports fails newLibraryWithData ("deployment target not supported"). macOS 26 users: 1925/1925 shaders fail -> black after first loading screen. macOS 27 accepts 2.7-2.9 (rejects 2.10).
- This Mac runs macOS 27.x, so local d9mt tests (see done tasks) are not affected; do not generalize "works" to macOS 26 users. Same class of bug could hit any runtime-AIR emitter (DXMT uses Apple's compiler, so less likely).
- Phantom Blade Zero (NotProton#271): c0000005 loop in game .ecode, "debug registers not supported under Rosetta"; maintainer says new Denuvo version (also Planet Zoo 2, Star Wars Galactic Racer) — likely not fixable at Wine layer; record as DRM blocker.
- TruckersMP via Wine on mac: false ban-evasion disconnect (truckersmp-macos#22) — account/HWID detection, not a graphics bug.

## Update 2026-10-29
- Fixed upstream: jdrly/d9mt PR #110 merged. Metallib VERS tag now derives from the bitcode's declared versions (AIR 2.7/Metal 3.0, same as Apple's metallib tool) before macOS 27; AIR 2.9 on macOS 27+ (metallibs byte-identical there, cache keys preserved). Lesson: metallib VERS = deployment target; macOS 26 supports max AIR 2.8. Check any custom AIR/metallib writer (DXMT, d9mt) for this.
