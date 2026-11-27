# vk-ngx-metalfx eval (2026-11-20, desk check only, nothing run)
- Repo https://github.com/nivogli/vk-ngx-metalfx (MIT, pushed 2026-11-19, no releases/issues). Parts: nvlayer (Vulkan layer faking NVIDIA 10DE/2704 + NVX stubs), ngxcore (nvngx.dll stand-in, mingw build, must be Authenticode-signed by any cert trusted in the prefix; _nvngx.dll must be absent), driver side = KosmicKrisp with MESA_KK_MFX=1 (Mesa Draft MR 46529, https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46529).
- Env: VK_LAYER_PATH, VK_INSTANCE_LAYERS=VK_LAYER_METALFX_nvidia_id, NVLAYER_NVX=1, NGXSTUB_MFX=1, NGXSTUB_RATIO, MESA_KK_MFX=1.
- Limits: private push-constant ABI, primary cmd buffers only, tested only Enshrouded on Mach9/M5 Pro/macOS 27.2.
- Our KosmicKrisp: grep -c MESA_KK_MFX = 0 in brew mesa 26.3.0, bcd-patches kk-retry out, and all Triptych/Madeira copies. NO MFX support anywhere. Brew mesa is stock.
- Needed: build Mesa with MR 46529 applied (patch brew mesa 26.3.0 or main + KosmicKrisp), then build nvlayer (macOS) + ngxcore (mingw-w64), self-signed cert trusted in a LAB prefix. Lab only; Enshrouded settings untouched (user's game, not a lab test target; use a lab DLSS-Vulkan game instead).
- Related: witcher3-gggmac-metalfx.md (DX12 route via D3DMetal NGX bridge; different path, D3DM_ENABLE_METALFX=1), nvmac-x87sidecar-metalfx-nov20.md.
