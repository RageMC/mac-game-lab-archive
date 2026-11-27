# Oct 30 finds (layer-level)
- UTM PR #8024 (virglrenderer+D3DMetal+MoltenVK bump): D3DMetal placed reserved textures with UAV access on sparse heaps; Metal silently drops shader writes there -> garbage geometry/GPU hangs (Subnautica 2). Fixed in D3DMetal build bundled with UTM. Suggests same class of bug for games using tiled/reserved UAV textures under GPTK; check DXMT/D3DMetal in CX26.3 for same (d3d12caps probe). MoltenVK: geometry shaders must fetch vertices with bound stride/format; variables named sampler/array failed to compile.
- UTM #7876: D3DMetal aborts in D3DMTexture::GetView (Metal validation rejects texture view) on D3D11 launch after ~20s shader compile (Civ V DX11, macOS 27).
- Wine macOS GlobalMemoryStatusEx returns only unallocated free pages (1-1.8GB, excludes inactive file cache) while D3DMetal reports big DXGI budget (ReSkate #402): games sizing pools from either can hang/oversubscribe. Workaround: clamp to DXGI card memory.
- Steam black window: winemac cannot show drawing from another process; fix is steamwebhelper --in-process-gpu --disable-gpu --no-sandbox (kurexi/wine-wrap #4 patch in kernelbase).
- FEX EAC (StonkGuy/FEX #35): SMC write fault restart mid-instruction uses SpillSRA with flags/AF already altered -> wrong state in self-decrypting code (EAC client). Root cause for Hell Let Loose EAC 210.
- CX26.3 layout: D3DMetal at SharedSupport/CrossOver/lib64/apple_gptk/external/D3DMetal.framework (not lib/). Third-party installers (fsr4-native-macos #15) mis-detect.
- cyder-wine-engine: builds CX26.3 (Wine 11.0) on macOS 27 with GStreamer; ext-window-style uninitialized in CX26.3 (backport wine 48e2d504, 6cfa941).
- Far Cry Primal: Ubisoft launcher/Steam handshake hang, works via Ubisoft Connect bottle (NotProton #272).

## Reserved/tiled UAV texture probe (2026-10-29, M1 Max, macOS 27.2, CX Preview 20261015, no game running)
Probe: ~/dxmt230/tiledprobe-src/d3d12tiled.cpp (exe in capsprobe-out/d3d12tiled.exe, outputs tiledprobe-out/). 256x256 R32_UINT, ALLOW_UNORDERED_ACCESS, CreateReservedResource + CreateHeap + UpdateTileMappings (all 4 tiles mapped), compute CS (cs_5_0 via D3DCompile) writes (x+y*256)^0xA5A5, copy to readback, verify all 65536 texels. Control = same on a committed texture. Run like d3d12caps (env backend switch, scratch bottle).
| Backend | Result |
|---|---|
| D3DMetal 3.0 (Preview's apple_gptk3, stand-in for stable CX 26.3; stable not installed) | committed PASS, **reserved PASS** (0/65536 mismatches, no device removal, TiledResourcesTier 2) |
| D3DMetal 4.0b3 (Preview default) | committed PASS, **reserved PASS** |
| DXMT | D3D12CreateDevice 0x80004002 (no D3D12 in this build) -> N/A |
=> UTM#8024's dropped-write bug does NOT reproduce on macOS D3DMetal for a simple fully-mapped 2D reserved UAV texture. Not covered: partial/unmapped tiles, 3D/array/mipped (packed mips) textures, tile-mapped UAV in the Subnautica 2 formats, virglrenderer/UTM path (the bug is probably in the UTM-bundled D3DMetal/venus path).
