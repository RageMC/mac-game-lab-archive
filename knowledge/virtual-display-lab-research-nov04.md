---
name: virtual-display-lab-research-nov04
description: Can the game lab run on a hidden virtual display to avoid "user active" skips? Findings and verdict (2026-11-04)
metadata:
  type: project
---

# Hidden virtual display for the game lab (research, 2026-11-04)

**Verdict: a virtual display does not fix the "user active" skips.** The idle gate in `tools/game-lab.py` does not measure displays.

## Why it does not help
- `idle_seconds()` (tools/game-lab.py:56) reads `CGEventSourceSecondsSinceLastEventType` for real keyboard/mouse/trackpad input. A virtual display changes nothing about that counter.
- `can_run()` (tools/game-lab.py:162) also blocks when the front app is Steam or a game (`GAMEISH`) and when coexistence self-check fails. Neither depends on which display the game draws to.
- The user at the keyboard still resets idle, and a game on the same GPU and WindowServer still competes with them. So the gate is correct for real use; the 207 skips are working as designed.
- Real fix options: keep the lab for `lab/AWAY` periods (flag already exists), or accept coexistence gating. Running on a separate macOS user session would need a second WindowServer and GPU session; untested, and not worth it before the simpler options.

## Virtual display facts (for reference)
- No public macOS API creates a virtual display. CGVirtualDisplay is a private CoreGraphics API (macOS 14+). Public alternative is DriverKit, which needs an Apple-granted entitlement (third-party sources; not verified on Apple docs).
- Lumen (Sunshine fork for Apple Silicon: github.com/trollzem/Lumen, github.com/saxlamen/Lumen) creates a virtual display per Moonlight session and destroys it when the last client disconnects. Requires macOS 14+.
- DeskPad pioneered CGVirtualDisplay; VirtualDisplayKit (gh.r-mj.com/xocialize/VirtualDisplayKit), adevra/macOS-Dispres, kino-coder/mac2mac, VoidDisplay (Apache-2.0, macOS 15.6+), go-macos/virtualdisplay all use it.
- go-macos notes: releasing the CGVirtualDisplay object destroys the display unless its mode was changed; macOS remembers the last mode per (VendorID, ProductID, Serial). Tested only on macOS 26.6.2, Apple Silicon.
- Not found in any source: whether a display can exist or be captured with no logged-in user session.

## Sources
- https://github.com/adevra/macOS-Dispres
- https://pkg.go.dev/github.com/go-macos/virtualdisplay
- https://gh.r-mj.com/xocialize/VirtualDisplayKit
- https://gh.r-mj.com/iamsyc/VoidDisplay
- https://github.com/trollzem/Lumen
- https://github.com/saxlamen/Lumen
- https://github.com/kino-coder/mac2mac
- https://github.com/pqrs-org/Karabiner-DriverKit-VirtualHIDDevice/wiki

**Next step if revisited:** test only with the user away (`lab/AWAY`), and only if a headless display is needed for a non-gated reason. Do not change game-lab.py for this.
