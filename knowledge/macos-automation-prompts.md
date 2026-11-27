# macOS Automation (TCC) prompts in the lab (2026-10-31)
- Any AppleScript `tell application "X"` sent from the launchd helper (bash) to an app it has no consent for pops "bash wants access to control X.app". The lab can't answer it (security setting), so it lands on the user and stays on screen.
- 2026-10-31: a haiku lab run asked Finder for desktop bounds; the prompt then got two games (3564740, 417860) handed to the user.
- Fix: tools/shot-daemon.sh and game-lab.py `ui()` refuse every target except System Events and Steam (those have consent; see tools/perm-check.sh). Health check flags a lab NEEDS-USER that blames such a prompt.
- Screen size without Finder: `osascript -l JavaScript -e 'ObjC.import("AppKit"); $.NSScreen.mainScreen.frame.size.width'` (AppKit bridge, no Apple event; gave 1920x1080 here).
- Test: tests/ui-target-allowlist-test.sh.
