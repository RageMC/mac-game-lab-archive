---
type: tool
title: "Archive 1 of rosetta (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "notproton", "rosetta-part", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-20
sources: ["lab/2054970/APPROACHES.md", "oversee-sweep-starvation-nov10.md", "lab/1771300/APPROACHES.md", "lab/2322010/APPROACHES.md", "lab/2322010/SWARM.md", "gowr-showeula-nolaunch-nov13.md", "inbox/SPEEDUP-VERIFIED.md", "watch-recheck-nov16.md", "memory-fixes-sc-offline-carx-nov17.md", "new-finds-nov16-night.md", "ffxi-32bit-rosetta-x87-notes.md", "decanter-swingby-nov17.md", "swingby-patches-decanter-rules-nov17.md", "satisfactory-imagelog-layer-built-nov17.md", "https://github.com/LitHaxor/crossfree", "crossfree-mach9-launcher-nov17.md", "watch-recheck-nov17.md", "x87sidecar-rosetta-test-nov20.md"]
---
# "Archive 1 of rosetta (superseded and overflow)"

## Current
- [[rosetta-part]] - Part
- [[rosetta-part-2]] - Part (2)
- [[rosetta-part-3]] - Part (3)
- Setting ROSETTA_ADVERTISE_AVX=off improves game FPS, achieving 23.2 fps versus a 20.8 fps baseline (src: lab/2054970/APPROACHES.md)
- A/B test of Mullion 78509d7 vs ac4b287 under Rosetta showed ~1% FPS difference (inside noise), not adopted; MULLION_PIPELINE_ARCHIVE=1 stalls in shader compile. (src: lab/2054970/APPROACHES.md)
- M1 (Apple7) has no 64-bit atomic min/max; Apple8+/Apple9 do (src: oversee-sweep-starvation-nov10.md)
- ROSETTA_ADVERTISE_AVX=1 was queued for testing on 2026-11-11 22:50 (src: lab/1771300/APPROACHES.md)
- On 2026-11-12 at 19:13, an auto‑sweep queued a stacked test of ROSETTA_ADVERTISE_AVX=1 and ROSETTA_ADVERTISE_AVX=0. (src: lab/2322010/APPROACHES.md)
- On 2026-11-12 at 20:21, an auto‑sweep queued a stacked test of ROSETTA_ADVERTISE_AVX=1 together with D3DM_ENABLE_METALFX=1, DXMT_ENABLE_NVEXT=1, DXMT_METALFX_SPATIAL_SWAPCHAIN=1, CX_GRAPHICS_BACKEND=dxmt, and DXMT_SHADER_CACHE=0. (src: lab/2322010/APPROACHES.md)
- Switching the tool from  to `notproton‑rosetta` provides a more stable x86‑64 environment on Apple Silicon, albeit with a performance hit. "Rosetta 2 can sometimes provide a more stable x86‑64 environment on Apple Silicon, albeit with a performance hit." (src: lab/2322010/SWARM.md)
- Rosetta 2 translation is useful as a last‑resort sanity check when other backends fail. (src: lab/2322010/SWARM.md)
- ROSETTA_ADVERTISE_AVX defaults to 1 in the Rosetta tool  (src: gowr-showeula-nolaunch-nov13.md) (src: gowr-showeula-nolaunch-nov13.md)
- Rosetta tool uses a separate AA64 prefix located at pfx.aa64-20261112-170344 for game 2322010. pfx` (the aa64 one was moved to pfx.aa64-20261112-170344 for the Rosetta tool)." (src: lab/2322010/APPROACHES.md)
- The Rosetta prefix is seeded on the next launch, triggering Steam's install script again. (src: lab/2322010/APPROACHES.md)
- Rosetta 2 translates x87 instructions slowly; x87sidecar hooks Rosetta's translator to convert x87 to native ARM64, boosting fps from 37 to 100 in BO2 Zombies and eliminating frame drops in heavy CPU moments (src: inbox/SPEEDUP-VERIFIED.md)
- AVX advertising through Rosetta 2 as a default env/flag so games that check for AVX stop crashing on launch (src: inbox/SPEEDUP-VERIFIED.md)
- AVX support landed in macOS 15.0 (beta 2024); games that need AVX require macOS 15+ (src: inbox/SPEEDUP-VERIFIED.md)
- MacGameFix includes an FH6 Rosetta pacer (MGF_FH6_ROSETTA_PACER) as of 2026-11-17 (src: watch-recheck-nov16.md)
- Apple Silicon uses 16 KB pages while Rosetta 2's guest x86_64 uses 4 KB commits, each rounded to a host page; a 21 GB guest heap consumes 35–50 GB physical RAM. (src: memory-fixes-sc-offline-carx-nov17.md)
- (DYLD_INSERT, WINEGRID=1) redirects mmap/munmap in ntdll.so into 128 MB named memory objects, cutting a 21 GB heap to ~19 GB and total need from 44–59 GB to 26–33 GB. "Fix  (DYLD_INSERT) redirects mmap/munmap in ntdll.so into 128 MB named memory objects (WINEGRID=1): 21 GB heap -> ~19 GB. Needed 44-59 GB -> 26-33 GB." (src: memory-fixes-sc-offline-carx-nov17.md)
- ROSETTA_ADVERTISE_AVX=1 is used on the launcher path for Star Citizen under Rosetta on M4 Pro. (src: memory-fixes-sc-offline-carx-nov17.md)
- The page-rounding memory bloat affects any 64 GB-class memory-hungry Rosetta game. (src: memory-fixes-sc-offline-carx-nov17.md)
- Rosetta is limited starting with macOS 28, requiring Wine x86_64 runtimes to be rebuilt as arm64/universal. (src: new-finds-nov16-night.md)
- yaagl adds ARM64 Wine runtime support, effectively retiring Rosetta for Wine on Apple Silicon. (src: new-finds-nov16-night.md)
- 32-bit D3D games on Apple Silicon may hang or crash under Rosetta 2 due to WineHQ bug 60494; PortKit uses a  that detects "VirtualApple" and uses a longer far-call thunk. (src: ffxi-32bit-rosetta-x87-notes.md) (src: ffxi-32bit-rosetta-x87-notes.md)
- FFXI DLLs lacking PE NX_COMPAT can trigger process-wide NX-off behavior under Rosetta, leading to high page fault rates;  is a potential fix, though it was a no-op in CrossOver Preview 20261015. (src: ffxi-32bit-rosetta-x87-notes.md) (src: ffxi-32bit-rosetta-x87-notes.md)
- <Rosetta 2 supports D3D12 feature level 12_2, shader model 6.6, and resource binding tier 3 for Windows games on Apple Silicon> (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta's translation cache is managed OS state bound to the signed executable's identity; wiping it or modifying the binary is not a sound repair — obtain an intact build and verify its signature instead. (src: inbox/SPEEDUP-VERIFIED.md)
- Decanter offers a per‑game runtime/renderer chooser, recommending WineD3D for video when D3DMetal lacks ID3D11Multithread.  (src: decanter-swingby-nov17.md)
- Decanter suggests Unity 6 games (il2cpp load failure) only run on the DXMT backend.  (src: decanter-swingby-nov17.md)
- DXVK 2.x/3.x require Vulkan 1.3 features that MoltenVK lacks, making DXVK 1.10.3 the default Vulkan choice for Apple Silicon. (src: decanter-swingby-nov17.md)
- Swingby Wine includes Rosetta-aware wow64cpu and ntdll executable-memory patches relevant to 32-bit Rosetta x87 work. (src: decanter-swingby-nov17.md)
- The Swingby wow64cpu patch was verified on 2026-11-17 to already be present in CX27 wow64cpu. (src: decanter-swingby-nov17.md)
- The Swingby delay-IAT ntdll patch is absent from the current setup and marked low priority. (src: decanter-swingby-nov17.md)
- Imagelog Vulkan layer (built x86_64 libimagelog.dylib with Vulkan‑SDK 1.4.350.0 on 2026‑11‑17) only functions in the Rosetta/x86_64 translation lane and fails on the FEX arm64 lane (src: satisfactory-imagelog-layer-built-nov17.md)
- Setting VK_ADD_LAYER_PATH to the imagelog layer path enables Vulkan image logging for Wine under Rosetta imagelog:\" on stderr (wine log)." (src: satisfactory-imagelog-layer-built-nov17.md)
- FEX performs x86/x64‑to‑arm64 translation without using Rosetta.  (src: https://github.com/LitHaxor/crossfree) (src: crossfree-mach9-launcher-nov17.md)
- crossfree wraps athei/mach9's signed arm64 Wine, avoiding Rosetta translation.  (src: https://github.com/LitHaxor/crossfree) (src: crossfree-mach9-launcher-nov17.md)
- MacGameFix commit #94 introduces Rosetta stop feedback number FB25605182 (src: watch-recheck-nov17.md)
- x87sidecar (x87 -> AArch64 JIT hooked into Rosetta) sped a 64-bit PE x87 test 17x (10.06 s -> 0.59 s) under the CX 27 fex runner, but gave no gain on a 32-bit PE under the same runner (wow64cpu); nvmac reports 20->45 fps on 32-bit FalloutNV with Sikarugir Wine 10.0, so 32-bit is not shown unsupported, only not working on this runner yet. (src: x87sidecar-rosetta-test-nov20.md)

## Superseded
- [superseded 2026-11-20 oversee] x87sidecar provides a fast x87-to-AArch64 JIT for Rosetta, accelerating floating-point emulation used by Wine (too general: 32-bit PE showed no gain on the CX 27 fex runner). (src: inbox/SPEEDUP-VERIFIED.md)

## Sources
- Main page: [[rosetta]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[i64-atomics-apple7]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta-part]] [[rosetta]] [[shader-compile]]
