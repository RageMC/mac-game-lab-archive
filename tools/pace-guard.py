#!/usr/bin/python3
"""PreToolUse hook (Agent/Workflow/Task): refuse to start Claude subagents or workflows while the Claude 5-hour window is
ahead of its even-pace line (USAGE-BOARD.json from usage-board.py). Added 2026-11-15 after a 3-agent workflow ignored
the written rule. Override for one session: touch ~/claude-queue/PACE-GUARD-OFF"""
import json, os, sys, time
Q = os.path.expanduser("~/claude-queue")
try:
    if os.path.exists(Q + "/PACE-GUARD-OFF"):
        sys.exit(0)
    b = json.load(open(Q + "/logs/USAGE-BOARD.json"))
    c = b.get("claude") or {}
    age = time.time() - os.path.getmtime(Q + "/logs/USAGE-BOARD.json")
    if age < 900 and c.get("five_pace", 0) > 5:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
              "permissionDecisionReason": "Usage pacing: Claude's 5-hour window is %.0f%% (%+.0f ahead of the even line). "
              "Do not start Claude subagents/workflows now; queue code/tests in ~/claude-queue/tasks-agy/ (Antigravity) "
              "and reading in ~/claude-queue/tasks-free/ (free models), or do the step inline." % (c["five"], c["five_pace"])}}))
except Exception:
    pass
sys.exit(0)
