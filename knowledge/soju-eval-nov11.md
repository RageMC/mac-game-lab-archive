# soju (BCD1210/soju) evaluation, 2026-11-11

Verdict: REJECTED for the lab (not installed, not run). Revisit only if the lab needs a Battle.net/Epic/GOG launcher setup it cannot get from NotProton/CrossOver.

## Facts (sources)
- Repo: https://github.com/BCD1210/soju. GPL-3.0, pushed 2026-11-11, 34 stars (gh api).
- Latest release v1.14.8 (2026-11-11): https://github.com/BCD1210/soju/releases/tag/v1.14.8
- Zip SHA-256 0b27c59bb9d36aa86e5692646b55ca6bbb8686d14d9d7e4c23217824512a51b1 matches the release notes (checked in a scratch dir; not installed).
- README: installs Battle.net, Steam, Epic, GOG, EA, Rockstar, Ubisoft Connect launchers into its own Wine bottles; needs macOS 14+ (Steam games macOS 26+, D2R macOS 26.4+); downloads Apple's Game Porting Toolkit during setup; kernel anti-cheat games will not run. Steam uses a Soju-owned Wine 11.0 runtime (DXMT). Source: README at the repo above.
- Free, no account needed for the app itself; no paid service found in the README.
- Other Mac Wine tools named in its README and topics: CrossOver alternative, Whisky alternative, GPTK, DXMT.

## Why not installed
- It is a second Wine stack beside NotProton and CrossOver. It installs its own bottles and Steam renderer runtime and can change Steam setup (`soju steam-gptk on`). That touches the user's own Steam library (Enshrouded lives there), which the lab must never touch.
- The Steam path needs macOS 26+; its own tested games are not in our lab queue (Overwatch 2, D2R, Hogwarts Legacy).
- Scout's reason (reduces Claude usage) does not apply: it saves setup time, not tokens.

## Would reopen if
- A lab game needs a launcher login flow we cannot get working in NotProton/CrossOver (test in a separate lab-only prefix, not Steam), and the compatibility table shows the game as ✅.
