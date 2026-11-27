#!/usr/bin/env python3
"""PreToolUse hook for headless runner runs: block Bash calls with run_in_background.

2026-11-17 watchdog (25 kills, "no exit after the result event"): a run ended its turn with a result while its
backgrounded Bash waits were still alive; claude -p did not exit until the watchdog killed it 180 s later.
The result text was intact, but the run slot was lost. Enforced here (not only in the prompt): the run is
refused a background shell, so nothing can outlive its result event.
"""
import json
import sys


def blocked(event):
    """True when a Bash tool call asks to run in the background (pure, tested by tests/runner-no-background-test.sh)."""
    return event.get("tool_name") == "Bash" and bool((event.get("tool_input") or {}).get("run_in_background"))


if __name__ == "__main__":
    try:
        ev = json.load(sys.stdin)
    except Exception:
        sys.exit(0)  # never block on a malformed event
    if blocked(ev):
        sys.stderr.write("runner: run_in_background is not allowed in headless runs; run the command in the foreground "
                         "(a background shell keeps the run alive after its result event).\n")
        sys.exit(2)
    sys.exit(0)
