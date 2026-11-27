# SiliconScope eval (2026-11-11)
Repo: https://github.com/kennss/SiliconScope (MIT, Developer ID signed+notarized; site https://siliconscope.calidalab.ai/). Cask: `brew install --cask siliconscope` (4.8.1, auto-updates via Sparkle).
- Fit: no account, no paid service, no sudo, no piracy. Reads IOReport/SMC/HID (private APIs), no powermetrics.
- Tested: `/Applications/SiliconScope.app/Contents/MacOS/sscope-cli --sensors` ran sudoless on this M1 Max: per-cluster CPU %/MHz, GPU % and MHz, memory bandwidth split (cpu/gpu/media/ane/total GB/s), RAM/swap, SMC temps (GPU/CPU/mem), fans, top processes. Idle: total BW 9-21 GB/s, GPU 0-30% @389 MHz.
- Not verified: GPU watts ("waiting for energy counters"), GPU bandwidth/clock during a real game run (no game was running; a lab run is needed). Also does not give sudo-free GPU residency states like powermetrics (Hadron #33 low-clock check) but GPU MHz/util may cover it.
- Verdict: KEEP (CLI only, never launch the GUI/Sparkle). Use in lab runs: `sscope-cli --sensors` snapshot during a game to tell GPU-bound vs bandwidth-bound. Revert: `brew uninstall --cask siliconscope`.
- Not adopted: Fleet agent (curl|sh, network pairing).
