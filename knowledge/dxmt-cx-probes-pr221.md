# DXMT probe results & PR #221 (split from dxmt.md 2026-10-29; see dxmt.md for core state)
## Wine conformance tests on CX Preview 20261015 (2026-10-28, scratch bottle ~/dxmt230/scratch/bottles-cx/probe, Rosetta x86_64)
- Source: https://gitlab.winehq.org/wine/wine/-/jobs/artifacts/master/raw/winetest64.exe?job=build-daily-winetest (test.winehq.org/builds/*.exe is 404; page links to GitLab). sha256 27b4cf41…83ee, 87 MB, PE32+. Extract: `wine winetest64.exe -x 'Z:\path'` -> 332 *_test.exe in ~/dxmt230/wt-run; runner ~/dxmt230/scripts/wt.sh; logs ~/dxmt230/wt-out. d3d9/ddraw need a subtest name arg.
- Default backend (D3DMetal): dxgi 22 fails, d3d11 5, d3d10core 0 (112 skipped), d3d9 stateblock 0, ddraw d3d/refcount 0. d3d9 device 25 / d3d9ex 24 / visual 13, ddraw1/2/4/7 80-120 each: dominated by screen size 1920x1080 never changing (winemac ignores SetDisplayMode/fullscreen resize) = macOS-driver lead, not DXMT. dxgi leads: dxgi.c:1183 hr 0x887a0004 (UNSUPPORTED), 4138 QI returns 0 not E_NOINTERFACE, 5986 EnumAdapters returns same instance, factory refcount leaks (4153/7732) = D3DMetal dxgi.
- DXMT backend (CX_GRAPHICS_BACKEND=dxmt): dxgi 2 fails (dxgi.c:1186 hr 0x887a0002 NOT_FOUND; log `DXGIFactory::EnumWrapAdapter: not implemented`), d3d11 58, d3d10core 34: top = QI returns E_NOINTERFACE (0x80004002) where 0 expected, refcount 1 vs >=2 (device/context refcounting), unexpected hr 0. Leads for DXMT d3d11/d3d10 interface/refcount semantics.
- Not done: diff vs upstream results (test.winehq.org has no macOS column; Linux baseline would be needed), d3d10_1/d2d1/dwrite, per-test triage of the 58.

## Halo MCC (Reach) DXMT 0.80 crash — issue check (2026-10-28)
- User does not own/have Halo MCC installed locally (no steamapps/976730), so no repro done.
- GitHub search of 3Shain/dxmt (halo, master chief, MCC, reach, 976730): no Halo MCC issue. Only #229 (NV12/Media Foundation, REFramework) mentions Halo/MCC in passing (likely video-playback related, unverified). Nightport GAMES.md is the sole source of the Reach crash claim; no public trace exists.
- Possible lead: Reach uses Bink/WMF video + D3D11 features; if reproduced, file with `DXMT_LOG_LEVEL`/Wine crash log. Not filed (no public posting allowed).
- Correction: #229's Halo mention is only 'No regressions measured in Halo MCC' on v0.80 with NV12 patches — not a Reach crash report; implies MCC launches on DXMT 0.80 for that tester.

## UE5 pipelined-poll probe `pollquery` (2026-10-29, scratch bottle bottles-cx/probe, CX Preview 20261015)
- No free UE5 -dx11 game used: only itch.io demos (untrusted exes, big, UE5 defaults to DX12 so -dx11 often absent; Epic launcher needs account). Instead added `pollquery` mode to ~/dxmt230/probe-src/d3dprobe.c: 3 frames in flight, each disjoint+timestamp+event, FIFO DONOTFLUSH polling, flags event-done-before-timestamp/disjoint ready (S_FALSE). Binary ~/dxmt230/scratch/pq/d3dprobe64.exe.
- Results: bundled DXMT FAIL (frames 3/11/23.. event done, timestamp S_FALSE); patched d3d11.dll plain name FAIL; patched + `d3d11.coherentEventCompletion = True` OK 0/131 violations; patched with exe named *-Win64-Shipping OK 0/138. Matches `calibrate` results; still not validated in a real UE5 game.
- Source for UE sequence not found online (searched PollQueryResults); only MS disjoint docs.

## Update 2026-10-29: PR #221 / issue #220
- #221 merged to main 2026-10-06 (e40c9d7, v0.80-261); no release after v0.80. Bundled DXMT in CX Preview, NotProton runner and Mullion (all "v0.80-279-g8f06be3") still FAIL the Tex2D->Tex3D copy probe (~/dxmt230/copy3d-src/copy3d.c, run via scripts/run-copy3d.sh <label> 1 <dir>); main build and nothing else passes; pre-#221 build (68af85e, worktree ~/dxmt230/dxmt-pre221) fails identically. Unity URP game test not done.
- Gotcha: with CX_GRAPHICS_BACKEND=dxmt alone the probe used DXVK; need WINEDLLOVERRIDES=d3d11=n,b with the DXMT d3d11.dll beside the exe.
https://github.com/3Shain/dxmt/pull/221 https://github.com/3Shain/dxmt/issues/220

## mullion-origin-221 (2026-10-29)
CX Preview/NotProton "v0.80-279-g8f06be3": commit 8f06be3 is not in upstream 3Shain/dxmt (no branch has 279 w/ that hash; main@279 = c9126a7) -> CodeWeavers-side/unpublished tree lacking #221 (e40c9d7). Mullion v0.4 forked 7c8dee1 (16 Sep, pre-#221) with own mullion::MTLD3D11* core + D3D12, so main's d3d11.dll can't be dropped in; needs cherry-pick of #221 by its author. Details in ~/src/GAME-COMPAT.md.
