# WineForge / WFDXCompat / USync, KosmicKrisp forks, krun-gaming (2026-11-15)
- WineForge 0.6.0.9 (Wine 11.22, D3DMetal+Rosetta focus) keeps CodeWeavers patch IDs visible; native fullscreen needs macOS 27 SDK. (src: https://github.com/Alien4042x/WineForge)
- WFDXCompat: PE shim DLLs forwarding to D3DMetal; adds NV12 (R8+RG8 facade) + Agility SDK activation, fixes UE media black video/stalls; D3D11 companion adds ID3D11DeviceContext1 ctx-state, GDI IDXGISurface, D3D10 bridge (Rockstar launcher). Test idea: UE games with video under NotProton D3DMetal. (src: https://github.com/Alien4042x/WFDXCompat)
- USync 6: shared-memory sync with os_sync_wait_on_address; alternative to msync, testing status, Wine 11.22 only. (src: https://github.com/Alien4042x/USync)
- procrastinine/maclauncher-kosmickrisp: KK fork adding Vulkan features needed by DXVK/vkd3d-proton; README says Khronos deprecated MoltenVK in favour of KK. Metal 4 / macOS 26+. (src: https://github.com/procrastinine/maclauncher-kosmickrisp)
- krun-gaming: Hypervisor.framework microVM, Proton 11 ARM64 + FEX, Venus->KosmicKrisp; D3D11 ok, vkd3d-proton 554/588 tests; prototype on M1 Pro. (src: https://github.com/michaellocher/krun-gaming)
- Hadron (NotProton fork building open Wine runtimes) is the base of squark (MSFS 2024); Highball arm64 + KK passes D3D12<->D3D11 shared texture tests. (src: https://github.com/nheisterkamp/Hadron, https://github.com/jason5545/squark)
- Open: none verified on this Mac; DD2 relevance: KK build as DXVK/vkd3d alternative to D3DMetal only if D3DMetal FSR3 crash (Mullion #238) blocks.
