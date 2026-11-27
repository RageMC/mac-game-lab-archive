# iOS/iPadOS "CrossOver" port: feasibility (researched 2026-11-03)

Goal (user, 2026-11-02): run Windows games on the user's iPad/iPhone, built only from open parts (Wine LGPL,
DXMT/DXVK/MoltenVK, an iOS-capable x86-64 translator). No CrossOver proprietary code, no D3DMetal.

## Headline
The approach the user described already exists as open source and works: **Madeira**
(github.com/willfaust/Madeira, GPL-3.0-or-later + "Madeira Converter Exception", ~3k stars, pushed daily, v0.1.3 IPA
2026-10-03). Stack: FEX-Emu (x86/x86-64 -> ARM64 JIT) + Wine 11.4 built for ARM64EC (Wine native, only game code
translated; 32-bit via Wine WoW64 + FEX `xtajit.dll`) + DXMT (D3D9/10/11 -> Metal) + its own madeira-d3d12 (D3D12 ->
Metal via Apple's Metal Shader Converter). Single Mach process: wineserver runs as a thread; every Windows
"process" is a pseudo-process (threads) in one task. Universal app (TARGETED_DEVICE_FAMILY 1,2), so iPad works
(community report: Detroit: Become Human menu + in-game on an M5 iPad, docs/compatibility/).
Decision: do not write a new port from scratch; build Madeira from source locally (~/src/ios-wine/Madeira) and
improve on that. Rebuilding Wine from CodeWeavers' CX source adds little: CX patches are mostly macOS-specific
(winemac.drv, wine32on64/Rosetta, D3DMetal glue). Cherry-pick individual LGPL game fixes later if needed.

## Verdict per approach
| Approach | Verdict | Performance (reported) | Blocker |
|---|---|---|---|
| FEX + Wine ARM64EC single-process + DXMT (Madeira) | **Feasible, working** | Thumper, ULTRAKILL playable; Portal 2 60 FPS (issue #192); DS3 ~20 FPS stock, 32-37 FPS with tweaks on iPhone Air (meshoklv/madeira-kit); Terraria ~8 FPS (32-bit, per-frame stall, docs/WOW64.md); CPU-heavy games bottleneck on translation (Civ VI, #373) | JIT needs a debugger attached (StikDebug / built-in StikJIT); sideload only, never App Store; free Apple ID = re-sign every 7 days |
| Same but CodeWeavers CX Wine instead of Madeira's Wine | Possible but pointless now | same | CX tree is x86_64-on-Rosetta oriented; no ARM64EC/iOS work; large rebase |
| box64 / Hangover / Winlator-style | Not feasible as-is | - | box64 is Linux-only (ELF + Linux syscalls); Hangover targets arm64 Linux; "winlator-ios" repos are README copies with no build |
| UTM (full Windows VM, TCG JIT) | Works, too slow for games | very slow (2-level translation, no 3D GPU in guest) | no hypervisor without jailbreak/TrollStore (UTM HV, M1+ only); UTM SE has no JIT (interpreter) |
| iSH (x86 Linux user-mode) + Wine | Not feasible | interpreter, 32-bit only | no JIT, no GPU |
| Write a new port from scratch | Not worth it | - | Madeira already solved no-fork/exec, in-process wineserver, JIT pool, Metal |

## iOS limits that shape the design (verified sources below)
- **JIT**: executable memory only while a debugger is attached (CS_DEBUGGED). iOS 26 TXM devices broke the old
  generic method; apps must add the new per-app script method (Madeira ships `madeira-jit.js`). SideStore docs
  (2026-06-17): "iOS 26 has broken JIT once again, and 26.6 and 27 only work with a few apps". Madeira works on
  iOS 26/27 via StikDebug or its built-in StikJIT helper; on iOS 27 it can pair the device itself (no computer).
  Built-in StikJIT is "unavailable in the simulator and inside LiveContainer". App must be signed debuggable
  (get-task-allow) and the `MadeiraJITHelper` extension must be kept when sideloading.
- **No fork/exec**: solved by in-process wineserver thread + pseudo-processes. Cost: two 32-bit processes cannot
  both own [0,4G); XNU's 4 GB __PAGEZERO forces relocation tricks (docs/WOW64.md).
- **Memory**: "Memory+" = `com.apple.developer.kernel.increased-memory-limit`; Xcode grants it to a free Personal
  Team. `extended-virtual-addressing` is paid-account only (c22dev/muguet PR #13). Address space 512 GB or 63 GB on
  some tablets (WOW64.md).
- **Sideloading (free Apple ID)**: 7-day signing, 3 active sideloaded apps, 10 App IDs per 7 days (Madeira uses 2:
  app + JITHelper). Paid ($99/yr) gives 1-year profiles and extended VA.
- **Metal on iOS vs macOS**: DXMT iOS fork targets iOS 18; KosmicKrisp/Metal 4 path needs iOS 26 + A14 or newer.
  Geometry shaders/stream-out are emulated (DXMT) or broken (DXVK-on-iOS: "draw wrongly or fail", wireframe draws
  solid, depth clip emulated by clamp). DXVK route is "built, not device-tested". No D3DMetal on iOS (Apple
  macOS-only, and off-limits anyway).
- **Simulator**: not a useful target: native libs (FEX, Wine unix side, DXMT) are built only for iphoneos, and JIT
  helper doesn't run there. Prototype goes straight to a device.
- **Size**: IPA under 200 MB; MS VC++ runtime DLLs not redistributed (build fetches vc_redist locally).

## Related projects
- Madeira forks: windoz (MiliFRR), Winvoy, icey9527/Madeira-15.6 (AI-written iPadOS 15.6 backport, unreviewed).
- meshoklv/madeira-kit: device signing scripts + FPS measurements (DS3 on iPhone Air).
- hitode-project/hitode (GPL-3.0): visual novels on Mac/iPhone/iPad/Android; PR #59 vendors Wine 11.0 server with a
  host-services shim (another in-process wineserver design).
- Earlier notes: madeira-ios-dxmt-fixes.md, fex-darwin-forks.md, dxmt-forks-d3d12.md.

## Prototype status
See ~/src/ios-wine/NOTES.md (build log, steps, what needs the user's device).

## Sources
- https://github.com/willfaust/Madeira (README, BUILDING.md, docs/JIT.md, docs/WOW64.md, docs/DXVK.md,
  docs/KOSMICKRISP.md, docs/compatibility/detroit-become-human-ipad.md), issues #192 #373
- https://github.com/meshoklv/madeira-kit (docs/compatibility.md, README)
- https://docs.sidestore.io/docs/advanced/jit
- https://github.com/StikDebug/StikDebug , https://github.com/StikDebug/StikJIT
- https://docs.getutm.app/installation/ios/
- https://github.com/c22dev/muguet/pull/13 (increased-memory-limit on free accounts)
- https://heldgames.com/guides/madeira-windows-games-iphone
- https://github.com/hitode-project/hitode/pull/59
- https://github.com/nwmwkskw905-collab/port-winlator-ios (empty "Winlator iOS" example)
- https://www.idownloadblog.com/?p=901135 , https://developer.apple.com/forums/thread/724896 (free-account limits)
