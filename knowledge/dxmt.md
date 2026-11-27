# DXMT (updated 2026-10-28)
3Shain/dxmt: D3D10/11 (and WIP D3D12) to Metal translation layer bundled in CrossOver 27 Preview and NotProton runners; FSR4 hooks into its winemetal.so.

## Current state
- Latest release v0.80 (2026-04-23); none since. Main newest 3b25259 (2026-10-27, d3d12 fix); other late commits d162ea4, a159fb3, 77be3b9 (d3d12 tessellation/airconv). Recent main: D3D12 tessellation pipeline, geometry shaders, WriteBufferImmediate, sm50_err double-free fix, winemetal memory-leak fixes; PRs #249, #252 d3d12/DXIL. No release contains the leak fixes (wait for v0.81/v1.0 or CrossOver's next bundle).
- Bundled build (CX Preview 20261015 and NotProton runner `notproton-fex-41073`, byte-identical): `v0.80-279-g8f06be3`, built 2026-10-14, ~main of mid-Sep..12 Oct (has ef11653 14 Sep, lacks 186a232 12 Oct, a148782 23 Oct). DLLs carry no version string; contain timestamp queries, nvapi UAV overlap, nvngx. Not older than v0.80.
- Decision 10-27: no swap to v0.80 (downgrade; installer patches winemetal.so for FSR4 hook; DLL/.so pair mismatch risk). Not built main.

## Known bugs and fixes
- #230 UE5 -dx11 assert (~18 s in, `FD3D11DynamicRHI::PollQueryResults` "GetValue() on an unset TOptional", e.g. Satisfactory): DXMT lets later EVENT query finish while earlier TIMESTAMP is S_FALSE, so GPU clock calibration fails 10/10. OPEN. 3Shain asked 10-26 if PR #251 fixes Satisfactory; no reply from us.
- PR #251 (commit 495e7f0b, option `coherentEventCompletion`): OPEN, no reviews. Bug: `case Tristate::True:` sets `coherent_event_ = false`, so only Auto works (Auto on for exe names like *-Win64-Shipping). Local fix `True` -> true.
- Verified locally (d3dprobe `calibrate`): bundled DXMT FAIL x10 on both runners. Built d3d11.dll (main 3b25259 + #251 + True fix): plain exe name no config FAIL; DXMT_CONFIG True OK attempt 0; exe renamed *-Win64-Shipping OK; PR as posted with True FAIL. `timestamp`/`queryorder` probes fine. Not tested in a real UE5 game.
- Workarounds (untried in game): launch UE5 with `-dx12` (needs D3DMetal 4; fails on stable 26.3 D3DMetal 3.0); or per-game d3d11.dll beside exe with WINEDLLOVERRIDES=d3d11=n,b.
- d3d11.dll-only swap looks ABI-safe: same 111 winemetal imports; winemetal.h/thunks unchanged since 3 Sep/13 Aug; dxgi_interfaces.h unchanged since June; only post-bundle interface change is d3d12-only. Not done: would bring ~40 untested main commits; CrossOver updates overwrite.
- Other open issues (10-28, none touched by recent main commits): #246 Texture3D UAV nonzero FirstWSlice fails (DayZ crash in texture cleanup; SnowRunner question unanswered); #244 `Steep` requires sample count 8; #228 Buffer<float3> over R32G32B32_FLOAT reads one float; #229 NV12/Media Foundation video + swapchain on desktop HWND (REFramework); #141 ANGLE SwapChain11 EGL_BAD_ALLOC (Steam CEF/Chromium black windows; 19 comments).
- Deadlock (NotProton #264): CX_GRAPHICS_BACKEND=dxmt gives audio but black screen.

## Local setup
- Scratch work ~/dxmt230: probe-bin (mingw-w64 build of d3dprobe), scratch bottles via CX_BOTTLE_PATH, dxmt-src/build (d3d11.dll only), patched DLL ~/dxmt230/scratch/patched/d3d11.dll. Never in user bottles.
- Build needs Homebrew mingw-w64, meson, ninja, DXMT CI Wine SDK (3Shain/wine v8.16-3shain wine.tar.gz, sha256 289c7f19...); stub LLVM path (LLVM only for winemetal.so).
- Installer hook: ~/mvk-perf-install.sh patches lib/dxmt/{x86_64,aarch64}-unix/winemetal.so (FSR4).
- Tracking: ~/claude-queue/WATCH.md; recheck task ran 10-28 (nothing changed).

## Open questions
- Does a real UE5 -dx11 game pass with the fixed DLL? When does CrossOver Preview bundle a DXMT newer than 8f06be3 (Preview Center needs user login)?
- Will 3Shain merge #251 / fix True?

## Key links
https://github.com/3Shain/dxmt/issues/230 UE5 timestamp assert
https://github.com/3Shain/dxmt/pull/251 coherentEventCompletion PR
https://github.com/3Shain/dxmt/releases releases (v0.80)
https://github.com/3Shain/dxmt/commits/main main commits
https://github.com/codeWonderland/neutron/tree/main/tools/d3dprobe repro probe tools
https://github.com/3Shain/wine/releases/download/v8.16-3shain/wine.tar.gz CI Wine SDK
https://github.com/3Shain/dxmt/issues/246 DayZ Texture3D UAV bug

See also: [dxmt-forks-d3d12](dxmt-forks-d3d12.md) (forks, OverPass tests, fiber probe).


See also: [dxmt-cx-probes-pr221](dxmt-cx-probes-pr221.md) (CX conformance tests, Halo MCC, pollquery, PR #221).

## Megabonk A/B 2026-10-29
Bundled DXMT vs main-3b25259 d3d11.dll (per-game override) on Megabonk in scratch bottle: both boot to menu-stage 75 s, identical logs, no crash. Unproven that override loaded (+loaddll not passed by CX wrapper; try a DLL-side log or file-open trace). Script ~/dxmt230/run-mb.sh. tf2mt runtime untried.

## SRV MipLevels=-1 GetDesc (willfaust PR #40) 2026-10-30
Not needed on our build (3Shain main 495e7f0, 10-26): InitializeAndNormalizeViewDescriptor (d3d11_resource_view_helper.cpp) already rewrites ~0 MipLevels by reference on finalDesc, which TextureSRV stores for GetDesc (device + dynamic paths). Probe tests/dxmt-srv-miplevels-probe.c (CreateSRV MipLevels=-1, MostDetailedMip 0 and 2) under CX Preview scratch bottle: bundled-pre221 and PR#40-patched both return 9/7 resolved = OK. So DS3 0xFFFFFFFF crash likely comes from a different path (e.g. fork-only code) or older DXMT; PR #40 harmless but redundant; reverted (backup ~/dxmt230/d3d11_resource.hpp.bak-pre-pr40). willfaust #41 (GS/TS arg loop) = upstream aadf0fb, present in our tree. #42/#43 perf flags not tested.

## Status 2026-11-04 (consolidated; per-run logs in archive/knowledge/dxmt-202611.md)
- PR #252 (DXIL part 5) merged 2026-11-02. PR #255 (DXIL part 6, "SM 6.0 mostly done") still OPEN, head 21ee46e3, updated 2026-11-04 10:51Z, no reviews.
- Latest release v0.80 (2026-04-23); no v0.81 found. main head 647b002. Project moving to LGPL, v1.0 planned.
- #253 Yakuza 6 crash: closed-by-redirect; also crashes under D3DMetal, likely not DXMT. #254 CreateSubresourceSurface off-by-one (cosmetic).
- No build, bottle, or SM6 test possible until #255 merges and a build exists. Next check 2026-11-11 (tasks/20261111-0900-dxmt-pr255-recheck.md).
- 2026-11-04 re-check: PR #255 still OPEN (head 21ee46e3, updated 2026-11-04T10:51Z, no merge). Latest release still v0.80 (2026-04-23). No build/test possible yet.
- 2026-11-04 (evening) re-check: unchanged (OPEN, head 21ee46e3, v0.80 latest). Re-queued for 2026-11-11.

## PR #255 merged: build at 6e69d0f, 2026-11-10 (lab, not run in a game)
- Source: https://github.com/3Shain/dxmt/pull/255 (MERGED 2026-11-09 15:10 +0800, merge commit 6e69d0f9429056c65de15445af7148d7f75c9876, "DXIL Shader, part 6"; 18 commits, all in airconv; PR text: "At this point Shader Model 6.0 is mostly done." Source: PR page via WebFetch, 2026-11-10).
- Build tree: ~/src/dxmt-pr255/src (clean clone pinned to 6e69d0f, submodules initialised). Build dir ~/src/dxmt-pr255/build-pr255. Copies of the outputs: ~/src/dxmt-pr255/dist/.
- Build recipe is from .github/workflows/ci.yml at 6e69d0f: meson 1.10.0 cross file build-win64.txt, Wine SDK https://github.com/3Shain/wine/releases/download/v8.16-3shain/wine.tar.gz, LLVM llvmorg-15.0.7 built for the native side (CI uses x86_64, llvm-darwin), CI passes Xcode 16.1 (we use Xcode 27.2).
- Needed on this Mac: (1) Apple Metal Toolchain component (`xcodebuild -downloadComponent MetalToolchain`, official Apple asset, 27B47). Without it airconv fails on the `metal` tool. (2) LLVM 15.0.7, not Homebrew LLVM 23.1.4: with 23.x, airconv fails (`llvm::Optional` missing, `enumerator_result` lvalue binding errors). (3) LLVM must be x86_64 (winemetal.so unix side links x86_64 libs; the arm64 LLVM build gave "symbol(s) not found for architecture x86_64").
- Options: -Denable_d3d12=true (default is false; d3d12 target is off in a plain build). Output: d3d10core.dll, d3d11.dll, dxgi.dll, d3d12.dll, winemetal.dll, winemetal.so (x86_64-unix).
- SHA-256 of built outputs: d3d10core.dll b7507a2f011e09db3d37df2993409199f5ac7b2782716e56ae90b75ed7128e1f; d3d11.dll c9451de902221a9ee23d1f2c79cb4e3a030ef7cff99685c64b0ee9541d9697e2; d3d12.dll bd26cc8b413bc06cfb32c7a3d569d1bd22f83b4b0a81d96d8c036bea3366e614; dxgi.dll 95d5cf594b3cc7527675e5c7a3d6ff19400a6754c24a818d441475bb2853af28; winemetal.dll 684203713733a5f1c3a15accba27f7ceec204ec9ba70f17ab466b4aad701b882; winemetal.so b52fa87815a0e29f82adff0cd911f0270a035b1e44161213301257855b43be4e.
- Runner: NOT changed. No file in any NotProton/CrossOver runner or bottle was replaced, so no backup was needed and knowledge/notproton-overlay.json is unchanged.
- SM6 test: NOT RUN. Reasons: (a) DXMT's D3D12 path is WIP and off by default; the PR touches airconv (DXBC to AIR), which D3D11 uses, so a D3D11 title does not exercise DXIL. (b) No D3D12 SM6 test program exists locally (~/src/dd2-d3d12-proxy adtest/captest only enumerate adapters; no dxc/DXIL shader). (c) DD2 is the pinned game and was not used for a test run. Result: "DXMT with SM6 not exercised", neither pass nor fail.
- Next: a small D3D12 compute test built with dxc (DXIL), run in a scratch bottle with WINEDLLOVERRIDES=d3d12=n and CX_DEBUGMSG=+loadorder,+module, to confirm the DLL path. Needs dxc on this Mac first.
