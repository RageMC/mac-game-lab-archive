#!/usr/bin/env python3
"""Frees POSIX semaphores leaked by Steam (2026-11-11 oversee).

kern.posix.sem.max is 10000 system-wide; Steam's libraries (also gameoverlayrenderer.dylib inside every lab game) leak
named semaphores whenever their process is killed. When the table is full Steam's UI cannot start ("errno: 28" in
console_log.txt, every steam:// URL "not allowed yet") and no game launches until a reboot. Raising the limit needs
root, so tools/semclean/semclean tries Steam's 5 name forms over the 32-bit hash space (~4 h on one core) and unlinks
the ones that exist and that no process holds open (lsof). Pauses while a Wine game runs. One instance at a time.

  semclean.py headroom      -> free semaphore slots (probe, max 2000)
  semclean.py run           -> scan (resumes from lab/.semclean.json); stops after a full pass
  semclean.py auto          -> run only if fewer than 1000 slots are free (local-worker, every 30 min)
"""
import json, os, subprocess, sys, time
from pathlib import Path

Q = Path.home() / "claude-queue"
BIN = Q / "tools/semclean/semclean"
ST = Q / "lab/.semclean.json"
LOG = Q / "lab/semclean.log"
LOCK = Q / "lab/.semclean.pid"
CHUNK = 0x1000000
WINE = r"wineserver(-x86|-arm64)?( |$)|wine(64)?-preloader( |$)"


def headroom(n=2000):
    try:
        return int(subprocess.run([str(BIN), "probe", str(n)], capture_output=True, text=True, timeout=60).stdout.strip())
    except Exception:
        return -1


def running():
    try:
        pid = int(LOCK.read_text())
        os.kill(pid, 0)
        return pid
    except Exception:
        return 0


def live_names(path):
    out = subprocess.run(["lsof", "-n"], capture_output=True, text=True, errors="ignore").stdout
    names = sorted({l.split()[-1] for l in out.splitlines() if " PSXSEM " in l})
    path.write_text("\n".join(names) + "\n")
    return len(names)


def log(m):
    with open(LOG, "a") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + m + "\n")


def run():
    if running():
        print("already running"); return
    LOCK.write_text(str(os.getpid()))
    os.nice(15)
    try:
        st = json.loads(ST.read_text()) if ST.exists() else {}
        pos, freed = int(st.get("pos", 0)), int(st.get("freed", 0))
        live = Q / "lab/.semclean-live.txt"
        log(f"start at {pos:#x}, headroom {headroom()}")
        while pos < 1 << 32:
            if subprocess.run(["pgrep", "-f", WINE], capture_output=True).returncode == 0:
                time.sleep(60); continue   # never compete with a game run
            live_names(live)
            r = subprocess.run([str(BIN), "scan", f"{pos:x}", f"{min(pos + CHUNK, 1 << 32):x}", str(live)],
                               capture_output=True, text=True)
            n = len([l for l in r.stdout.splitlines() if l.strip()])
            freed += n
            pos = min(pos + CHUNK, 1 << 32)
            ST.write_text(json.dumps({"pos": pos, "freed": freed, "t": time.time(), "pass_start": st.get("pass_start", time.time())}))
            if n:
                log(f"{pos:#x}: freed {n} (total {freed})")
        log(f"pass done: freed {freed}, headroom {headroom()}")
        ST.write_text(json.dumps({"pos": 0, "freed": 0, "last_pass": time.time(), "last_freed": freed}))
    finally:
        LOCK.unlink(missing_ok=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "headroom"
    if cmd == "headroom":
        print(headroom())
    elif cmd == "run":
        run()
    elif cmd == "auto":   # local-worker side job: clean when fewer than 1000 slots are free
        if headroom(1000) < 1000:
            run()
