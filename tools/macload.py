#!/usr/bin/env python3
"""Mac load probe for adaptive local-model concurrency (user, 2026-11-07: use CPU, GPU and RAM fully, no swapping).
gpu_busy() % from ioreg, free_gb() = free+inactive+purgeable RAM, local_agents() = how many GPU agents to run now
(0 while a game runs). Python 3.9 safe."""
import re, subprocess


def _sh(*c):
    return subprocess.run(c, capture_output=True, text=True, timeout=20).stdout


def gpu_busy():
    m = re.search(r'"Device Utilization %"=(\d+)', _sh("ioreg", "-r", "-c", "IOAccelerator"))
    return int(m.group(1)) if m else 0


def free_gb():
    t = _sh("vm_stat")
    ps = int(re.search(r"page size of (\d+)", t).group(1))
    n = sum(int(re.search(rf"{k}:\s+(\d+)", t).group(1)) for k in ("Pages free", "Pages inactive", "Pages purgeable") if re.search(rf"{k}:\s+(\d+)", t))
    return n * ps / 2**30


# Windows system processes a bare Wine prefix keeps alive; they are not a game.
_WINE_SYS = re.compile(r"^[A-Za-z]:\\windows\\(system32|syswow64)\\(services|winedevice|plugplay|svchost|rpcss|explorer|lsass|"
                       r"conhost|wineboot|tabtip|rundll32|start|cmd)\.exe$", re.I)
_LAB_WINE = re.compile(r"(^|/)(wineserver(-arm64)?|wine(64)?-preloader)$|notproton/runners/.*/wineserver-x86$")


def _hid_idle_s():
    try:
        out = subprocess.run(["ioreg", "-c", "IOHIDSystem"], capture_output=True, text=True, timeout=5).stdout
        return int(re.search(r'"HIDIdleTime" = (\d+)', out).group(1)) / 1e9
    except Exception:
        return 0


def game_running():
    """2026-11-13 oversee: the old pgrep -f matched (a) the idle CrossOver Preview wineserver-x86 left by a lab Vortex
    test and (b) swarm python processes whose prompt text contains "wineserver", so local_agents() returned 0 and the
    local hunt agents wrote nothing for 116 h. Now on executable paths only (ps comm): a lab/NotProton Wine server or
    preloader is a game; a non-system Windows app in another bottle (the user's CrossOver) counts only while the user is
    active (HID idle < 2 min, RULES.md 2026-11-13)."""
    comms = subprocess.run(["ps", "-axo", "comm="], capture_output=True, text=True).stdout.splitlines()
    if any(_LAB_WINE.search(c.strip()) for c in comms):
        return True
    apps = [c for c in (c.strip() for c in comms) if re.match(r"[A-Za-z]:\\", c) and not _WINE_SYS.match(c)]
    if not apps or _hid_idle_s() >= 120:
        return False
    try:  # the user is at the Mac: a game only if a Wine/CrossOver app is frontmost
        front = subprocess.run(["lsappinfo", "info", "-only", "name", subprocess.run(["lsappinfo", "front"],
                               capture_output=True, text=True, timeout=5).stdout.strip()],
                               capture_output=True, text=True, timeout=5).stdout
        name = (re.search(r'"([^"]*)"', front) or [None, ""])[1].lower()
    except Exception:
        return True
    exes = {re.split(r"[\\/]", a)[-1].lower().removesuffix(".exe") for a in apps}
    return bool(name) and (name in exes or "crossover" in name or "wine" in name)

def local_agents(max_n=3, gb_each=6.0, headroom_gb=12.0, gpu_cap=90):
    """GPU agents to start now: 0 with a game; otherwise limited by free RAM (keep headroom, no swap) and GPU saturation."""
    if game_running():
        return 0
    n = int(max(0, free_gb() - headroom_gb) // gb_each)
    if gpu_busy() >= gpu_cap:
        n = min(n, 1)
    return max(1, min(max_n, n)) if free_gb() > headroom_gb else 1


if __name__ == "__main__":
    print({"gpu_busy": gpu_busy(), "free_gb": round(free_gb(), 1), "game": game_running(), "local_agents": local_agents()})
