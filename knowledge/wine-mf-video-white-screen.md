# Wine/CrossOver media-video failures on macOS (white/black cutscenes) — 2026-10-30
- Symptom: UE4/UE5 game plays audio but video/cutscene/UI-movie surfaces are white or black (Atomic Heart; likely other Bink-less MF/H.264 games).
- Root causes found by meschc/atomic-heart-crossover-white-screen-fix (CX 26.2, M1 Pro; patches 64-bit winegstreamer.dll, bytes found by pattern, backup/restore):
  1. CrossOver hides NV12 output format on "Darwin" (hack) -> unhide.
  2. MF_SA_D3D_AWARE / MF_SA_D3D11_AWARE set to 0 so the game uses memory buffers, not D3D textures.
  3. output_plane_align 15 -> 0: 1920x1080 gets aligned to 1088, frame doesn't fit game buffer, decoder returns STATUS_BUFFER_TOO_SMALL -> white video.
- daydalek/ge-proton-macos-wine-poc: ports GE-Proton11-7's 64 media patches (FFmpeg-based winedmo, VMR7/VMR9 on macOS, quartz, WMP ActiveX embedding, WoW64 thunk fixes) onto Valve Wine and CrossOver Wine 26.3 source; also a WINED3DMETAL=0 per-program switch routing dxgi/d3d11/d3d12 to builtin wined3d, syscall small-int arg normalization (Steam YieldingConnect fix, upstream f43402c), i386 hotpatch prologue. Patch order: configs/crossover-patch-series.txt. Unverified by us.
- Use: if an owned game shows white/black movies, try the 3-byte winegstreamer patch on a COPY of the CX dll (script supports apply/restore) before wider media rebuilds.

## 2026-10-30 meschc patch_winegstreamer.py check-mode results (no DLL changed)
- Ran `python3 -I patch_winegstreamer.py check --app <copy>` on copies in ~/src/meschc-fix/app1..5 (originals untouched; no game running). Script is clean (3 one-byte patches: nv12 jne->jmp, D3D_AWARE/D3D11_AWARE 1->0, output_plane_align 15->0; only writes to the given --app path).
- Our NotProton runner / CrossOver Preview / d9mt engine x86_64 winegstreamer.dll (sha 3e3111ef..., CX 27.0.0.41073-fex): nv12 site MATCHES (1 hit), aware step FAILS ("found 0 pairs") so nothing would be patched. GUIDs are present in the file but no `mov r8d,0/1; lea rdx,[GUID]` pair, i.e. compiler codegen differs from CX26.2. Heroic GPTK wine: aware 0 hits. gamemac wine 10000073: nv12 0 hits (no Darwin hack).
- Our source (~/src/cxsrc/sources/wine/dlls/winegstreamer/video_decoder.c) has all three hacks: `is_macos()` "CW HACK 26265" (L584), SetUINT32 MF_SA_D3D_AWARE/D3D11_AWARE TRUE (L1680-81), output_plane_align = 15 (L1764). So the fix could be made in source or by manual byte offsets instead.
- Not applied: no owned UE4/5 game with white H.264 video in GAME-COMPAT (owned black/green cutscene games are DW Origins, Wo Long, KH titles; not shown to be this bug).
- daydalek/ge-proton-macos-wine-poc patches/crossover/crossover-26.3-media.patch replaces the GStreamer decoder with ffmpeg (winedmo) and removes video_plane_align from wg_transform; it has no "Darwin" hack. For NV12 with width/height %16 != 0 it uses MFCreateAlignedMemoryBuffer instead of 2D buffer. Different approach, not a drop-in diff of the plane-align hack.
