#!/opt/homebrew/bin/python3
"""usage-board: one shared view of every worker's usage and limits, plus a router that moves portable jobs to whichever
lane has room (added 2026-11-15, user: all workers should see each other's usage and work around each other).

Every 2 min writes ~/claude-queue/logs/USAGE-BOARD.md (+ .json):
  Claude (5h / week / Fable, even-pace position), Antigravity pools (quota + cooldowns), free models (open circuits),
  local model (Ollama busy?), queue sizes per lane.
Router: a job file with the header `any-lane: true` (in tasks/, tasks-agy/ or tasks-free/) is moved to the lane with the
most room: Claude when its 5h window is behind the even line, else Antigravity when a pool has room, else free models
when the job also says `readonly: true`. Pause: touch ~/claude-queue/PAUSE-BOARD
"""
import json, os, re, shutil, subprocess, time, traceback
from pathlib import Path
from datetime import datetime, timezone

Q = Path.home() / "claude-queue"
AGY = Path.home() / ".config/agy-run"
OUT = Q / "logs/USAGE-BOARD.md"
LOG = Q / "logs/usage-board.log"
LANES = {"claude": Q / "tasks", "agy": Q / "tasks-agy", "free": Q / "tasks-free",
         "codex": Q / "tasks-codex", "copilot": Q / "tasks-copilot"}
_claude = {"t": 0, "u": None}


def log(m):
    with open(LOG, "a") as f:
        f.write(f"{datetime.now():%F %H:%M:%S} {m}\n")


def claude_usage():
    if time.time() - _claude["t"] > 300:  # the usage API rate-limits; 5 min is plenty
        try:
            r = subprocess.run(["/opt/homebrew/bin/python3", str(Q / "runner.py"), "--usage"], capture_output=True,
                               text=True, timeout=60, cwd=Q)
            _claude["u"] = json.loads(r.stdout)
            _claude["t"] = time.time()
        except Exception as e:
            log(f"claude usage read failed: {e}")
    return _claude["u"]


def pace(used, reset, length):
    """Even-line position: + = ahead (spending faster than an even spread to 98% at reset), - = behind (room)."""
    if not reset:
        return 0.0
    elapsed = max(0.0, length - (reset - time.time()))
    return used - 98.0 * elapsed / length


def agy_pools():
    pools = {}
    try:
        for line in (AGY / "quota.tsv").read_text().splitlines():
            p = line.split("\t")
            if len(p) >= 4:
                pools[f"{p[0]} / {p[1]}"] = {"left": p[2], "reset": p[3]}
    except Exception:
        pass
    cool = {}
    for f in AGY.glob("cooldown-*"):
        try:
            until = float(f.read_text().split()[0])
            if until > time.time():
                cool[f.name[9:]] = round((until - time.time()) / 60)
        except Exception:
            pass
    return pools, cool


def free_state():
    try:
        h = json.loads((Path.home() / ".config/freellmpool/route_health.json").read_text())
        routes = h.get("routes", h)
        openc = sum(1 for v in routes.values() if isinstance(v, dict) and (v.get("open_until") or 0) > time.time())
        return {"routes": len(routes), "open_circuits": openc}
    except Exception:
        return {}


def local_state():
    try:
        r = subprocess.run(["/usr/local/bin/ollama", "ps"], capture_output=True, text=True, timeout=10).stdout.splitlines()[1:]
        return {"loaded": [l.split()[0] for l in r if l.strip()]}
    except Exception:
        return {}


def queues():
    q = {}
    for k, d in LANES.items():
        q[k] = {"queued": len(list(d.glob("*.md"))), "running": len(list((d / "running").glob("*.md")))
                if (d / "running").exists() else 0}
    return q



SIM_IDLE = {}
def reap_sims():
    """User 2026-11-24: too many simulators stay booted. Shut down a booted simulator that no running xcodebuild/simctl/
    xctest names for two board cycles in a row (about 4 min). Shutdown only (never erase or delete)."""
    import subprocess as sp
    uu = re.compile(r"[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}")
    ps = sp.run(["ps", "-axo", "command="], capture_output=True, text=True).stdout
    busy = set()
    for l in ps.splitlines():
        if re.search(r"xcodebuild|simctl|xctest|XCTRunner|agent-run|ios-simulator", l):
            busy |= set(uu.findall(l))
    booted = uu.findall(sp.run(["xcrun", "simctl", "list", "devices", "booted"], capture_output=True, text=True).stdout)
    for u in booted:
        if u in busy:
            SIM_IDLE.pop(u, None); continue
        SIM_IDLE[u] = SIM_IDLE.get(u, 0) + 1
        if SIM_IDLE[u] >= 2:
            sp.run(["xcrun", "simctl", "shutdown", u], capture_output=True)
            log(f"sims: shut down idle simulator {u}"); SIM_IDLE.pop(u, None)
    for u in list(SIM_IDLE):
        if u not in booted: SIM_IDLE.pop(u)

def route(board):
    """Delegate first (user, 2026-11-22): jobs go to Codex, Copilot or Antigravity (fewest queued), then free models;
    Claude only when every other lane is unavailable. When Claude's 5h >= 85% or week >= 85%, every Claude job moves
    out, not just `any-lane: true` ones (game-lab jobs stay, the lab is paused; `claude-only: true` stays)."""
    c = board.get("claude") or {}
    claude_low = c.get("five", 0) >= 85 or c.get("week", 0) >= 85
    agy_ok = len(board["agy"]["cooling"]) < 3
    def queued(l):
        return len(list(LANES[l].glob("*.md")))
    # 2026-11-24: skip a lane whose runner is cooling (Codex hit its weekly limit until Nov 28).
    def cooling(f):
        try: return float(open(os.path.expanduser(f)).read().split()[0]) > time.time()
        except Exception: return False
    pool = ([] if cooling("~/.config/codex-run/cooldown") else ["codex"]) + \
           ([] if cooling("~/.config/copilot-run/cooldown") else ["copilot"]) + (["agy"] if agy_ok else [])
    moved = []
    for lane, d in LANES.items():
        for p in d.glob("*.md"):
            try:
                head = p.read_text()[:800]
            except Exception:
                continue
            anyl = re.search(r"^any-lane:\s*true", head, re.M)
            if re.search(r"^claude-only:\s*true", head, re.M):
                continue
            if lane == "claude" and not anyl:
                # The supervisor prompt mentions lab logs, but the audit is a system job.
                audit = p.name.endswith("-oversee.md") and "-deep-" not in p.name
                if not claude_low or (not audit and re.search(r"\blab\b", head, re.I)):
                    continue
            elif not anyl:
                continue
            if lane in pool or (lane == "free" and re.search(r"^readonly:\s*true", head, re.M)):
                continue   # already on a delegate lane
            dest = min(pool, key=queued) if pool else ("free" if re.search(r"^readonly:\s*true", head, re.M) else None)
            if dest and dest != lane and not (LANES[dest] / p.name).exists():
                shutil.move(p, LANES[dest] / p.name)
                moved.append(f"{p.name}: {lane} -> {dest}")
    for m in moved:
        log("route " + m)
    return moved


def build():
    b = {"time": datetime.now().isoformat(timespec="seconds")}
    u = claude_usage()
    if u:
        b["claude"] = {"five": u["five"][0], "five_pace": round(pace(*u["five"], 5 * 3600), 1),
                       "week": u["week"][0], "week_pace": round(pace(*u["week"], 7 * 86400), 1),
                       "fable": (u.get("fable") or [None])[0],
                       "five_resets": datetime.fromtimestamp(u["five"][1]).strftime("%H:%M") if u["five"][1] else "?"}
        try:
            b["claude"]["burn_mode"] = time.time() < float((Q / "BURN-UNTIL").read_text().split()[0])
        except Exception:
            b["claude"]["burn_mode"] = False
    pools, cool = agy_pools()
    b["agy"] = {"pools": pools, "cooling": cool}
    b["free"] = free_state()
    b["local"] = local_state()
    b["queues"] = queues()
    b["routed"] = route(b) if not (Q / "PAUSE-BOARD").exists() else []
    try:
        reap_sims()
    except Exception as e:
        log(f"sims: reaper failed: {e}")
    return b


def render(b):
    c = b.get("claude") or {}
    L = [f"# Usage board ({b['time']})", "",
         "Every worker reads this before picking a model or fanning out. Pace: + = ahead of the even line (slow down or "
         "hand off), - = behind (room to spend).", ""]
    if c:
        L.append(f"- **Claude**: 5h {c['five']:.0f}% (pace {c['five_pace']:+.0f}, resets {c['five_resets']}), week "
                 f"{c['week']:.0f}% (pace {c['week_pace']:+.0f}), Fable share {c['fable']}%"
                 + (" — BURN MODE: spend the week + Fable fast, keep 5h even" if c.get("burn_mode") else ""))
    L.append("- **Antigravity**: " + "; ".join(f"{k} {v['left']} left" for k, v in b["agy"]["pools"].items())
             + (f" — cooling: {b['agy']['cooling']} min" if b["agy"]["cooling"] else " — no pool cooling"))
    f = b["free"]
    L.append(f"- **Free models**: {f.get('routes', '?')} routes, {f.get('open_circuits', '?')} rate-limited right now")
    L.append(f"- **Local model**: {', '.join(b['local'].get('loaded') or []) or 'idle'}")
    L.append("- **Queues**: " + ", ".join(f"{k} {v['queued']} queued/{v['running']} running" for k, v in b["queues"].items()))
    L += ["", "Routing rules: DELEGATE FIRST -> Codex (tasks-codex/), Copilot (tasks-copilot/), Antigravity (tasks-agy/), then free "
          "models (tasks-free/); Claude only coordinates/checks; Antigravity pools cooling -> Claude or free models; local model idle -> bulk summaries "
          "via `la`. Mark movable jobs `any-lane: true` (and `readonly: true` if free models can do them)."]
    if b["routed"]:
        L += ["", "Moved this round: " + "; ".join(b["routed"])]
    return "\n".join(L) + "\n"


def main():
    log("start")
    while True:
        try:
            b = build()
            (Q / "logs/USAGE-BOARD.json").write_text(json.dumps(b, indent=1))
            OUT.write_text(render(b))
        except Exception:
            log("error " + traceback.format_exc()[-800:])
        time.sleep(120)


if __name__ == "__main__":
    main()
