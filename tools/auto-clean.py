#!/usr/bin/python3
"""Daily cleanup of leftovers the projects make (user, 2026-11-17: "can it autodelete stuff that isnt needed anymore so the
projects dont build up useless stuff"). Only project scratch is touched; never Downloads, CrossOver bottles, Steam, game
installs, Parallels, Documents, or anything under lab/KEEP. Notes (.md) and source repos with unsaved work are kept.
Run: auto-clean.py [--dry-run]. Log: ~/claude-queue/logs/auto-clean.log. Off switch: touch ~/claude-queue/AUTO-CLEAN-OFF"""
import os, shutil, subprocess, sys, time

H = os.path.expanduser("~")
Q = H + "/claude-queue"
DRY = "--dry-run" in sys.argv
NOW = time.time()
DAY = 86400
log_lines, freed = [], [0]


def size(p):
    if os.path.islink(p):
        return 0
    if os.path.isfile(p):
        return os.stat(p).st_blocks * 512
    t = 0
    for r, _, fs in os.walk(p):
        for f in fs:
            try:
                t += os.lstat(os.path.join(r, f)).st_blocks * 512
            except OSError:
                pass
    return t


def newest(p):
    """Newest mtime inside p (so a folder still being written is never 'old')."""
    m = os.lstat(p).st_mtime
    if os.path.isdir(p) and not os.path.islink(p):
        for r, ds, fs in os.walk(p):
            for n in fs + ds:
                try:
                    m = max(m, os.lstat(os.path.join(r, n)).st_mtime)
                except OSError:
                    pass
    return m


def remove(p, why):
    s = size(p)
    freed[0] += s
    log_lines.append("%s %6.1f MB  %s  (%s)" % ("would delete" if DRY else "deleted", s / 1e6, p.replace(H, "~"), why))
    if not DRY:
        if os.path.isdir(p) and not os.path.islink(p):
            shutil.rmtree(p, ignore_errors=True)
        else:
            try:
                os.remove(p)
            except OSError:
                pass


def old_entries(d, days, match=lambda n: True, keep_md=True):
    if not os.path.isdir(d):
        return
    for n in os.listdir(d):
        p = os.path.join(d, n)
        if keep_md and n.endswith(".md"):
            continue
        if match(n) and NOW - newest(p) > days * DAY:
            remove(p, "unused %d+ days" % days)


def run(cmd, why):
    log_lines.append(("would run: " if DRY else "ran: ") + " ".join(cmd) + "  (" + why + ")")
    if not DRY:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=1800)


def main():
    if os.path.exists(Q + "/AUTO-CLEAN-OFF"):
        return
    keep = set()
    if os.path.isdir(Q + "/lab/KEEP"):
        keep = {n.strip() for n in os.listdir(Q + "/lab/KEEP")}
    df0 = shutil.disk_usage(H).free

    # 1. Game-lab captures: Instruments traces, bottle backups, per-run scratch (notes and reports stay).
    lab = Q + "/lab"
    if os.path.isdir(lab):
        for g in os.listdir(lab):
            gd = os.path.join(lab, g)
            if g in keep or not os.path.isdir(gd):
                continue
            old_entries(gd, 2, lambda n: n.endswith(".trace"))
            old_entries(gd, 7, lambda n: n in ("bak", "live-clicks") or n.endswith((".log", ".png", ".jpg", ".mov", ".dmp")))
    # 2. Logs, assist answers, finished agy outputs, backups.
    old_entries(Q + "/logs", 14, lambda n: n.endswith((".jsonl", ".log", ".txt", ".out")) and not n.startswith("USAGE-BOARD"))
    old_entries(H + "/.config/freellm/assist", 3)
    old_entries(Q + "/tasks-agy/done", 30)
    old_entries(Q + "/tasks-free/done", 30)
    old_entries(Q + "/backups", 21)
    old_entries(Q + "/scratch", 7)
    # 3. Triptych VM captures and temp builds in /private/tmp (the VM disk in use is newer, so it stays).
    old_entries("/private/tmp/winboot", 7)
    # 4. Xcode: derived data not built for a week, simulators that no longer exist, old simulator caches.
    old_entries(H + "/Library/Developer/Xcode/DerivedData", 7)
    run(["xcrun", "simctl", "delete", "unavailable"], "simulators for removed runtimes")
    # 5. Finished agy worktrees of ~/src/triptych: branch merged into main, nothing uncommitted, idle 3+ days.
    tri = H + "/src/triptych"
    if os.path.isdir(tri + "/.git"):
        out = subprocess.run(["git", "-C", tri, "worktree", "list", "--porcelain"], capture_output=True, text=True).stdout
        for block in out.strip().split("\n\n")[1:]:
            lines = dict(l.split(" ", 1) for l in block.splitlines() if " " in l)
            wt, br = lines.get("worktree"), lines.get("branch", "").replace("refs/heads/", "")
            if not wt or not br or not os.path.isdir(wt) or NOW - newest(wt + "/.git") < 3 * DAY:
                continue
            dirty = subprocess.run(["git", "-C", wt, "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
            merged = subprocess.run(["git", "-C", tri, "merge-base", "--is-ancestor", br, "main"]).returncode == 0
            if not dirty and merged:
                freed[0] += size(wt)
                log_lines.append(("would remove" if DRY else "removed") + " worktree " + wt.replace(H, "~") + " (merged, clean, idle)")
                if not DRY:
                    subprocess.run(["git", "-C", tri, "worktree", "remove", wt], capture_output=True)
    # 6. Package caches.
    if shutil.which("uv"):
        run(["uv", "cache", "prune"], "unused uv packages")
    if os.path.exists("/opt/homebrew/bin/brew"):
        run(["/opt/homebrew/bin/brew", "cleanup", "--prune=14", "-q"], "old Homebrew downloads")

    df1 = shutil.disk_usage(H).free
    head = time.strftime("%F %T") + (" DRY RUN" if DRY else "") + ": %.1f GB in listed items; free space %.0f -> %.0f GB" % (
        freed[0] / 1e9, df0 / 1e9, df1 / 1e9)
    with open(Q + "/logs/auto-clean.log", "a") as f:
        f.write(head + "\n" + "".join("  " + l + "\n" for l in log_lines))
    print(head)
    for l in log_lines[:40]:
        print("  " + l)


main()
