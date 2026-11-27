# Key posting (tools/post-key.sh) on macOS 27 — 2026-11-10

- Keys posted to kCGHIDEventTap were dropped; the same keys posted to kCGSessionEventTap reached a frontmost probe window. post-key.sh now uses the session tap (src: local test, tests/key-post-test.sh).
- tests/key-post-test.sh failed for a second reason: the probe window was hidden behind Firefox at the test point, so post-key.sh (correctly) targeted the topmost window's app. The test now raises the probe first.
- Implication for the lab: post-key.sh sends keys to whichever app owns the topmost window at the given point. A game window covered by another window gets no keys or the wrong app's keys. Not changed here.
