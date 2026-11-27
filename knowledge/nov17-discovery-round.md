# Discovery round 2026-11-17 (research worker)

- Wine-from-source on Apple Silicon (idrewsomeshapes blog, https://idrewsomeshapes.ca/posts/2025/12/building-wine-from-source-on-an-m2-mac): an arm64 Homebrew build of Wine gets "zsh: killed" on Steam; fix is an x86_64 Rosetta shell with x86 Homebrew, Gcenx configure flags (--enable-archs=i386,x86_64, --without-x, --with-coreaudio, --with-vulkan). Vulkan swapchain fails with VK_ERROR_OUT_OF_HOST_MEMORY (MoltenVK #1650, workaround belongs in the app).
- Wine on macOS for Windows-on-ARM binaries (Apple forum 841302): Apple DTS says macOS 26.4 adds os_set_custom_x18_abi_enabled (https://developer.apple.com/forums/thread/841302). Open: JIT/W^X mixed pages, TEB at 0x7FFE0000 below 4 GB. Background only.
- CS2 on D3DMetal 4 (https://github.com/sembsa/cs2-macos-d3dmetal, M5 Pro, macOS 27.2, 2056x1329): DXMT 23.0 fps, D3DMetal 4 D3D12 defaults 7.0, recommended 29.4. Game ships D3D11; the shim proxies d3d11.dll. XeSS3 default costs ~117 ms/frame. One machine only.
- RE2 Remake DX12 RT under D3DMetal crash (Sikarugir #178, https://github.com/Sikarugir-App/Sikarugir/issues/178): fixed by Template-1.0.8 (Gcenx, closed 2026-02-15).
- Open question: sub-HD fullscreen modes break games on Apple Silicon (WineHQ wine-bugs report seen via WebSearch; the mail.winehq.org link did not resolve from here, so the thread is unverified).
