# Satisfactory -vulkan: imagelog layer built, run not done (2026-11-17)
Source: https://github.com/TheSTouch/x86-64-Arm64-Port/tree/main/layers/imagelog (license NOASSERTION: local use only, never export; do not copy into public repo)
- Built x86_64 libimagelog.dylib (ad-hoc signed) + imagelog.json from imagelog.c with Vulkan-Headers vulkan-sdk-1.4.350.0 (build.sh minus replay/blocktexel tools). Installed: lab/526870/imagelog/.
- Use: VK_ADD_LAYER_PATH=<lab/526870/imagelog abs path> VK_INSTANCE_LAYERS=VK_LAYER_PORTKIT_imagelog MVK_CONFIG_LOG_LEVEL=2; log lines "imagelog:" on stderr (wine log). IMAGELOG=all logs every image; IMAGELOG_STRIP_BLOCK_TEXEL=1 drops BLOCK_TEXEL_VIEW_COMPATIBLE (experiment).
- NOT run: `game-lab.py can-run` refused (lab/PAUSE, user active, no 'Lab Screen'), Satisfactory (526870) not installed. Also APPROACHES.md 11-11 says -dx11 via D3DMetal already reached gameplay at 133 fps, so -vulkan is an alternative only.
- Not verified: that Wine's Unix side (Rosetta lane, x86_64) loads the layer under NotProton/Mullion; the layer only works on the Rosetta/x86_64 side, not FEX arm64 lane.

## 2026-11-17 12:45 run attempt: still not run
`game-lab.py can-run` refused again: lab/PAUSE exists, user active (4 min idle, need 20), no 'Lab Screen' display. Satisfactory (526870) not installed. No game launched, nothing to uninstall. Rerun when lab/PAUSE is lifted (resume steps in USER-CONTEXT.md).
