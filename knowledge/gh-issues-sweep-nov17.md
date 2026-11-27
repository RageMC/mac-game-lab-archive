# GitHub issues sweep 2026-11-17
- Playport #76 (https://github.com/playportdev/playport/issues/76): x64 exe with chars 0x23 (RELOCS_STRIPPED + DYNAMIC_BASE, mingw-built Ren'Py launcher) is mapped by the scan then refused -> c0000018 in 12 ms. Likely hits every Ren'Py game on any loader that must relocate an image not at its base; check our Wine handles stripped-reloc images when base 0x140000000 window is taken.
- Soju #93 (https://github.com/BCD1210/soju/issues/93): 5.1/7.1 xaudio2 games on stereo Mac: FAudio mastering voice keeps 6ch, winecoreaudio gives HAL 6ch bitmap layout, centre channel lost. Engine v1.8 patches fix CX engine only. Relevant to Skyrim SE etc. in our NotProton audio.
- MoltenVK #2054: Detroit: Become Human crashes on startup (null deref +0xc0 in Vulkan driver DLL); not yet analysed. Candidate for KosmicKrisp/DXMT-vk comparison.
- mach9 #91: KosmicKrisp intermittent 64-bit atomic RMW in fragment shader (known KK conformance gap).

## Check results (2026-11-17, no game running)
- Playport#76 (src: https://github.com/playportdev/playport/issues/76): mingw x64 exe with RELOCS_STRIPPED + DYNAMIC_BASE (characteristics 0x27) loads and runs in NotProton crossover-27.0.0.41073-fex (probe bottle), mapped at preferred base 0x140000000. Case where the base is already taken (forced relocation) NOT tested. Test: relocs-stripped-x64-loads.
- MoltenVK#2054 Detroit (src: https://github.com/KhronosGroup/MoltenVK/issues/2054): SKIPPED, game not owned/installed (not in Steam localconfig).
- Soju#93 xaudio2 centre-channel (src: https://github.com/BCD1210/soju/issues/93): SKIPPED, Skyrim SE (489830) not installed (only a localconfig stub) and a ~12 GB install is not justified; needs a 5.1 test exe with WINEDEBUG=+xaudio2 instead. No test line added (nothing verified).
