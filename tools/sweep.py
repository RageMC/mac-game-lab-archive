#!/usr/bin/env python3
"""Unattended A/B sweeps: N variants back to back, no Claude in the loop (user, 2026-11-07).

usage: sweep.py APPID MATRIX.json [--dry] [--only NAME[,NAME]] [--force]
       sweep.py --selftest                 (flow engine, ranking and dry replay; launches nothing)
       sweep.py --status APPID             (age of the last sweep; used by the health check)

Per variant: quit Steam -> set the variant's Steam launch option (env vars) -> optional install/pre commands ->
`game-lab.py run` in the background with LAB_NO_MST=1 (no xctrace, so no Developer Tools Access prompt) -> walk the
click flow (lab/<id>/sweep-flow.json) with every click gated on OCR of a fresh screenshot -> measure Metal-HUD fps/GPU ms
for a fixed window from the moment the scene is reached -> stop the game -> restore. Writes lab/<id>/SWEEP-<stamp>.md
ranked by fps, failures listed with their cause. In-game settings are never changed here.

matrix.json: {"window_s":120, "run_s":1500, "scene_timeout_s":900, "base_launch":"CX_GRAPHICS_BACKEND=dxmt",
  "rank_stage":"scene", "variants":[{"name":"base","env":{}}, {"name":"x","env":{"WINEMSYNC":"1"},
  "pre":["cmd"], "gate":"cmd that must exit 0", "install":"cmd", "restore":"cmd"}]}
Flow steps (sweep-flow.json): {"name","when":[regex all must match the OCR text],"abort_unless":[regex],
  "click":[relX,relY],"times":N,"scene":bool,"wait_s":N}. A step is only tried after the one before it is done."""
import importlib.util, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

Q = Path.home() / "claude-queue"
LAB = Q / "lab"
TOOLS = Q / "tools"
FORBID = re.compile(r"player|\blv\.? ?26\b|overwrit|delete (save|data)|erase", re.I)  # never click while these are on screen
POLL_S = 8


def sh(cmd, timeout=600, env=None):
    return subprocess.run(cmd, shell=isinstance(cmd, str), capture_output=True, text=True, timeout=timeout, env=env)


def load_gl():
    spec = importlib.util.spec_from_file_location("gamelab", TOOLS / "game-lab.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def lab_wine_kill(appid):
    """Kill only Wine processes of this game's own prefix (compatdata/<appid>): never the user's own CrossOver games."""
    r = sh("ps -axEww -o pid=,command= | grep -E 'wineserver|wine64|preloader|\\.exe' | grep -v grep", timeout=20)
    for line in r.stdout.splitlines():
        if f"compatdata/{appid}" in line:
            sh(["kill", "-9", line.split()[0]], timeout=10)


def wine_wait_down(appid, s=120):
    for _ in range(s // 4):
        if not wine_up():
            return True
        time.sleep(4)
    lab_wine_kill(appid)
    time.sleep(5)
    return not wine_up()


def wine_up():
    return sh(["pgrep", "-f", r"^[^ ]*/(wineserver(-x86|-arm64)?|wine(64)?-preloader)( |$)"]).returncode == 0


def _pid_alive(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except PermissionError:
        return True
    except (ValueError, OSError):
        return False


def guards(appid, force=False):
    """Why a sweep must not start now (None = go). Same conditions the local worker uses."""
    for p in (Q / "PAUSE", LAB / "PAUSE"):
        if p.exists():
            return f"paused ({p})"
    if not (LAB / "AWAY").exists():
        return "user not away (lab/AWAY missing)"
    if wine_up():
        return "a game/wine is running"
    if not force and (LAB / ".steam-in-use-elsewhere").exists() and \
            time.time() - (LAB / ".steam-in-use-elsewhere").stat().st_mtime < 45 * 60:
        return "user's Steam account is in-game on another computer (lab/.steam-in-use-elsewhere)"
    lk = LAB / appid / ".sweep.lock"
    if lk.exists() and time.time() - lk.stat().st_mtime < 3 * 3600 and _pid_alive(lk.read_text().strip()):
        return "another sweep holds the lab slot"   # a dead holder's lock blocked every sweep for 3 h (2026-11-10 09:58)
    return None


# ---- click flow (pure; tested with mock OCR) -------------------------------------------------------------------

class Flow:
    def __init__(self, steps):
        self.steps, self.i, self.clicks, self.done_at = steps, 0, 0, None
        self.stuck_at, self.rearms = None, 0   # per step: when its presses ran out with its screen still showing
        self.stage = "launch"

    def _rearm(self, text, now):
        """The current step's presses ran out and its screen still shows: after rearm_s (default 40 s) let it press again,
        up to "rearms" (default 2) times. Runs before the FORBID guard, which then checks the re-press's safe_if proof
        like any press (2026-11-10 13:10: DD2's slot list, which shows the user's save, swallowed both presses)."""
        if self.i >= len(self.steps):
            return
        s = self.steps[self.i]
        if s.get("scene") or self.clicks < s.get("times", 1) or not _matches(s, text):
            self.stuck_at = None
            return
        if self.stuck_at is None:
            self.stuck_at = now
        elif now - self.stuck_at >= s.get("rearm_s", 40) and self.rearms < s.get("rearms", 2):
            self.rearms += 1; self.clicks = 0; self.stuck_at = None

    def _landed(self, i, clicks, text):
        """Step i was pressed (fewer than its times) and the following step's screen is showing: the press landed."""
        if clicks <= 0 or i + 1 >= len(self.steps):
            return False
        n = self.steps[i + 1]
        # a step keyed only by "unless" (DD2's creator lineup has no text) counts too: its unless list is its proof
        return bool(n.get("when") or n.get("unless")) and _matches(n, text)

    def _next_click_step(self, text):
        """The step that would click on this screen (peek, no state change), or None."""
        i, clicks = self.i, self.clicks
        while i < len(self.steps):
            s = self.steps[i]
            if s.get("scene"):
                return None
            if not _matches(s, text):
                if clicks >= s.get("times", 1) or self._landed(i, clicks, text):
                    i += 1; clicks = 0
                    continue
                return None
            return s if clicks < s.get("times", 1) else None
        return None

    def feed(self, text, now, lines=None, size=None):
        """OCR text of the latest screenshot -> ("abort", why) | ("click", x, y, label) | ("scene", stage) | ("wait", "").
        lines/size: ocr_lines() boxes, needed by "click_text" steps (click the matching box itself, not a fixed point)."""
        # the guard stops CLICKS near the user's save; a flow with no clicks left only watches (2026-11-08: DD2's title
        # screen itself shows "Lv. 26", so the no-click title flow aborted every variant). A step may click anyway only
        # when ALL its "safe_if" proofs are on screen (2026-11-10: DD2's New Game dialog "No saved data found. This will
        # overwrite the current slot" is drawn over the slot list that shows the user's "Player Lv. 26", so A2 never ran)
        self._rearm(text, now)
        hit = FORBID.search(text)
        if hit and any(st.get("click") or st.get("click_text") or st.get("key") for st in self.steps[self.i:]):
            nxt = self._next_click_step(text)
            if nxt is None:
                # nothing would be clicked on this screen (e.g. the slot list still showing after a click that did not
                # land): watching is safe, the scene timeout ends a stall (2026-11-10 A2 aborted here)
                return ("wait", f"forbidden text on screen, no click due: {hit.group(0)!r}")
            if not (nxt and nxt.get("safe_if") and all(re.search(u, text, re.I | re.M) for u in nxt["safe_if"])):
                return ("abort", f"forbidden text on screen: {hit.group(0)!r}")
        while self.i < len(self.steps):
            s = self.steps[self.i]
            if s.get("scene"):
                if self.done_at is None:
                    self.done_at = now
                if now - self.done_at >= s.get("wait_s", 0) and _matches(s, text):
                    self.stage = s.get("stage", "scene")
                    return ("scene", self.stage)
                return ("wait", s["name"])
            if not _matches(s, text):
                # clicked enough and the screen moved on, or an earlier press already landed (the next step's screen
                # shows): next step (2026-11-10 A2 run 0729 waited 10 min at 'newgame' over the slot list's "Empty")
                if self.clicks >= s.get("times", 1) or self._landed(self.i, self.clicks, text):
                    self.i += 1; self.clicks = 0; self.stuck_at = None; self.rearms = 0
                    continue
                return ("wait", s["name"])
            bad = [u for u in s.get("abort_unless", []) if not re.search(u, text, re.I | re.M)]
            if bad:
                return ("abort", f"{s['name']}: expected {bad} on screen (refusing to click)")
            if self.clicks >= s.get("times", 1):
                # still showing; give the game time to react. Still showing after rearm_s (default 40 s): the presses did
                # not land (DD2's slot list took 2 presses on one run and 4 on the next, 2026-11-10 13:10), press again,
                # up to "rearms" (default 2) times. Same step, same proofs (safe_if/FORBID) as the first presses.
                # (the re-press itself is armed at the top of feed(), before the FORBID guard)
                return ("wait", s["name"])
            if s.get("key"):   # a key press (game-lab.py gkey), e.g. DD2's creator lineup has no text to click
                self.clicks += 1
                self.stage = s["name"]
                return ("key", s["key"], s["name"])
            if s.get("click_text"):
                box = text_box(lines or [], s["click_text"])
                if box is None:
                    return ("wait", s["name"])
                if FORBID.search(box[4]):
                    return ("abort", f"{s['name']}: the target box itself reads {box[4]!r}")
                w, h = LAB_W_H
                x, y = (box[0] + box[2] / 2) * w, (box[1] + box[3] / 2) * h
            else:
                x, y = s["click"][0], s["click"][1]
            self.clicks += 1
            self.stage = s["name"]
            return ("click", round(x), round(y), s["name"])
        return ("wait", "end")

    def unclick(self):
        """The last click was not made (gclick deferred/failed): let the step click again."""
        if self.clicks > 0:
            self.clicks -= 1


def _matches(s, text):
    """A step's screen: every "when" regex is on it and no "unless" regex is."""
    return all(re.search(w, text, re.I | re.M) for w in s.get("when", [])) and \
        not any(re.search(u, text, re.I | re.M) for u in s.get("unless", []))


LAB_W_H = (1920, 1080)  # gclick takes points on the 1920x1080 lab screen; OCR boxes are fractions of the screenshot


def text_box(lines, pattern):
    """Top-most OCR box (x, y, w, h, text as fractions) whose whole text matches pattern, outside the Metal HUD panel."""
    hits = [b for b in lines if not (b[0] >= 0.79 and b[1] <= 0.27) and re.search(pattern, b[4].strip(), re.I)]
    return min(hits, key=lambda b: (b[1], b[0])) if hits else None


# ---- measurement -----------------------------------------------------------------------------------------------

def hud_window(text, window_s):
    """parse_hud over the first window_s seconds of frames in `text` (frame times add up to wall time)."""
    pres, gpu = [], []
    for line in text.splitlines():
        if "metal-HUD:" not in line or "<private>" in line:
            continue
        f = line.split("metal-HUD:", 1)[1].strip().split(",")
        try:
            v = [float(x) for x in f[3:]]
        except ValueError:
            continue
        pres += v[0::2]; gpu += v[1::2][:len(v[0::2])]
    keep_p, keep_g, tot = [], [], 0.0
    for p, g in zip(pres, gpu + [0] * (len(pres) - len(gpu))):
        if p <= 0:
            continue
        keep_p.append(p); keep_g.append(g); tot += p
        if tot >= window_s * 1000:
            break
    out = {"fps_samples": len(keep_p), "fps_avg": None, "fps_min": None, "p99_ms": None, "gpu_ms": None, "covered_s": round(tot / 1000, 1)}
    if keep_p:
        sp = sorted(keep_p)
        out.update(fps_avg=round(1000 * len(keep_p) / tot, 1), fps_min=round(1000 / sp[-1], 1),
                   p99_ms=round(sp[min(len(sp) - 1, int(len(sp) * .99))], 1), gpu_ms=round(sum(keep_g) / len(keep_g), 2))
    return out


# ---- real variant run ------------------------------------------------------------------------------------------

def set_launch_exact(gl, appid, value):
    """Replace the whole LaunchOptions string (Steam must be quit). Returns {file: old string}."""
    old = {}
    for f in sorted((gl.STEAM / "userdata").glob("[0-9]*/config/localconfig.vdf")):
        t = f.read_text()
        m = next((x for x in re.finditer(rf'(\n(\t+)"{appid}"\n\2\{{\n)([\s\S]*?)(\n\2\}})', t)
                  if any(k in x.group(3) for k in ('"LastPlayed"', '"LaunchOptions"'))), None)
        if not m:
            continue
        body = m.group(3)
        lo = re.search(r'("LaunchOptions"\t+")([^"\n]*)(")', body)
        if not lo:
            continue
        old[str(f)] = lo.group(2)
        body = body[:lo.start(2)] + value + body[lo.end(2):]
        f.write_text(t[:m.start(3)] + body + t[m.end(3):])
    return old


def fail_log_size():
    p = Path("/tmp/mullion-unixcall-faults.log")
    return p.stat().st_size if p.exists() else 0


# NotProton's run script (compatibilitytools.d/*/run, ~line 1878) passes only these env names from the Steam launch
# option to the game; anything else (MULLION_*, VKD3D_*, MVK_*, WINE* outside its fixed list) is silently dropped, which
# would make a variant identical to base. Those go through `launchctl setenv` (LaunchServices env reaches the game) and
# are restored after the variant. (2026-11-08 oversee; src: knowledge/wiki/notproton.md)
NP_FORWARD = re.compile(r"^(CX_APPLEGPTK_LIBD3DSHARED_PATH|Steam[A-Za-z0-9]*|(CX_GRAPHICS|D3DM_|DXMT_|DXVK_|FEX_|MTL_|ROSETTA_)"
                        r"[A-Z0-9_]*|WINEMSYNC|WINEDLLOVERRIDES|WINEDEBUG|WINEDLLPATH)$")


def split_env(env):
    """(launch-option env, launchctl env) for a variant (pure, tested by selftest)."""
    fw = {k: v for k, v in env.items() if NP_FORWARD.match(k)}
    return fw, {k: v for k, v in env.items() if k not in fw}


def launchctl_env(env):
    """Set env with launchctl; return {name: previous value or None} for restore_launchctl."""
    old = {}
    for k, v in env.items():
        r = sh(["launchctl", "getenv", k], timeout=10)
        old[k] = r.stdout.rstrip("\n") if r.stdout.strip() else None
        sh(["launchctl", "setenv", k, str(v)], timeout=10)
    if old:  # a crash mid-variant must not leave the env session-wide: the next variant/sweep restores it first
        (LAB / ".sweep-launchctl.json").write_text(json.dumps(old))
    return old


def restore_launchctl(old):
    for k, v in old.items():
        sh(["launchctl", "setenv", k, v] if v is not None else ["launchctl", "unsetenv", k], timeout=10)
    (LAB / ".sweep-launchctl.json").unlink(missing_ok=True)


def real_variant(gl, appid, cfg, flow_steps, v, log):
    name = v["name"]
    row = {"name": name, "env": v.get("env", {}), "status": "failed", "stage": "launch", "note": ""}
    if v.get("gate"):
        r = sh(v["gate"], timeout=1800)
        if r.returncode:
            row["note"] = "gate failed: " + (r.stdout + r.stderr)[-200:]
            row["status"] = "gate-failed"
            return row
    if not wine_wait_down(appid):  # 2026-11-08: wait for the previous variant's Wine to exit instead of failing at once
        row["note"] = "wine running before launch (not ours, or would not exit)"
        return row
    gl.steam_quit()
    try:
        restore_launchctl(json.loads((LAB / ".sweep-launchctl.json").read_text()))
    except Exception:
        pass
    fw_env, lc_env = split_env(v.get("env", {}))
    launch = " ".join([f"{k}={val}" for k, val in fw_env.items()] + [cfg.get("base_launch", ""), "%command%"]).replace("  ", " ")
    old = set_launch_exact(gl, appid, launch)
    lc_old = launchctl_env(lc_env)
    if lc_env:
        row["note"] = "via launchctl: " + " ".join(lc_env) + "; "
    clicks = LAB / appid / "ingame-clicks"
    held = clicks.with_name("ingame-clicks.sweep-hold")
    if clicks.exists():
        clicks.rename(held)
    for c in (v.get("install"), *v.get("pre", [])):
        if c:
            r = sh(c, timeout=1800)
            if r.returncode:
                row["note"] += f"pre/install failed: {(r.stdout + r.stderr)[-200:]}"
                break
    else:
        faults0 = fail_log_size()
        wl = gl.LAUNCHERS / appid / "notproton-wine.log"
        env = {**os.environ, "LAB_NO_MST": "1"}
        outf = open(LAB / appid / f"sweep-run-{time.strftime('%Y%m%d-%H%M%S')}-{name}.out", "w")
        p = subprocess.Popen([sys.executable, str(TOOLS / "game-lab.py"), "run", appid, str(cfg.get("run_s", 1500))],
                             stdout=outf, stderr=subprocess.STDOUT, env=env)
        flow, t0, off = Flow(flow_steps), time.time(), None
        shotf = LAB / appid / "sweep-shot.png"
        while time.time() - t0 < cfg.get("scene_timeout_s", 900) and p.poll() is None:
            time.sleep(POLL_S)
            if sh([sys.executable, str(TOOLS / "game-lab.py"), "shot", str(shotf)], timeout=60).returncode or not shotf.exists():
                continue
            lines, size = gl.ocr_lines(shotf)
            text = "\n".join(t for *_, t in lines)
            if gl.steam_elsewhere_text(text):   # never press Continue: it would kick the user's own session
                gl.mark_steam_elsewhere(text)
                row["note"] += "user's Steam account is in-game on another computer; launch cancelled"
                row["status"] = "steam-busy"
                break
            if flow.stage == "launch" and time.time() - t0 > 150 and gl.steam_wedged(t0):
                # 2026-11-11: Steam never finished starting (network was down); fail fast, the next variant's steam_quit SIGKILLs it
                row["note"] += "steam wedged (steam:// URLs 'not allowed yet'); variant cancelled"
                row["status"] = "steam-wedged"
                sh(["pkill", "-9", "-x", "steam_osx"], timeout=10)
                break
            act = flow.feed(text, time.time(), lines, size)
            if act[0] == "abort":
                row["note"] += act[1]; row["status"] = "aborted-safe"
                break
            if act[0] == "click":
                r = sh([sys.executable, str(TOOLS / "game-lab.py"), "gclick", appid, str(act[1]), str(act[2])], timeout=70)
                log(f"  {name}: click {act[3]} -> {r.stdout.strip()[:80]}")
                if '"clicked": true' not in r.stdout:
                    flow.unclick()
            if act[0] == "key":
                r = sh([sys.executable, str(TOOLS / "game-lab.py"), "gkey", appid, act[1]], timeout=70)
                log(f"  {name}: key {act[1]} ({act[2]}) -> {r.stdout.strip()[:80]}")
                if '"pressed": true' not in r.stdout:
                    flow.unclick()
            if act[0] == "scene":
                off = wl.stat().st_size if wl.exists() else 0
                time.sleep(cfg.get("window_s", 120) + 5)
                m = hud_window(wl.read_text(errors="ignore")[off:], cfg.get("window_s", 120)) if wl.exists() else {}
                row.update(m, stage=act[1], status="ok" if m.get("fps_samples") else "no-fps", faults=fail_log_size() - faults0)
                break
        else:
            row["note"] += f"scene not reached (flow stalled at {flow.stage!r})"
            row["stage"] = flow.stage
        sh([sys.executable, str(TOOLS / "game-lab.py"), "stop", appid], timeout=300)
        wine_wait_down(appid)  # 2026-11-08: a run left Wine up and every later variant failed
        try:
            p.wait(timeout=180)
        except subprocess.TimeoutExpired:
            p.terminate()
        outf.close()
        if row.get("status") not in ("ok", "no-fps"):
            # a click flow cannot advance while a person is at the Mac (game-lab defers every click/key): that is not a
            # result. 2026-11-10 02:30: A2 New Game stalled at 'start' with 3 "live: user present" deferrals.
            try:
                t = Path(outf.name).read_text(errors="ignore")
                j = t.rfind("\n{")   # the run's JSON result is last; earlier lines can hold Python dict reprs
                dfr = json.loads(t[j + 1:] if j >= 0 else t).get("ingame_deferred") or {}
                n = sum(c for k, c in dfr.items() if "user present" in k)
                if n:
                    row["user_present"] = n
                    row["note"] += f" ({n} clicks deferred: user present)"
            except Exception:
                pass
    gl.steam_quit()
    restore_launchctl(lc_old)
    for k, val in old.items():   # put the user's launch option back
        set_launch_exact_file(Path(k), appid, val)
    if held.exists():
        held.rename(clicks)
    if v.get("restore"):
        sh(v["restore"], timeout=600)
    return row


def set_launch_exact_file(f, appid, value):
    t = f.read_text()
    m = next((x for x in re.finditer(rf'(\n(\t+)"{appid}"\n\2\{{\n)([\s\S]*?)(\n\2\}})', t)
              if any(k in x.group(3) for k in ('"LastPlayed"', '"LaunchOptions"'))), None)
    if m:
        lo = re.search(r'("LaunchOptions"\t+")([^"\n]*)(")', m.group(3))
        if lo:
            b = m.group(3)[:lo.start(2)] + value + m.group(3)[lo.end(2):]
            f.write_text(t[:m.start(3)] + b + t[m.end(3):])


# ---- dry replay ------------------------------------------------------------------------------------------------

def dry_variant(appid, cfg, v, idx):
    """Replays old lab/<id>/result-*.json as if they were this variant's run (no launch). Every 4th variant 'fails'."""
    files = [f for f in sorted((LAB / appid).glob("result-*.json")) if '"fps_avg": null' not in f.read_text()]
    row = {"name": v["name"], "env": v.get("env", {}), "stage": cfg.get("rank_stage", "scene"), "note": "DRY replay"}
    if idx % 4 == 3 or not files:
        row.update(status="aborted-safe", note="DRY: simulated abort (forbidden text)")
        return row
    r = json.loads(files[idx % len(files)].read_text())
    row.update(status="ok" if r.get("fps_avg") else "no-fps", fps_avg=r.get("fps_avg"), fps_min=r.get("fps_min"),
               p99_ms=r.get("frame_ms_p99"), gpu_ms=r.get("gpu_ms_avg"), fps_samples=r.get("fps_samples"), faults=0)
    return row


# ---- report ----------------------------------------------------------------------------------------------------

def rank(rows, rank_stage="scene"):
    good = [r for r in rows if r["status"] == "ok" and r.get("stage") == rank_stage and r.get("fps_avg")]
    other = [r for r in rows if r not in good]
    return sorted(good, key=lambda r: -r["fps_avg"]), other


def write_report(appid, cfg, rows, stamp, dry=False):
    good, other = rank(rows, cfg.get("rank_stage", "scene"))
    out = LAB / appid / f"SWEEP-{'DRY-' if dry else ''}{stamp}.md"
    L = [f"# Sweep {stamp} ({appid}){' [DRY REPLAY - not real data]' if dry else ''}", "",
         f"Matrix: {cfg.get('_matrix', '?')}", "",
         f"Window {cfg.get('window_s', 120)} s per variant after the scene is reached; Metal-HUD fps. The scene is the benchmark "
         "flow's end (prologue-type scene, not ComputerBase's open-world run): valid for A/B ranking, not proof of the 47-49 fps target. "
         "In-game settings are never changed by the sweep.", "",
         "| rank | variant | env | fps avg | fps min | p99 ms | GPU ms | faults |", "|--|--|--|--|--|--|--|--|"]
    for i, r in enumerate(good, 1):
        L.append(f"| {i} | {r['name']} | {' '.join(f'{k}={v}' for k, v in r['env'].items())} | {r['fps_avg']} | {r.get('fps_min')} | "
                 f"{r.get('p99_ms')} | {r.get('gpu_ms')} | {r.get('faults', 0)} |")
    L += ["", "## Not ranked (failed / not at the scene)", "", "| variant | status | stage | note |", "|--|--|--|--|"]
    for r in other:
        L.append(f"| {r['name']} | {r['status']} | {r.get('stage')} | {r.get('note', '')[:160]} |")
    out.write_text("\n".join(L) + "\n")
    if not dry:
        (LAB / appid / ".last-sweep").write_text(f"{time.time():.0f}\n{out}\n")
        (LAB / appid / "SWEEP-latest.json").write_text(json.dumps(rows, indent=1))
    return out


def status(appid):
    p = LAB / appid / ".last-sweep"
    return (time.time() - p.stat().st_mtime) / 3600 if p.exists() else None


def lane_g_busy():
    """Another process holds game lane G (runner claim lab/.lane-g-busy, pid alive): a sweep must not launch a game then.
    2026-11-11: a sweep started during a Claude lab run and fought it for the game (no numbers from the 13:36 run)."""
    try:
        g = json.loads((LAB / ".lane-g-busy").read_text())
        pid = int(g["pid"])
    except Exception:
        return None
    if pid == os.getpid():
        return None
    try:
        os.kill(pid, 0)
    except OSError:
        return None
    return g.get("task", "?")


def run_sweep(appid, matrix, dry=False, only=None, force=False):
    USER_GAMES = set(re.findall(r'"(\d+)"', re.search(r"^USER_GAMES = \{(.*?)\}", open(os.path.join(os.path.dirname(
        os.path.abspath(__file__)), "cursorfix.py")).read(), re.M).group(1)))  # never sweep the user's own games (RULES)
    if str(appid) in USER_GAMES:
        sys.exit(f"refusing sweep {appid}: the user's own game")
    cfg = json.loads(Path(matrix).read_text())
    cfg["_matrix"] = Path(matrix).name
    vs = [v for v in cfg["variants"] if not only or v["name"] in only]
    stamp = time.strftime("%Y%m%d-%H%M")
    rows = []
    if dry:
        rows = [dry_variant(appid, cfg, v, i) for i, v in enumerate(vs)]
        return write_report(appid, cfg, rows, stamp, dry=True), rows
    held = lane_g_busy()
    if held:
        print(f"sweep not started: lane G held by {held}", file=sys.stderr)
        return None, []
    why = guards(appid, force)
    if why:
        print("sweep not started:", why, file=sys.stderr)
        sys.exit(3)
    gl = load_gl()
    flow_f = LAB / appid / cfg.get("flow", "sweep-flow.json")  # 2026-11-08: "sweep-flow-menu.json" = no clicks
    steps = json.loads(flow_f.read_text())["steps"] if flow_f.exists() else None
    if not steps:
        sys.exit(f"no {flow_f}: author the click flow first")
    lock = LAB / appid / ".sweep.lock"
    lock.write_text(str(os.getpid()))
    # 2026-11-10 oversee: a deep dive's priority-2 matrix (H2 atomics) sat 9 h never queued while auto env sweeps ran.
    # <matrix>.ran marks "started for real" so local-worker can auto-queue priority matrices that never ran.
    Path(str(matrix) + ".ran").write_text(f"{time.time():.0f} {stamp}\n")
    logf = open(LAB / appid / f"sweep-{stamp}.log", "a")
    def log(m):
        logf.write(time.strftime("%H:%M:%S ") + m + "\n"); logf.flush()
    try:
        for v in vs:
            if guards_mid():
                log("stopping: " + guards_mid()); break
            log(f"variant {v['name']}")
            try:
                row = real_variant(gl, appid, cfg, steps, v, log)
            except Exception as e:   # one broken variant never kills the sweep
                row = {"name": v["name"], "env": v.get("env", {}), "status": "error", "stage": "?", "note": repr(e)[:200]}
            log(f"  -> {row['status']} fps={row.get('fps_avg')} {row.get('note', '')}")
            rows.append(row)
            write_report(appid, cfg, rows, stamp)   # after every variant: a crash keeps what ran
            if row.get("status") == "steam-busy":   # every later variant would stall the same way: re-queue the matrix
                Path(str(matrix) + ".queue").touch()
                log("stopping: Steam account in use on another computer; matrix re-queued"); break
            if row.get("user_present"):   # someone is at the Mac: later variants would stall too; retry later (max 3/day)
                cnt = Path(str(matrix) + ".userback")
                k = time.strftime("%Y%m%d")
                c = cnt.read_text().split() if cnt.exists() else []
                c = (c if c[:1] == [k] else [k, "0"])
                if int(c[1]) < 3:
                    cnt.write_text(f"{k} {int(c[1]) + 1}")
                    Path(str(matrix) + ".queue").touch()
                    log("stopping: clicks deferred (user present); matrix re-queued"); break
                log("clicks deferred (user present) 3 times today; not re-queued")
        # 2026-11-11 oversee: Steam wedged 01:18-03:00 and two matrices ended with every variant failed at 'launch'
        # (infrastructure, not the env under test); nothing re-queued them. Re-queue such a matrix, max 2 times a day.
        if rows and not any(r.get("status") == "ok" for r in rows) and all(
                r.get("status") == "steam-wedged" or r.get("stage") in ("launch", "?") for r in rows):
            cnt = Path(str(matrix) + ".failback")
            k = time.strftime("%Y%m%d")
            c = cnt.read_text().split() if cnt.exists() else []
            c = (c if c[:1] == [k] else [k, "0"])
            if int(c[1]) < 2:
                cnt.write_text(f"{k} {int(c[1]) + 1}")
                Path(str(matrix) + ".queue").touch()
                log("every variant failed before the game launched: matrix re-queued")
    finally:
        lock.unlink(missing_ok=True)
        logf.close()
    return write_report(appid, cfg, rows, stamp), rows


def guards_mid():
    for p in (Q / "PAUSE", LAB / "PAUSE"):
        if p.exists():
            return f"paused ({p})"
    return None if (LAB / "AWAY").exists() else "user back (AWAY removed)"


# ---- self test -------------------------------------------------------------------------------------------------

def selftest():
    _g = Q / "lab/.lane-g-busy"
    _bak = _g.read_text() if _g.exists() else None
    try:
        _g.write_text(json.dumps({"pid": os.getppid(), "task": "selftest-lane"}))   # a live pid that is not us
        assert lane_g_busy() == "selftest-lane", "live G claim must block sweeps"
        _g.write_text(json.dumps({"pid": 999999, "task": "dead"}))
        assert lane_g_busy() is None, "dead G claim must not block sweeps"
        _g.write_text(json.dumps({"pid": os.getpid(), "task": "self"}))
        assert lane_g_busy() is None, "own claim must not block"
    finally:
        if _bak is None: _g.unlink(missing_ok=True)
        else: _g.write_text(_bak)
    assert split_env({"MULLION_D3D12_METAL4": "0", "WINEMSYNC": "1", "D3DM_VENDOR_ID": "4318"}) == \
        ({"WINEMSYNC": "1", "D3DM_VENDOR_ID": "4318"}, {"MULLION_D3D12_METAL4": "0"}), "NotProton-dropped env -> launchctl"
    steps = [{"name": "start", "when": ["start game"], "click": [961, 780]},
             {"name": "slot", "when": ["change save slot"], "click": [961, 841], "times": 2},
             {"name": "pick", "when": ["empty"], "abort_unless": ["slot 2|empty"], "click": [961, 420]},
             {"name": "scene", "scene": True, "wait_s": 0, "when": ["prologue"], "stage": "scene"}]
    f = Flow(steps)
    assert f.feed("START GAME", 0)[0] == "click"
    assert f.feed("START GAME", 1) == ("wait", "start")           # no double click on a lingering screen
    assert f.feed("Change Save Slot\nNew Game", 2)[0] == "click"
    assert f.feed("Change Save Slot", 3)[0] == "click"            # second (hover-then-click) press
    assert f.feed("Change Save Slot", 4) == ("wait", "slot")
    assert f.feed("Slot 1 Player Lv 26\nEmpty", 5)[0] == "abort"   # never click near Player's save
    assert f.feed("Slot 1\nEmpty", 6)[0] == "click"
    assert f.feed("loading", 7)[0] == "wait"
    assert f.feed("The prologue", 8) == ("scene", "scene")
    # A2 path: New Game -> slot list with the user's save + Empty -> "No saved data found" dialog over that list
    a2 = [{"name": "newgame", "when": ["new game"], "click_text": r"^new game$"},
          {"name": "pick", "when": [r"^\s*empty\s*$"], "unless": ["no saved data found"], "safe_if": [r"^\s*empty\s*$"], "click_text": r"^empty$"},
          {"name": "yes", "when": ["no saved data found", r"^\s*yes\s*$"], "safe_if": ["no saved data found"],
           "click_text": r"^yes$"}]
    box = lambda x, y, t: (x, y, 0.04, 0.02, t)
    h = Flow(a2)
    assert h.feed("New Game", 0, [box(0.48, 0.83, "New Game")])[:3] == ("click", 960, 907)
    pick_lines = [box(0.05, 0.66, "1 Lv. 26"), box(0.05, 0.70, "Player"), box(0.48, 0.38, "Empty"), box(0.7, 0.38, "Empty")]
    assert h.feed("1 Lv. 26\nPlayer\nEmpty\nEmpty", 1, pick_lines)[:3] == ("click", 960, 421)   # the Empty box, top-left first
    dlg = "No saved data found.\nThis will overwrite the current slot and\nYes\nNo\nPlayer\n1 Lv. 26\nEmpty"
    assert h.feed(dlg, 2, [box(0.48, 0.57, "Yes"), box(0.05, 0.70, "Player")])[0] == "click"
    t = Flow([dict(a2[0], times=2)] + a2[1:])   # times=2 step whose 1st press landed: advance (A2 run 0729 stalled)
    assert t.feed("New Game", 0, [box(0.48, 0.83, "New Game")])[0] == "click"
    assert t.feed("1 Lv. 26\nPlayer\nEmpty\nEmpty", 1, pick_lines)[:3] == ("click", 960, 421), "stalled after landed press"
    r = Flow(a2[1:2])   # presses that did not land: pressed again after rearm_s, at most "rearms" times
    el = [box(0.48, 0.38, "Empty")]
    assert r.feed("Empty", 0, el)[0] == "click" and r.feed("Empty", 5, el)[0] == "wait" and r.feed("Empty", 30, el)[0] == "wait"
    assert r.feed("Empty", 46, el)[0] == "click"                      # 1st rearm (stuck since 5 s)
    assert r.feed("Empty", 90, el)[0] == "wait" and r.feed("Empty", 131, el)[0] == "click"   # 2nd rearm
    assert r.feed("Empty", 140, el)[0] == "wait" and r.feed("Empty", 400, el)[0] == "wait"   # no 3rd
    rf = Flow(a2[1:2]); jl = [box(0.05, 0.70, "Player"), box(0.48, 0.38, "Empty")]   # rearm while the user's save shows
    assert rf.feed("Player\nEmpty", 0, jl)[0] == "click" and rf.feed("Player\nEmpty", 5, jl)[0] == "wait"
    assert rf.feed("Player\nEmpty", 50, jl)[:4] == ("click", 960, 421, "pick")
    rj = Flow(a2[1:2])  # a rearmed press keeps the FORBID/safe_if proof: Player alone never gets one
    rj.feed("Empty", 0, el); rj.feed("Player 1 Lv. 26\nEmpty", 5, el)
    assert rj.feed("Player 1 Lv. 26", 60, [box(0.05, 0.70, "Player")])[0] != "click"
    k = Flow(a2[2:])   # a dialog about a slot WITH data never gets its Yes
    assert k.feed("Overwrite saved data?\nYes\nNo\nPlayer", 0, [box(0.48, 0.57, "Yes")])[0] != "click"
    k = Flow(a2[1:2]); k.feed("Player\nEmpty", 0, [box(0.48, 0.38, "Empty")])
    assert k.feed("Player\nEmpty", 1, [box(0.48, 0.38, "Empty")])[0] == "wait"   # click not landed yet: watch, no abort
    k.unclick()
    assert k.feed("Player\nEmpty", 2, [box(0.48, 0.38, "Empty")])[0] == "click"  # gclick failed -> clicked again
    k = Flow(a2[1:2])  # an Empty box is required; Player alone aborts
    assert k.feed("Player\n1 Lv. 26", 0, [box(0.05, 0.70, "Player")])[0] != "click"
    kf = Flow([{"name": "tip", "when": ["F Close"], "click_text": "^F Close$"},
               {"name": "lineup", "when": [], "unless": ["F Close", r"^\s*Yes\.\s*$"], "key": "f"}])
    assert kf.feed("F Close", 0, [box(0.48, 0.75, "F Close")])[0] == "click"
    assert kf.feed("", 1, []) == ("key", "f", "lineup")
    kt = Flow([{"name": "tip", "when": ["F Close"], "click_text": "^F Close$", "times": 2},
               {"name": "lineup", "when": [], "unless": ["F Close"], "key": "f"}])   # 13:36 stall: tip x2 never came
    assert kt.feed("F Close", 0, [box(0.48, 0.75, "F Close")])[0] == "click" and kt.feed("", 20, []) == ("key", "f", "lineup")
    g = Flow(steps[:3])
    g.feed("Start game", 0); g.feed("loading", 1)
    assert g.feed("overwrite save data? Yes", 2)[0] != "click"     # watched, never clicked
    # ranking / report on fake rows
    rows = [{"name": "a", "env": {}, "status": "ok", "stage": "scene", "fps_avg": 20.0},
            {"name": "b", "env": {"X": "1"}, "status": "ok", "stage": "scene", "fps_avg": 25.5},
            {"name": "c", "env": {}, "status": "aborted-safe", "stage": "pick", "note": "x"},
            {"name": "d", "env": {}, "status": "ok", "stage": "menu", "fps_avg": 99.0}]   # menu fps is never ranked
    good, other = rank(rows)
    assert [r["name"] for r in good] == ["b", "a"] and len(other) == 2
    # HUD window: 3 frames of 10 ms, 1 s window -> 100 fps
    h = hud_window("metal-HUD: 1,0,0,10.0,5.0,10.0,5.0,10.0,5.0\n", 1)
    assert h["fps_avg"] == 100.0 and h["gpu_ms"] == 5.0, h
    # dry replay end to end in a temp lab
    global LAB
    with tempfile.TemporaryDirectory() as td:
        LAB = Path(td)
        (LAB / "1").mkdir()
        (LAB / "1" / "result-1.json").write_text(json.dumps({"fps_avg": 30.1, "fps_min": 20, "frame_ms_p99": 40, "gpu_ms_avg": 22, "fps_samples": 9}))
        m = Path(td) / "m.json"
        m.write_text(json.dumps({"variants": [{"name": f"v{i}", "env": {"E": str(i)}} for i in range(5)]}))
        out, rows = run_sweep("1", m, dry=True)
        t = out.read_text()
        assert "DRY REPLAY" in t and "v0" in t and "aborted-safe" in t and (out.name.startswith("SWEEP-DRY-")), t
    print("sweep selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if os.environ.get("RUNNER_LANE", "").startswith("S") and a[:1] != ["--selftest"] and a[:1] != ["--status"]:
        print(f"REFUSED: sweep from system lane {os.environ['RUNNER_LANE']}; only game lane G launches games. "
              "Queue it instead: touch <matrix>.json.queue", file=sys.stderr); sys.exit(3)
    if a[:1] == ["--selftest"]:
        selftest()
    elif a[:1] == ["--status"]:
        h = status(a[1]); print("never" if h is None else f"{h:.1f} h ago")
    elif len(a) >= 2:
        only = a[a.index("--only") + 1].split(",") if "--only" in a else None
        out, rows = run_sweep(a[0], a[1], dry="--dry" in a, only=only, force="--force" in a)
        print(out)
    else:
        print(__doc__)
