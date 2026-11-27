# Static recompile ports and DXMT game forks (researched 2026-11-17)

## Static recompilation (not Wine)
- bo2-mac (https://github.com/adrbn/bo2-mac): BO2 x86-32 Windows -> ARM64 macOS via Remill lifter -> LLVM 17; D3D11 -> Metal renderer. README claims on M1: campaign 51-60 fps, Zombies 57-60, MP vs bots 53-60. Built from user's own Steam copy. Not a Wine fix; lab does not patch game binaries.
- diablo-2-macos (https://github.com/Joshspeakman/diablo-2-macos): D2 1.14d recompiled to arm64, Metal + Core Audio, Glide/3dfx renderer on Metal (beta 4). Sibling of dungeon-siege-macos and dungeon-siege-2-macos.
- Use: a pipeline reference only (how Remill/LLVM lifting and D3D11->Metal are split). Open question: whether any part (renderer shim) applies to Wine/DXMT.

## DXMT game forks
- SoulCalibur VI DXMT patches (https://github.com/foobisdweik/SoulCalibur-VI-DXMT-Patches): DXMT fork based on Mullion, plus dinput8.dll hook (sc6vrr.ini), tessellation/frame tooling, Game Mode, dxmt-swap.sh. Targets CrossOver Preview. Open: which fixes are generic DXMT vs SC6-only.

## Open questions
- Does DXMT maxTessFactor / frame-cap approach in the SC6 fork generalise? (see SOURCES.md 2026-11 DXMT entries)
- Are these recompile ports legitimate upstream references for the lab, given the rule against patching game binaries? Treat as learning only.
