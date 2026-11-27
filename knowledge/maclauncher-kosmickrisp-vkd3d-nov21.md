# MacLauncher KosmicKrisp: vkd3d-proton D3D12 path (2026-11-21)
Sources: github.com/procrastinine/maclauncher docs/runtimes/KOSMICKRISP.md; github.com/programmer1o1/borealis-fex-fix; maclauncher-builds releases (MCLv13 11-19, v14 11-19).
- Upstream KosmicKrisp (Mesa/LunarG, Vulkan 1.4 conformant on M1-M5, macOS 26+, Metal 4) and MoltenVK cannot create a vkd3d-proton device. MacLauncher's adapted KK adds the missing features, so D3D12 runs via vkd3d-proton in CrossOver/Sikarugir/WineCX (FL12_1, SM6.8 in performance mode) — an alternative to D3DMetal.
- KK_EMULATION=performance,+depth_bounds (software on M4, native M5), +ray_tracing (compute emulation, slow). Not conformant (own product).
- Deferred background compute-pipeline builds + Mesa cache reduce stutter.
- borealis-fex-fix installs it by replacing libMoltenVK.dylib with a shim (hash-verified original) in CX Preview 27.0.0.41073 ARM64 and NotProton FEX; update/reimport reverts it. Tested only on M4 (Project Borealis Prologue, needs -DP=Windows_Performance; default profile hit a Metal command queue timeout).
- Open: effect on M1 Max (Apple7/8 family: depth bounds software), perf vs D3DMetal/MoltenVK on a Vulkan/DXVK game. Must go through overlay (never overwrite libMoltenVK of user's mvk-perf agent); lab-only test.
