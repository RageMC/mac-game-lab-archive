#!/usr/bin/env python3
"""Usage pacing shared by the runner and its per-action hook.

Budget line: within each window, usage may only grow in step with time, so it is spread evenly up to the reset:
  allowed% = cap * elapsed / window_length + slack
Line caps: 5 h 97%, week 97% (runner stops at 98/98; user goal = ~100% exactly at each reset). Hard pause at STOP (98%).
As a hook (PostToolUse) it runs after every tool call of a runner run and sleeps while usage is above the line.
"""
import json, os, sys, time
from pathlib import Path

Q = Path.home() / "claude-queue"
FIVE, WEEK = 5 * 3600, 7 * 86400


def usage(max_age=60):
    # One cache only: runner.get_usage() (lab/.usage-shared.json, flock + 60 s floor). A private cache here
    # was a second file that every session's hook could refresh, so it is gone (2026-11-17).
    sys.path.insert(0, str(Q))
    import runner  # noqa
    return runner.get_usage(max_age)


STOP = 98.0  # pause only at this % of either window, then resume automatically after its reset
LINE_CAP = {"five": 97.0, "week": 97.0}  # even-pace targets, just below runner.FIVE_STOP/WEEK_STOP (98/98)


def wait_needed(u, reserve=STOP):
    """Seconds to wait (only when a window is at STOP%; until it resets). Headroom vs an even-pace line picks the model."""
    now = time.time()
    out, headroom = 0.0, 100.0
    five_ahead = -100.0
    for key, length in (("five", FIVE), ("week", WEEK)):
        used, reset = u[key]
        reset = reset or now + length
        left = max(0.0, reset - now)
        if used >= STOP:
            out = max(out, left + 60)
        elapsed = max(0.0, length - left)
        # Even-pace line ends just under the runner's stop lines (98/98), so usage lands near 100% at each reset;
        # so the throttle and tier choice react before the watchdog has to stop a run (Oct 31 oversee).
        cap = LINE_CAP[key]
        # Slack: 3 points on the 5-hour line (was 10; a Fable max agent ran 80% in 25 min on 2026-11-15), 10 on the week.
        line = min(cap, cap * elapsed / length + (3 if key == "five" else 10))
        if key == "five":
            five_ahead = used - line
        headroom = min(headroom, line - used)
    wait_needed.five_ahead = five_ahead
    return out, headroom


if __name__ == "__main__":
    # Hook mode: block (sleep) while over budget, at most ~9 minutes per call (hook timeout is 600 s).
    if "--hook" in sys.argv:
        # Throttle, don't stop: when ahead of the even pace, slow down a little after each action so usage
        # tracks the line and the window resets before reaching the cap. Hard stop at STOP% is only a safety net.
        try:
            sys.stdin.read()
        except Exception:
            pass
        u = usage(120)
        if u:
            w, headroom = wait_needed(u)
            # Sleep long enough for the even line to catch up: 1 point of the 5-hour window = 300 min / 97 = ~185 s.
            ahead = max(0.0, -headroom)
            delay = min(540, w) if w > 0 else min(540, ahead * 185)
            # Rate cap (2026-11-16: the window went 6% -> 100% in about an hour because the even line allows a late burst).
            # Never spend faster than an even 5 hours: 20 points per hour, measured over the last 15+ minutes.
            try:
                hist_f = Q / "lab" / ".five-history.json"
                hist = json.loads(hist_f.read_text()) if hist_f.exists() else []
                now = time.time()
                hist = [h for h in hist if now - h[0] < 3600 and h[1] <= u["five"][0]] + [[now, u["five"][0]]]
                hist_f.write_text(json.dumps(hist[-200:]))
                old = [h for h in hist if now - h[0] >= 900]
                if old:
                    t0, p0 = old[-1]
                    allowed = p0 + 20.0 * (now - t0) / 3600 + 2
                    if u["five"][0] > allowed:
                        delay = max(delay, min(540, (u["five"][0] - allowed) * 180))
            except Exception:
                pass
            if delay >= 5:
                (Q / "status.txt").write_text(time.strftime("%F %T") + f" working slowly to stay on pace ({delay:.0f}s between actions; 5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}%)\n")
                time.sleep(delay)
        sys.exit(0)
    u = usage(0)
    print(json.dumps(u), wait_needed(u))
