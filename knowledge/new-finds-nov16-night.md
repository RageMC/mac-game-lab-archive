# New finds 2026-11-16 (night run)
- steamac fork (Bil0000) merged upstream 1.9.14 (269 commits): HID passthrough, per-game DXMT (saved global dxmt -> per-game wmtr=true), KosmicKrisp patches 0056-0098, libkrun 0018-0025. KK 0107: on M5 Pro (Apple10) Metal reports wrong residency for ShaderWrite sparse textures; read via read-only mirror texture. (src: https://github.com/Bil0000/steamac/pull/16)
- Mullion has MULLION_SYNC_INTERVAL=0..4 forcing D3D12 Present interval; games passing interval 0 ignore in-game Vsync. Only a rented-M1 step ran. (src: https://github.com/jdrly/mullion/pull/51)
- Mewgenics (Steam, OpenGL/SDL) fails "Could not create GL context" under Whisky; log shows only MoltenVK instance; unresolved. Not yet tested on CX/NotProton. (src: https://github.com/frankea/Whisky/issues/314)
- yaagl #725: Rosetta limited from macOS 28; Wine x86_64 runtimes need arm64/universal rebuild. (src: https://github.com/yaagl/yet-another-anime-game-launcher/issues/725)
- Search angle search/issues updated:>2d with plain "kosmickrisp", "crossover+d3dmetal" is still productive; "moltenvk+crash" is noise (AnyPS5, dependabot).

## Addendum 2026-11-16 23:37 (discovery round 2)
- Bourbon (imichaelnorris) PR #1: prebuilt wrapper with Wine 10.14 + DXMT 0.70; DX11/Vulkan work, DX12 unconfirmed. https://github.com/imichaelnorris/Bourbon/pull/1
- highball-db #1285 GTA IV (12210), M5, mode dxmt, DLL override dinput8=n,b, vcrun2022: locked 60 fps, rare black squares. https://github.com/gauthierpiarrette/highball-db/issues/1285
- highball-db #1286 Suicide Squad KTJL (315210), M1, d3dmetal on CX 26.3: hangs after shader compile, never reaches menu (HB_MVK_LENIENT_INTERFACES, HB_TSSHIM_ATOMIC64, HB_X87SIDECAR tried). https://github.com/gauthierpiarrette/highball-db/issues/1286
- mach9 (athei, zlib, mach9.app): already known; its issue tracker is mostly KosmicKrisp conformance (#63 barrier visibility, #79 zink depth bias).
- yaagl #775/#790 add ARM64 Wine runtime support (Rosetta retirement).
Search angle: api.github.com/search/issues q=<term>+updated:>3d found these; highball-db issues remain the best source of per-game M1/M5 reports.
