# Genuine EAC on Mac via patched FEX in a libkrun guest (2026-10-29)
- Why Valve's/stock FEX fails EAC: EAC launcher injects with ptrace and relies on exact Linux signal/proc behaviour; stock FEX 2610 fails ptrace-inject (hang), signal-mask, signal-regs tests.
- StonkGuy/eac-arm64-emulation-poc: 50+ FEX patches (tag eac-2610.3 in StonkGuy/FEX) fix this; tests in eac-tests/. Only VRChat (EAC 301 "loaded in-game") on an M2 Air tested, 2026-10-08.
- macOS route = steamac fork (libkrun on Hypervisor.framework, Valve ARM64 SteamOS guest, Steam's FEX tool swapped). Hardware TSO works in the guest, 4KB pages. Costs 8 GiB RAM for VM (9-10 GB use on 16 GB Mac).
- Graphics in guest: DXVK->Venus->KosmicKrisp (29-44 fps VRChat) vs DXMT over virtio-gpu context (76-78). Star Swarm 102 vs 59 fps; Unity HDRP SpaceshipDemo hangs GPU on Vulkan path, runs 47fps on DXMT. DXMT lacks D3D11 stream output (Superposition black shadows).
- Limits: only EAC (not BattlEye/Denuvo AC); account-ban risk; GPU-bound, power-limited on fanless M2. Candidate for M1 Max: untested; an owned EAC game test would be the next step.
- Relevance: only known route to genuine EAC on Apple Silicon; NotProton/CX can't do ptrace-faithful FEX on macOS natively. Open question: can the signal/ptrace fixes be upstreamed to macOS-native FEX (no ptrace there anyway).

## M1 Max trial status (2026-10-29)
- Not run. Owned Steam games (7: Terraria, Necesse, tModLoader, Geometry Dash, Enshrouded, AION 2, 228980 redist) include no EAC title on Linux/Proton. VRChat is free but the test needs a throwaway Steam account, which an unattended run cannot create (account change = forbidden) and EAC ban risk applies to the main account.
- Needs the user: a throwaway Steam account (with VRChat), then: install steamac v1.9-eac.1 DMG in a scratch dir, DXMT path, 8 GiB guest, run VRChat, record EAC result 301 + fps vs CrossOver. M1 Max host pages are 16KB vs guest 4KB: unverified for libkrun.
