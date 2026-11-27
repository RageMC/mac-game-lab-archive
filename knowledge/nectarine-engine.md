# Nectarine (Reedo22) — measured Wine/backend data, 2026-10-30
Alpha 0.1.0, macOS 27 only, tested on M1 Pro. Wine from Valve Proton branch + patches (patches/: dxvk, moltenvk, spirv-cross, proton-wine-macos.patch, dxmt). Per-process backend: D3DMetal first, on GPU fault next launch DXMT, then DXVK. D3D9 → DXVK/wined3d.
## Numbers (docs/RESULTS.md)
- D3DMetal 1.6–10x faster than DXVK on Unity D3D11 games (Long Drive 59.9 vs 5.6 fps). DXMT ~33% faster than DXVK in GravityMark D3D11. Satisfactory UE5 D3D11 ~47 fps medium (D3D12 slower: Nanite/VSM).
- Wine d3d11 suite: DXVK 4.48M pass/5.3k fail; D3DMetal 514k/5.4k/33 crash; DXMT 175k/10.5k/22 crash. vkd3d-proton d3d12: D3DMetal 290k fail vs vkd3d+MoltenVK 122k fail.
- Defects: DXMT cube-map array wrong slice; DXVK D3D9 RESZ loses device, signed formats wrong; D3D12 indirect exec state, depth readback/MS resolve formats; D3DMetal stale data after tiled remap, ROV wrong, CPU-signalled fence waits violated.
## macOS-specific Wine fixes (general, reusable)
- recv into write-watched memory loses TCP data (macOS dequeues before copy); refused-connect reconnect forever fails; send/recv on unconnected TCP hangs; CoreAudio hang from unresponsive mic; inotify via kqueue; msync.
- GPU-fault guard stops game before macOS GPU watchdog freezes desktop.
## Use
Compare patches/ against NotProton/CX26.3 Wine for socket/audio fixes (multiplayer hangs). Related wrappers: Cellar (CX26.3+DXMT+D3DMetal), Flasks, MetalSharp.

## Patch review vs CX26.3 Wine 11.17 (2026-10-30, scratch only: ~/src/nectarine-review/{repo,scratch})
- Wine: proton-wine-be-unified/0004 (socket semantics) + 0005 (3 socket hangs: unconnected send/recv, recv into write-watched mem [ntdll/unix/virtual.c+server/sock.c], reconnect after refused connect) apply CLEAN to ~/src/cxsrc/sources/wine (none already present). Compile OK (server/sock.c, ntdll/unix/socket.c, virtual.c, ws2_32/socket.c, protocol.c) via compile_commands.json w/ scratch path. NOT runtime-tested.
- 0001 coreaudio unresponsive-capture probe: coreaudio.c hunk applies; protocol/handler hunks in same patch are Proton-branch regen noise, skip them. Compile unverified (mmdeviceapi.h not generated in build64).
- inotify-over-kqueue: not a patch; bundled libinotify in repo/components/inotify, build with CPPFLAGS=-I<repo>/components/inotify so HAVE_SYS_INOTIFY_H is set. Our server/fd.c has only the kqueue fd-watch, no inotify.
- MoltenVK-enshrouded: moltenvk-robust-buffer-access needs spirv-cross-robust-buffer-access.patch (we have no robust_buffer_access in SPIRV-Cross; SPIRV-Cross patch fails on spirv_msl.hpp:341 context) and its Cereal-size hunk (7->6) is stale (our tree already says 6). Manual port needed. moltenvk-query-event-availability fails only in MVKCommandBuffer.mm:1554 (rest applies with offsets); replaces our _availability/DeviceAvailable scheme with MTLSharedEvent-based MVKQueryAvailability: invasive, only useful if timestamp-query stalls seen.
