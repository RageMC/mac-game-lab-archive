# GPTK 4.0b3 re-release check (2026-11-20)
- Lab copies (CrossOver Preview.app lib/apple_gptk and notproton runner crossover-27.0.0.41073-fex lib/apple_gptk): version.plist 4.0b3, BuildVersion 1, D3DMetal sha256 a64950e8324cec32c9a442daa1fafd03823bd199fdd84fee5c73679b5fe86660. Manifest's new build: b16aab78127dcf6dbbaba4cfaf8120b96c90ee7b31a48be8599847932a4931e1. So the lab has the OLD build. Info.plist hash (26e31668...) is identical in both, so only version.plist/BuildVersion and binaries differ.
- apple_gptk3 dirs are GPTK 3.0 (unrelated).
- New build is only obtainable from Apple's developer download (needs sign-in); the PR's installer script just opens that URL. Not fetched. No wine was running (pgrep clean).
- Overlay entry gptk-4.0b3-build2-d3dmetal added (cxp_everything: runner-only, CrossOver.app patching forbidden). Backup of overlay: /tmp/notproton-overlay.json.bak-gptk.
- Src: https://github.com/dmuiX/pioneers-of-pagonia-on-macos/pull/2 (manifest scripts/gptk-4.0b3-SHA256SUMS, install script; PR head is lejando/pioneers-of-pagonia-on-macos dcf2897)
