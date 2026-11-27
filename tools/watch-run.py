#!/usr/bin/env python3
"""Side job (local-worker, every 6 h): run tools/watch-check over WATCH.md (no model, GitHub ETags), log CHANGED items to
inbox/WATCH-CHANGES.md and queue ONE recheck task listing them (max 2/day). Unchanged items queue nothing (RULES.md:
recheck tasks only on a state change). Added 2026-11-10: watch-check had not run since 2026-10-31."""
import subprocess, sys, time
from pathlib import Path
Q = Path.home() / "claude-queue"


def main():
    r = subprocess.run([sys.executable, str(Q / "tools/watch-check")], capture_output=True, text=True, timeout=900)
    out = r.stdout.strip()
    blocks = [b for b in out.split("CHANGED  ")[1:]]
    with open(Q / "inbox/WATCH-CHANGES.md", "a") as f:
        f.write(f"\n## {time.strftime('%Y-%m-%d %H:%M')} ({r.stderr.strip()[-120:]})\n" + (out + "\n" if out else "- no change\n"))
    if not blocks:
        return
    # 2026-11-15 oversee: while the runner was paced, 3 unrun watch tasks with the same items piled up. Merge new
    # changes into the waiting task (newest state per item wins) instead of queueing another one.
    wait = sorted((Q / "tasks").glob("*-watch-changes.md"))
    if wait:
        t = wait[-1].read_text()
        i = t.find("\nCHANGED")
        if i > 0:
            items = {}
            for b in t[i + 1:].split("\nCHANGED  ") + ["CHANGED  " + x for x in blocks]:
                b = b if b.startswith("CHANGED  ") else "CHANGED  " + b
                items[b.split("\n", 1)[0].split(";")[0].strip()] = b.rstrip()
            wait[-1].write_text((t[:i] + "\n" + "\n".join(items.values()))[:8000] + "\n")
            return
    day = time.strftime("%Y%m%d")
    if len(list((Q / "tasks").glob(f"{day}-*-watch-changes.md")) + list((Q / "done").glob(f"{day}-*-watch-changes.md"))) >= 2:
        return
    (Q / "tasks" / f"{time.strftime('%Y%m%d-%H%M')}-watch-changes.md").write_text(
        "cwd: ~/claude-queue\n\nWATCH.md items changed upstream (tools/watch-check, no model). For each: "
        "read the actual page/commits, decide if it matters for the lab (pinned game first), record the change as a new "
        "knowledge/ dump with source URLs, update its WATCH.md row (Last checked + new state), and queue a concrete "
        "build/test task only if it can move a game. Skip items that do not matter (say why in one line). "
        # 2026-11-20 oversee: a run dated its dump by GitHub's UTC stamps (watch-recheck-nov21.md on local 11-20)
        f"Local date is {time.strftime('%Y-%m-%d')}: name the dump knowledge/watch-recheck-{time.strftime('%b%d').lower()}.md "
        "(add a letter suffix if it exists) and date WATCH.md entries with the local date.\n\n" + out[:6000] + "\n")


if __name__ == "__main__":
    main()
