# FEX self-modifying-code pitfalls, Battle.net arm64 flags, winemac cursor DPI (2026-11-17, round b)

## FEX (x86-on-arm64 inside Wine, athei/wine arm64-patched) and code writes
- Under FEX, a store to the page of code being executed makes the emulator re-run part of a block. SAGE-Unlocked (BFME II) saw game logic run 3x too fast (15 vs 5 ticks/s) because per-frame stub variables lived on the executing code page; fix = put variables on a separate RW page. (src: https://github.com/TheeHorse/SAGE-Unlocked/pull/39) Relevant to any patch/trainer/launcher that writes data beside code (FFXI notes: knowledge/ffxi-32bit-rosetta-x87-notes.md).
- WriteProcessMemory with only VM_WRITE|VM_OPERATION|QUERY rights (no PROCESS_ALL_ACCESS) left the target's FEX running stale code; fixed in athei/wine arm64-patched ("ntdll: Run x86 code through FEX on arm64 macOS"), smoke test cross_process_smc. Matters for injectors/overlays/DRM-free mod loaders on FEX path. (src: https://github.com/athei/mach9/issues/136)

## Battle.net / Chromium launchers on arm64 Wine 7.0 (MetalSharp-Wine)
- Wine patch 0166 gives every Chromium browser software-render args (--disable-gpu --use-angle=swiftshader...), which broke Battle.net on arm64 build (log: err:vulkan:vkCreateBuffer Exception 0xc0000005 in Unix call). Fix PR #54: Battle.net rule back to `--in-process-gpu` only. Not tested with real Battle.net; causation inferred. Same family as MaPC upc.exe flags (anno117 note). (src: https://github.com/metalsharp/MetalSharp-Wine/pull/54)

## winemac / presentation
- hadron wine patch 0056: Retina-mode cursors loaded from resources are 96/DPI points per pixel (hourglass was 2x Mac pointer at 192 DPI); game-built cursors (CreateIconIndirect) unchanged. (src: https://github.com/Broyojo/hadron/pull/175)
- mtld3d (athei, D3D9->Metal Rust): letterboxed fullscreen modes (aspect != screen) present composited, not direct; only screen-aspect modes get direct-to-display. Pick screen-aspect fullscreen mode for lowest latency. (src: https://github.com/athei/mtld3d/issues/1230) Native no-Wine d3d9 host exists via portal2-recomp request (src: .../issues/1193).

## Wrapper bug reports
- WineForge 0.6.0.8/9 (Wine 11.21/11.22): wineboot SIGSEGV in ntdll unix server.c init_thread_pipe (weak _pipe2) on macOS < 27; macOS 27 ok. (src: https://github.com/Alien4042x/WineForge/issues/24)
- highball-db #1287 Shadow of War (356190), M1 base, CX 26.3 engine, DXMT: 63 fps auto config, minor texture flicker; D3DMetal black-screens, DXMT needed; Wine 11 fixed DualSense. (src: https://github.com/gauthierpiarrette/highball-db/issues/1287)
