#!/usr/bin/env python3
"""Game lab: install one owned Steam game at a time through NotProton, test it, and remove it again.

  game-lab.py can-run                 exit 0 if the Mac is free to launch a game (user idle 20 min, or coexistence mode
                                      passed its self-check; no game running)
  game-lab.py coexist [check]         coexistence mode status / force a fresh self-check (lab/coexist/OFF disables it)
  game-lab.py can-install             same, but 5 min idle (installing only restarts Steam)
  game-lab.py owned APPID|NAME     exit 0 if owned (Steam library/localconfig, Heroic Epic/GOG); use before queuing a game task
  game-lab.py candidates [N]          owned Windows games not installed/tested, ranked by first-run EULA/launcher risk (lab/first-run-risk.json)
  game-lab.py free-pool [--force]     refresh free-to-play/demo/free-weekend candidates into the ranked cache
  game-lab.py claim APPID             claim a free game's license via steam://install (never signs in or pays)
  game-lab.py install APPID [--rosetta]
  game-lab.py progress APPID          download state
  game-lab.py resume APPID            restart the lab's download after Steam stopped it (keeps downloaded data)
  game-lab.py run APPID [SECONDS]     launch, record logs/screenshots/frame stats, stop; writes lab/APPID/result-*.json
  game-lab.py remediate APPID CLASS.. apply the REMEDIATIONS fix for failure classes to the game's prefix (no run)
  game-lab.py shot FILE.png           screenshot of the lab game window / Lab Screen only (full screen only while the user is
                                      away; use this, not screencapture: only the helper has Screen Recording)
  game-lab.py ui SCRIPT|FILE          run AppleScript with Accessibility (click Steam launch-option choosers etc.)
  game-lab.py uninstall APPID         remove a game the lab installed (never one the user installed)
  game-lab.py state                   show lab state
  game-lab.py compat APPID            show the compat-db settings run would try first (lab/compat-db.json, see knowledge/compat-sources.md)
  game-lab.py preflight APPID         read-only static PE scan (arch, DirectX imports, anti-cheat markers); run() does this first
                                      and records blocked-ac without launching when a kernel-level anti-cheat marker is found
A run that looks failed (wine exited early / never started) with a remediable failure class is fixed once
(winetricks in compatdata/APPID/pfx, registry backed up) and retried once; the result records "remediation".
Only games listed as installed_by_lab in lab/state.json are ever removed.
"""
import urllib.parse
import fnmatch, importlib.util, json, os, plistlib, re, shlex, shutil, signal, struct, subprocess, sys, time, urllib.request
from datetime import datetime
from pathlib import Path

STEAM = Path.home() / "Library/Application Support/Steam"
APPS = STEAM / "steamapps"
CONFIG = STEAM / "config/config.vdf"
LAB = Path.home() / "claude-queue/lab"
STATE = LAB / "state.json"
LAUNCHERS = Path.home() / "Library/Application Support/notproton/launchers"
TOOL_FEX, TOOL_ROSETTA = "notproton-fex-41073", "notproton-fex-rosetta-41073"
MIN_FREE_GB = 150
LAB.mkdir(parents=True, exist_ok=True)


def dd2_lessons_first(appid):
    # 2026-11-11: a NEW game starts with the GENERIC items of knowledge/dd2-lessons.md (tested on DD2 first)
    lessons = Path.home() / "claude-queue/knowledge/dd2-lessons.md"
    game = LAB / str(appid)
    if not lessons.exists() or game.exists():
        return
    generic = [ln for ln in lessons.read_text(errors="ignore").splitlines() if "GENERIC" in ln and not ln.startswith("#")]
    game.mkdir(parents=True, exist_ok=True)
    (game / "GENERIC-FIRST.md").write_text(
        "# Apply/test these first (from knowledge/dd2-lessons.md, GENERIC items)\n\n" + "\n".join(generic) + "\n")


def load():
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {"active": None, "games": {}}


def save(s):
    STATE.write_text(json.dumps(s, indent=1))


def sh(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def idle_seconds():
    """Seconds since the last real keyboard/mouse/trackpad event. Not ioreg HIDIdleTime: virtual HID devices (Steam's
    Valve virtual controller, VirtualHIDControl) reset it every ~0.2 s, so it read 0 all day on 2026-11-03 and every
    lab click was deferred as "user present" while nobody had touched the Mac for hours. CGEventSource counts only
    input events (kCGAnyInputEventType), so a phantom gamepad does not count, a real or Sunshine-streamed user does."""
    try:
        import ctypes
        cg = ctypes.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
        f = cg.CGEventSourceSecondsSinceLastEventType
        f.restype, f.argtypes = ctypes.c_double, [ctypes.c_int32, ctypes.c_uint32]
        v = f(1, 0xFFFFFFFF)  # kCGEventSourceStateHIDSystemState, kCGAnyInputEventType
        if v >= 0:
            # our own screen_click() events count as input too (they held a 2nd ingame click back 2 min, 2026-11-03):
            # if the last event fell inside our click window, idle = idle before our click + time since it started
            try:
                syn = json.loads((LAB / "coexist" / "synthetic.json").read_text())
                last = time.time() - v
                # an event BEFORE the window counts too: idle_before was measured at its start (already excusing older
                # windows), so a real event before it is in idle_before. Only [start, end] excused the last click, and the
                # next click request overwrote it: the previous lab click then read as "user present" and deferred every
                # second click for 2 min (DD2 New Game path, 2026-11-10)
                if last <= syn["end"] + 0.5:
                    return syn["idle_before"] + (time.time() - syn["start"])
            except Exception:
                pass
            return v
    except Exception:
        pass
    out = sh("ioreg", "-c", "IOHIDSystem").stdout
    m = re.search(r'"HIDIdleTime" = (\d+)', out)
    return int(m.group(1)) / 1e9 if m else 0


WINE_RE = r"(^|/)(wineserver(-arm64)?|wine(64)?-preloader)( |$)|notproton/runners/[^ ]*/wineserver-x86( |$)"
# 2026-11-13: matched against executable paths only (ps comm), never argv: swarm/llm python prompts mention "wineserver".
WINE_COMM_RE = r"(^|/)(wineserver(-arm64)?|wine(64)?-preloader)$|notproton/runners/[^ ]*/wineserver-x86$"


def wine_running():
    # The Rosetta runner's server is bin/wineserver-x86. Without it, every Rosetta run was recorded as wine_started=false /
    # no-launch with fps samples and no Metal trace (Crime Scene Cleaner 2026-11-04). Scoped to NotProton's runners: the
    # user's own CrossOver Preview also runs a wineserver-x86.
    return any(re.search(WINE_COMM_RE, c.strip()) for c in sh("ps", "-axo", "comm=").stdout.splitlines())


def free_gb():
    st = os.statvfs(str(STEAM))
    return st.f_bavail * st.f_frsize / 1e9


# Coexistence mode (2026-11-01): lab games run on the BetterDisplay virtual "Lab Screen" (diagonal to the main display,
# corner contact only) while tools/coexist/labguard.js (run by tools/shot-daemon.sh) moves any lab window off the main
# display and gives focus back to the user's app. When its self-check passes, launches no longer wait for the user to be
# idle; when it fails, the 20 min idle gate is the fallback. lab/PAUSE still stops everything; lab/coexist/OFF disables it.
COEXIST = LAB / "coexist"
SELFCHECK = COEXIST / "selfcheck.json"
GUARD_ON, GUARD_STATE = COEXIST / "guard.on", COEXIST / "guard-state.json"
SELFCHECK_MAX_AGE = 6 * 3600
USER_PRESENT_S = 120  # real HID idle below this = someone is at the Mac (AWAY can be stale): no real clicks/keys/full shots


def user_present():
    return idle_seconds() < USER_PRESENT_S


def front_app():
    """Name of the user's frontmost app (lsappinfo needs no permission)."""
    out = sh("lsappinfo", "info", sh("lsappinfo", "front").stdout.strip()).stdout
    m = re.match(r'\s*"([^"]*)"', out)
    return m.group(1) if m else ""


def lab_screen_reassert():
    """Lab Screen must touch the main display only at a corner. Its placement drifted to (1920,0) (edge-sharing) on
    2026-11-04 21:20 and failed the self-check until fixed by hand; re-assert it before each self-check.
    Returns "ok", "fixed" or "failed: ..."."""
    test = Path(__file__).resolve().parent.parent / "tests/lab-screen-diagonal-test.sh"
    try:
        if subprocess.run(["bash", str(test)], capture_output=True, timeout=20).returncode == 0:
            return "ok"
        subprocess.run(["/Applications/BetterDisplay.app/Contents/MacOS/BetterDisplay", "set", "-name=Lab Screen",
                        "-placement=-1920x-1080"], capture_output=True, timeout=20)
        time.sleep(2)
        ok = subprocess.run(["bash", str(test)], capture_output=True, timeout=20).returncode == 0
        return "fixed" if ok else "failed: placement still shares an edge after BetterDisplay set"
    except Exception as e:
        return f"failed: {e}"


def coexist_selfcheck(timeout=40):
    """Ask the shot daemon to run labguard.js selfcheck (probe window must leave the main display and focus must come
    back to the user's app within 1 s, window-only capture must work). Saves lab/coexist/selfcheck.json."""
    COEXIST.mkdir(exist_ok=True)
    placed = lab_screen_reassert()
    req = LAB / "shot-req"; req.mkdir(exist_ok=True)
    name = f"coexist-{os.getpid()}-{time.time():.0f}"
    res = req / f"{name}.check.json"
    (req / f"{name}.check").write_text("")
    for _ in range(timeout):
        time.sleep(1)
        if res.exists():
            time.sleep(0.3)
            try:
                d = json.loads(res.read_text())
            except Exception as e:
                d = {"ok": False, "problems": [f"unreadable self-check result: {e}"]}
            break
    else:
        (req / f"{name}.check").unlink(missing_ok=True)
        d = {"ok": False, "problems": ["shot daemon did not answer the self-check (tools/shot-daemon.sh not running?)"]}
    d.pop("displays", None)
    d["placement"] = placed
    d["checked"] = time.time()
    SELFCHECK.write_text(json.dumps(d, indent=1))
    for f in req.glob(f"{name}.check*"):
        f.unlink(missing_ok=True)
    return d


def coexist_ok(refresh=True):
    """(ok, why). Uses a self-check younger than 6 h, else runs a new one (a ~0.3 s near-invisible probe window)."""
    if (COEXIST / "OFF").exists():
        return False, "coexistence disabled (lab/coexist/OFF)"
    try:
        d = json.loads(SELFCHECK.read_text())
    except Exception:
        d = {}
    lg = Path(__file__).resolve().parent / "coexist/labguard.js"   # a result older than the guard's code predates its fixes
    if refresh and (not d or time.time() - d.get("checked", 0) > SELFCHECK_MAX_AGE
                    or (lg.exists() and d.get("checked", 0) < lg.stat().st_mtime)):
        d = coexist_selfcheck()
    if not d.get("ok"):
        return False, "coexistence self-check failed: " + "; ".join(d.get("problems") or ["never run"])
    return True, "coexistence self-check ok"


GAMEISH = re.compile(r"steam|wine|crossover|\.exe$|preloader", re.I)


ROSETTA_PROBE = Path.home() / "Library/Application Support/notproton/runners/crossover-27.0.0.41073-fex/CrossOver/bin/wineserver-x86"


def rosetta_ok(wait_s=20):
    """False if an x86_64-only program does not finish within wait_s (2026-11-07: after a lldb attach to a Rosetta game,
    every new x86_64 process hung in state U until a restart, so lab runs only hung). `arch -x86_64 /usr/bin/true` still
    worked then, so the probe is an x86_64-only binary. A hung probe cannot be killed: a hang verdict is kept 30 min
    in lab/.rosetta-hung so probes do not pile up."""
    mark = LAB / ".rosetta-hung"
    if mark.exists() and time.time() - mark.stat().st_mtime < 1800:
        return False
    if not ROSETTA_PROBE.exists():
        return True
    p = subprocess.Popen([str(ROSETTA_PROBE), "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         start_new_session=True)
    for _ in range(wait_s * 4):
        if p.poll() is not None:
            mark.unlink(missing_ok=True)
            return True
        time.sleep(0.25)
    mark.write_text(f"{time.ctime()} probe pid {p.pid} did not finish in {wait_s} s\n")
    return False


def can_run(quiet=False, need_idle_min=20):
    """Launching a game needs the user away 20 min, or a passing coexistence self-check; installing only restarts Steam,
    so 5 min idle is enough without coexistence."""
    reasons = []
    if (LAB / "PAUSE").exists():
        reasons.append("lab/PAUSE exists")
    # lab/AWAY exists while the user has said they are away; the HID idle counter gets reset by other apps.
    if not (LAB / "AWAY").exists() and idle_seconds() < need_idle_min * 60:
        ok, why = coexist_ok()
        front = front_app()
        if not ok:
            reasons.append(f"user active ({idle_seconds()/60:.0f} min idle, need {need_idle_min}); {why}")
        elif GAMEISH.search(front):
            # the user is in Steam or playing a game: no Steam restarts, no GPU competition
            reasons.append(f"user active in {front} (coexistence leaves Steam/games alone)")
    if wine_running():
        reasons.append("a game/Wine is running")
    elif not rosetta_ok():
        reasons.append("Rosetta is hung: x86_64 programs hang at launch (state U); a Mac restart clears it (NEEDS-USER.md)")
    if free_gb() < MIN_FREE_GB:
        reasons.append(f"only {free_gb():.0f} GB free")
    if not quiet:
        print("ok" if not reasons else "; ".join(reasons))
    return not reasons


def installed_ids():
    return {re.search(r"appmanifest_(\d+)", p.name).group(1) for p in APPS.glob("appmanifest_*.acf")}


def app_info(appid):
    try:
        d = json.load(urllib.request.urlopen(
            f"https://store.steampowered.com/api/appdetails?appids={appid}&filters=basic,platforms", timeout=20))
        d = d[str(appid)]
        return d["data"] if d.get("success") else None
    except Exception:
        return None


RISK = LAB / "first-run-risk.json"
NEEDS_USER = Path.home() / "claude-queue/NEEDS-USER.md"
EULA_PUBLISHERS = ("paradox", "larian", "keen software", "electronic arts", "ubisoft", "rockstar", "take-two",
                   "2k", "activision", "blizzard", "bethesda", "square enix", "konami", "bandai", "wargaming",
                   "gearbox", "epic games", "riot", "deep silver", "embracer")


def played_ids():
    """appids the user has launched at least once (Steam localconfig LastPlayed > 0)."""
    out = set()
    for f in (STEAM / "userdata").glob("*/config/localconfig.vdf"):
        for m in re.finditer(r'"(\d+)"\s*\{([^{}]*)\}', f.read_text(errors="ignore")):
            lp = re.search(r'"LastPlayed"\s+"(\d+)"', m.group(2))
            if lp and int(lp.group(1)) > 0:
                out.add(m.group(1))
    return out


AWACY = LAB / "awacy-games.json"  # AreWeAntiCheatYet games.json (Linux/Proton status), refreshed weekly
AWACY_URL = "https://raw.githubusercontent.com/AreWeAntiCheatYet/AreWeAntiCheatYet/HEAD/games.json"
NO_MAC_AC = ("Easy Anti-Cheat", "BattlEye", "Vanguard", "EA Javelin", "EA anticheat", "NEAC", "Anti-Cheat Expert", "Arkos",
             "XIGNCODE", "nProtect", "mhyprot", "miHoYo", "Hyperion", "Yidun")
_NAMES = {}


def _norm(n):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"[™®©]", "", n or "").lower())


def name_match(g, appid):
    """AWACY entries without a Steam store id (Battlefield REDSEC slipped through on 2026-11-06) match by store name."""
    if appid not in _NAMES:
        inf = full_info(appid) if not _NAMES.get("_off") else None
        _NAMES[appid] = _norm((inf or {}).get("name"))
    return bool(_NAMES[appid]) and _norm(g.get("name")) == _NAMES[appid]


def anticheat_block(appid):
    """Reason string if the game cannot run on macOS Wine because of anti-cheat, else ''. Hard skip, never bypassed:
    Broken/Denied on Linux never works here, and EAC/BattlEye 'Supported' relies on Linux-only runtimes that do not
    exist for macOS (NotProton #187: 'anti-cheat not supported on macOS'). Lost Ark (EAC) took a lab slot on Oct 31."""
    try:
        if not AWACY.exists() or time.time() - AWACY.stat().st_mtime > 7 * 86400:
            data = urllib.request.urlopen(AWACY_URL, timeout=30).read()
            json.loads(data)  # only cache valid JSON
            AWACY.write_bytes(data)
        games = json.loads(AWACY.read_text())
    except Exception:
        return ""
    names = None
    for g in games:
        if str((g.get("storeIds") or {}).get("steam")) == str(appid) or (not (g.get("storeIds") or {}).get("steam") and name_match(g, appid)):
            ac = [a for a in g.get("anticheats") or [] if any(n.lower() in a.lower() for n in NO_MAC_AC)]
            if g.get("status") in ("Broken", "Denied") or ac:
                return f"anti-cheat: {', '.join(g.get('anticheats') or [])} ({g.get('status')} on Linux; no macOS runtime)"
    return ""


def active_account():
    """Account id (userdata folder name) of the Steam user that signs in automatically / most recently."""
    try:
        t = (STEAM / "config/loginusers.vdf").read_text(errors="ignore")
        users = re.findall(r'"(7656\d{13})"\s*\{([^}]*)\}', t)
        best = max(users, key=lambda u: ('"MostRecent"\t\t"1"' in u[1] or '"AutoLogin"\t\t"1"' in u[1],
                                         int((re.search(r'"timestamp"\s+"(\d+)"', u[1]) or [0, 0])[1])))
        return str(int(best[0]) - <steamid>)
    except Exception:
        return ""


def account_knows(appid):
    """True if the signed-in account's localconfig mentions the app (played or licensed there). appcache/librarycache
    is shared by every account on this Mac, and family sharing excludes free games and demos, so a free game or demo
    from the other account never downloads (Airline Manager, Airport Control 27 Demo on Oct 31)."""
    acct = active_account()
    f = STEAM / "userdata" / acct / "config/localconfig.vdf"
    if not acct or not f.exists():
        return True  # unknown: don't filter
    return f'"{appid}"' in f.read_text(errors="ignore")


def content_log_activity(appid, since=0.0):
    """Steam's own download log (the .acf byte counters are not updated while downloading: Lost Ark showed 0.0 GB
    for 50 min while content_log said 'update started ... download 0/131 GB' at ~370 Mbps). Returns
    {'started': bool, 'total_gb': float, 'finished': bool, 'canceled': bool, 'last': epoch, 'failed': str, 'failed_at': epoch}.
    'failed' is Steam's reason when the newest update attempt ended without finishing (Tower of Fantasy, Nov 1:
    'Staged file validation failed' -> Update Paused; the lab kept waiting on its 2 h stall timer)."""
    out = {"started": False, "total_gb": 0.0, "finished": False, "canceled": False, "last": 0.0,
           "failed": "", "failed_at": 0.0}
    pat = re.compile(r"^\[(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\] AppID %s (.*)$" % re.escape(str(appid)))
    for name in ("content_log.previous.txt", "content_log.txt"):
        try:
            lines = (STEAM / "logs" / name).read_text(errors="ignore").splitlines()
        except Exception:
            continue
        for l in lines:
            m = pat.match(l)
            if not m:
                continue
            ts = datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S").timestamp()
            if ts < since:
                continue
            msg = m.group(2)
            out["last"] = max(out["last"], ts)
            d = re.search(r"update started : download \d+/(\d+)", msg)
            if d:
                out["started"], out["total_gb"] = True, round(int(d.group(1)) / 1e9, 2)
                out["failed"], out["failed_at"] = "", 0.0  # a new attempt clears an older failure
            if re.search(r"Downloading|preallocated", msg):
                out["started"] = True
            if "finished update" in msg:
                out["finished"] = True
            if "update canceled" in msg:
                out["canceled"] = True
                c = re.search(r"update canceled : ([^(]*)", msg)
                if c and c.group(1).strip() not in ("Priority", "Disabled"):  # pre-empted by another app, not a failure
                    out["failed"], out["failed_at"] = c.group(1).strip(), ts
            r = re.search(r"removed from schedule \(result ([^,]+),", msg)
            if r and r.group(1).strip() != "No Error" and not out["finished"]:
                out["failed"] = out["failed"] or r.group(1).strip()
                out["failed_at"] = out["failed_at"] or ts
    return out


def needs_user_ids():
    """appids with an open NEEDS-USER marker (any mention in NEEDS-USER.md, or blocked status in lab state)."""
    ids = set(re.findall(r"\((\d{4,8})\)", NEEDS_USER.read_text(errors="ignore"))) if NEEDS_USER.exists() else set()
    ids |= {a for a, g in load()["games"].items() if g.get("status") in ("blocked-user", "blocked")}
    return ids


def focus_ids():
    """appids the user picked to get working first (lab/FOCUS, one per line; user, 2026-11-05: Dragon's Dogma 2)."""
    try:
        return [l.split()[0] for l in (LAB / "FOCUS").read_text().splitlines() if l.strip()]
    except Exception:
        return []


def score_risk(info, played, tier=None, kb_hit=False):
    """Lab priority, lower = tested sooner. User rule (2026-11-05): the lab exists to make Windows games that do not run
    on this Mac at all work, best games first; going from not running to running beats polishing. So: no native macOS
    build first, then the most-loved games (Steam reviews, Metacritic). EULAs are accepted by the lab (2026-11-04), so
    they no longer cost; only real blockers (third-party account sign-in, anti-cheat) push a game back. Returns (score, reasons)."""
    import math
    r, why = 10.0, []
    def add(d, w):
        nonlocal r
        r += d
        why.append(w)
    if (info.get("platforms") or {}).get("mac"):
        add(20, "has a native macOS build (already playable here; every Windows-only game goes first)")
    else:
        add(0, "Windows-only: does not run on this Mac without the lab")
    recs = ((info.get("recommendations") or {}).get("total") or 0)
    if recs:
        add(-min(6.0, round(math.log10(recs), 1)), f"{recs:,} Steam reviews")
    mc = ((info.get("metacritic") or {}).get("score") or 0)
    if mc >= 85:
        add(-2, f"Metacritic {mc}")
    elif mc >= 75:
        add(-1, f"Metacritic {mc}")
    if info.get("type") == "demo":
        add(3, "demo, not the full game")
    if info.get("ext_user_account_notice"):
        add(3, "third-party account sign-in required (needs the user)")
    if re.search(r"easy anti-?cheat|battleye|vanguard|anti-?cheat", json.dumps(info), re.I):
        add(2, "anti-cheat (likely unlaunchable; deprioritised, never bypassed)")
    if played:
        add(-0.5, "already launched once in Steam")
    if tier in ("platinum", "gold"):
        add(-0.5, f"ProtonDB {tier}")
    return round(r, 1), why


def full_info(appid):
    try:
        d = json.load(urllib.request.urlopen(f"https://store.steampowered.com/api/appdetails?appids={appid}", timeout=20))
        d = d[str(appid)]
        return d["data"] if d.get("success") else None
    except Exception:
        return None


def scan_verdict(info):
    """Return (status, why) to record for an appdetails result, or None if it is a Windows game to keep.
    info None = appdetails success=false / fetch failed: unknown, not evidence of a non-Windows title."""
    if not info:
        return ("unknown", "appdetails success=false or fetch failed; store page not found (not verified)")
    if info.get("type") not in ("game", "demo"):
        return ("skipped", f"not a game (store type={info.get('type')})")
    if not (info.get("platforms") or {}).get("windows"):
        return ("skipped", "not a Windows game")
    return None


FREE_POOL = LAB / "free-pool.json"
FREE_WEEKEND_BONUS = -50  # a live free weekend outranks every normal candidate (not the user's FOCUS pin, -100)
FREE_SEARCH = ("https://store.steampowered.com/search/results/?query&count=50&json=1&infinite=1&os=win"
               "&category1={cat}&filter=topsellers&start={start}")


def _store_rows(url):
    """[(appid, name, discount_pct)] from one Steam store search page (keyless, public)."""
    try:
        h = json.load(urllib.request.urlopen(url, timeout=30)).get("results_html", "")
    except Exception:
        return []
    rows = []
    for blk in h.split("data-ds-appid=")[1:]:  # each chunk = one row, appid first, then its title and discount
        m = re.match(r'"(\d+)"', blk)
        nm = re.search(r'class="title">([^<]*)<', blk)
        dc = re.search(r'data-discount="(\d+)"', blk)
        if m:
            rows.append((m.group(1), nm.group(1) if nm else "", int(dc.group(1)) if dc else 0))
    return rows


def free_weekends():
    """appids of Windows games that are free to keep playing right now through a Steam free weekend: discount 100% on a
    normally paid game (store specials sorted by price, cheapest first). Verified per game with appdetails."""
    out = []
    for start in (0, 50):
        for a, name, d in _store_rows("https://store.steampowered.com/search/results/?query&count=50&json=1&infinite=1"
                                      f"&specials=1&os=win&category1=998&sort_by=Price_ASC&start={start}"):
            if d == 100:
                inf = full_info(a) or {}
                po = inf.get("price_overview") or {}
                if not inf.get("is_free") and po.get("discount_percent") == 100 and po.get("initial", 0) > 0:
                    out.append(a)
                time.sleep(1.5)
    return out


def free_pool_refresh(max_new=12, max_age_h=6):
    """Add free-to-play games and demos (Windows-only, best-loved first) to the candidate cache (first-run-risk.json, same
    score_risk priority as owned games) and live free-weekend games with a bonus. Keeps lab lists in lab/free-pool.json.
    Anti-cheat (anticheat_block), account sign-in notices and tools are skipped; macOS-native games are not added (user:
    Windows-only first). Never claims or installs anything: claiming happens in claim_free() when a game is picked."""
    try:
        pool = json.loads(FREE_POOL.read_text())
    except Exception:
        pool = {"ts": 0, "items": {}, "weekend": []}
    if time.time() - pool.get("ts", 0) < max_age_h * 3600 and not os.environ.get("FREE_POOL_FORCE"):
        return pool
    s = load()
    seen = set(s["games"]) | installed_ids()
    try:
        cache = json.loads(RISK.read_text())
    except Exception:
        cache = {}
    try:
        tiers = json.loads((LAB / "protondb-tiers.json").read_text())
    except Exception:
        tiers = {}
    weekend = free_weekends()
    for a, c in list(cache.items()):  # a weekend is over, or an anti-cheat entry slipped in before the check got stricter
        if c.get("free") and (anticheat_block(a) or (c.get("free") == "weekend" and a not in weekend)):
            if c.get("free") == "weekend" and a not in weekend and not anticheat_block(a):
                c["free"] = "f2p"
                c["first_run_risk"] = round(c["first_run_risk"] - FREE_WEEKEND_BONUS, 1)
                c["reasons"] = [w for w in c["reasons"] if "free weekend" not in w]
            else:
                cache.pop(a)
                pool["items"].pop(a, None)
        elif c.get("weekend") and a not in weekend:
            c.pop("weekend", None)
    todo = [(a, "weekend") for a in weekend]
    for kind in ("f2p", "demo"):  # f2p = games (category1 998) tagged Free to Play (tags=113); demo = category1 10
        for start in (0, 50, 100):
            url = FREE_SEARCH.format(cat=998 if kind == "f2p" else 10, start=start)
            if kind == "f2p":
                url += "&tags=113"
            todo += [(a, kind) for a, _, _ in _store_rows(url)]
    added = 0
    for a, kind in dict.fromkeys(todo):
        if added >= max_new:
            break
        if a in seen or (a in cache and cache[a].get("v") == 2 and (cache[a].get("free") or kind != "weekend")):
            if a in cache and kind == "weekend" and cache[a].get("free") in ("f2p", "demo"):  # already pooled: promote
                cache[a].update(free="weekend", first_run_risk=round(cache[a]["first_run_risk"] + FREE_WEEKEND_BONUS, 1))
                cache[a]["reasons"].append("live Steam free weekend: playable only while it lasts, so first")
            continue
        info = full_info(a)
        time.sleep(1.5)
        if scan_verdict(info) or (info.get("platforms") or {}).get("mac"):
            continue
        if kind != "weekend" and not (info.get("is_free") or info.get("type") == "demo"):
            continue
        if info.get("ext_user_account_notice") or anticheat_block(a):
            continue
        if re.search(r"(?i)steamvr|valve index|wallpaper engine|dedicated server|\bsdk\b|soundtrack|benchmark tool", info.get("name", "")):
            continue
        score, why = score_risk(info, a in played_ids(), (tiers.get(a) or {}).get("tier"))
        if kind == "weekend":
            score += FREE_WEEKEND_BONUS
            why.append("live Steam free weekend: playable only while it lasts, so first")
        else:
            why.append("free to play" if kind == "f2p" else "demo")
        cache[a] = {"name": info.get("name"), "first_run_risk": round(score, 1), "reasons": why, "v": 2, "free": kind,
                    "played": False, "ts": datetime.now().isoformat(timespec="seconds")}
        pool["items"][a] = {"name": info.get("name"), "kind": kind, "score": round(score, 1)}
        added += 1
    RISK.write_text(json.dumps(cache, indent=1))
    pool.update(ts=time.time(), weekend=weekend)
    pool.setdefault("created", time.time())
    FREE_POOL.write_text(json.dumps(pool, indent=1))
    return pool


CLAIM_BUTTONS = {"install": "install", "eula": "accept"}  # the ONLY buttons claim_free ever presses; never purchase/cart/sign-in


def claim_dialog_step(appid, name, tmp, where="per-game EULA in Steam's free-license install dialog; Accept clicked by game-lab claim_free"):
    """One look at Steam's dialog on the Lab Screen: OCR it and press Install (install dialog) or Accept (per-game EULA,
    standing permission 2026-11-04, logged in lab/AGREEMENTS.md). Returns what was pressed, 'cancel-only' for any other
    dialog (never pressed), or ''. Lab Screen image 1920x1080 = global points (-1920,-1080)..(0,0)."""
    if not shot(tmp, timeout=15):
        return ""
    lines, _ = ocr_lines(tmp)
    text = " ".join(l[4] for l in lines).lower()
    try:
        (LAB / f"claim-{appid}.log").open("a").write(f"{datetime.now():%T} {text[:400]}\n")
    except OSError:
        pass
    kind = "install" if "install to" in text else ("eula" if re.search(r"\beula\b|license agreement|subscriber agreement", text) else "")
    if not kind:
        return "cancel-only" if any(w in text for w in ("purchase", "add to cart", "sign in", "password", "payment")) else ""
    want = CLAIM_BUTTONS[kind]
    for x, y, w, h, tx in sorted((l for l in lines if l[4].strip().lower() == want), key=lambda l: -l[1])[:1]:  # lowest = the button (the heading says "Install" too)
        if True:
            cx, cy = LAB_SCREEN[0] + (x + w / 2) * LAB_SCREEN[2], LAB_SCREEN[1] + (y + h / 2) * LAB_SCREEN[3]
            if not screen_click(cx, cy):
                return ""
            if kind == "eula":
                with open(LAB / "AGREEMENTS.md", "a") as f:
                    f.write(f"- {datetime.now():%Y-%m-%d %H:%M} - {name} ({appid}): {where} (standing permission 2026-11-04).\n")
            return kind
    return ""


def claim_free(appid, wait_s=120):
    """Get the free license for a free-to-play game/demo into the signed-in account WITHOUT signing in or paying:
    open steam://install/<appid>; Steam shows its Install dialog (and a per-game EULA) and adds the free license when
    Install is pressed, then starts the download. Dialog buttons are found by OCR and pressed with real clicks on the
    Lab Screen (Steam's CEF ignores AX clicks). Returns True once the account's localconfig knows the app or its manifest
    exists. Refuses anything that is not free on the store; never touches checkout/payment/sign-in. A real click needs
    nobody at the Mac. Returns "ok", "deferred" (user present / came back / no dialog yet: try again later, never a
    failure) or "refused" (not free, or a payment/sign-in screen seen on 3 looks in a row)."""
    if account_knows(appid):
        return "ok"
    info = full_info(appid) or {}
    po = info.get("price_overview") or {}
    if not (info.get("is_free") or info.get("type") == "demo" or po.get("final", 1) == 0):
        print(f"{appid}: not free, refusing to claim")
        return "refused"
    if user_present():
        print(f"{appid}: claim deferred: a real click is needed and the user is at the Mac")
        return "deferred"
    name = info.get("name", appid)
    sh("open", "-g", f"steam://install/{appid}")
    tmp = LAB / f"claim-{appid}.png"
    t0, pressed, bad = time.time(), [], 0
    while time.time() - t0 < wait_s:
        time.sleep(4)
        if account_knows(appid) or (APPS / f"appmanifest_{appid}.acf").exists():
            tmp.unlink(missing_ok=True)
            print(f"{appid}: claimed (pressed {pressed})")
            return "ok"
        if user_present():
            print(f"{appid}: claim paused: user came back")
            return "deferred"
        step = claim_dialog_step(appid, name, tmp)
        bad = bad + 1 if step == "cancel-only" else 0
        if step in CLAIM_BUTTONS:
            pressed.append(step)
        elif bad >= 3:
            print(f"{appid}: payment/sign-in screen on 3 looks in a row; not pressing anything")
            return "refused"
    print(f"{appid}: claim timed out (no dialog / not pressed through); pressed {pressed}")
    return "deferred"


def candidates(n=10, scan=40):
    """Rank untested Windows games by first-run-dialog risk (cached in lab/first-run-risk.json).
    Scans at most `scan` uncached appids per call, already-played ones first. Never clicks/accepts anything."""
    try:
        free_pool_refresh()  # free-to-play / demo / free-weekend games join the same ranked cache (user, 2026-11-05)
    except Exception as e:
        print("free pool refresh failed:", e, file=sys.stderr)
    s = load()
    seen = set(s["games"]) | installed_ids()
    blocked = needs_user_ids()
    played = played_ids()
    try:
        cache = json.loads(RISK.read_text())
    except Exception:
        cache = {}
    try:
        tiers = json.loads((LAB / "protondb-tiers.json").read_text())
    except Exception:
        tiers = {}
    ids = sorted((p.name for p in (STEAM / "appcache/librarycache").iterdir() if p.name.isdigit()),
                 key=lambda a: (a not in played, a))
    scanned = 0
    for a in ids:
        if a in seen or a in blocked:
            continue
        if a not in cache or cache[a].get("v") != 2:  # v2 = priority rule of 2026-11-05; older entries are rescored
            if scanned >= scan:
                continue
            scanned += 1
            info = full_info(a)
            time.sleep(1.5)  # store API rate limit
            verdict = scan_verdict(info)
            if verdict:
                s["games"].setdefault(a, {"status": verdict[0], "why": verdict[1]})
                continue
            kb = subprocess.run(["grep", "-rilE", f"{a}.*(eula|launcher)", str(Path.home() / "claude-queue/knowledge")],
                                capture_output=True, text=True).stdout.strip() != ""
            score, why = score_risk(info, a in played, (tiers.get(a) or {}).get("tier"), kb)
            cache[a] = {"name": info.get("name"), "first_run_risk": score, "reasons": why, "v": 2,
                        "played": a in played, "ts": datetime.now().isoformat(timespec="seconds")}
            RISK.write_text(json.dumps(cache, indent=1))
    # Hard skips (recorded in lab state so they are not re-scanned): anti-cheat with no macOS runtime, and free games
    # or demos the signed-in account does not have (they can't come through family sharing).
    pool = []
    focus = focus_ids()
    for sc, a, name, why in sorted((-100 if a in focus else c["first_run_risk"], a, c["name"], c["reasons"]) for a, c in cache.items()
                                   if a not in seen and a not in blocked):
        if len(pool) >= n:
            break
        skip = anticheat_block(a)
        if not skip and (cache.get(a) or {}).get("free") and not account_knows(a) and user_present():
            continue  # claiming needs a real click with nobody at the Mac; try again when they are away (not a skip: no state)
        if re.search(r"(?i)steamvr|valve index|wallpaper engine|dedicated server|\bsdk\b|soundtrack|benchmark tool", name or ""):
            skip = "tool/runtime, not a game"
        if not skip and any(w in ("free to play", "demo") for w in why) and not account_knows(a) \
                and not cache.get(a, {}).get("free"):  # pool games are claimable (claim_free); only other free games are skipped
            skip = "free game/demo not in the signed-in Steam account (family sharing excludes free titles)"
        if skip:
            s["games"][a] = {"name": name, "status": "skipped", "why": skip}
            continue
        pool.append((sc, a, name, why))
    save(s)
    ranked = pool
    for sc, a, name, why in ranked:
        print(a, name, f"risk={sc}", "; ".join(why))
    return [(a, name) for _, a, name, _ in ranked]


STEAM_APP = Path("/Applications/Steam.app")
NP_DYLIB = STEAM_APP / "Contents/MacOS/notproton.dylib"


def steam_orphans_kill():
    """A gameoverlayui left behind by a dead Steam keeps the /Applications/Steam.app identity in LaunchServices, so
    `open -a Steam` and `quit app "Steam"` fail with -600 (2026-11-04). Kill only overlays whose -steampid is gone."""
    killed = []
    for line in sh("pgrep", "-fl", "gameoverlayui").stdout.splitlines():
        m = re.match(r"(\d+) .*-steampid (\d+)", line)
        if m and sh("ps", "-p", m.group(2)).returncode != 0:
            sh("kill", m.group(1))
            killed.append(int(m.group(1)))
    return killed


def steam_injected():
    """True when the running Steam client has NotProton's dylib loaded. Without it Steam registers no compat tools: Windows
    games resolve to 0 depots (an 'installed' empty folder) and steam://rungameid does nothing (Crime Scene Cleaner,
    2026-11-04, after Steam was started directly from Steam.AppBundle instead of the /Applications bootstrapper)."""
    if not NP_DYLIB.exists():
        return True  # no NotProton install to check against
    pids = sh("pgrep", "-x", "steam_osx").stdout.split()
    return any(NP_DYLIB.name in sh("lsof", "-p", p).stdout for p in pids)


def steam_ensure(wait_s=120):
    """Restart Steam through the bootstrapper when it runs without NotProton. Never while Wine runs."""
    # 2026-11-08: a steam://exit at 09:14 left steam_osx running but logged off ("Log session ended"); every launch
    # after it was SIGTERMed by Steam at once (no-launch x6). Not running, or logged off -> kill leftovers and start.
    running = sh("pgrep", "-x", "steam_osx").returncode == 0
    if not running or steam_logged_off():
        if wine_running():
            return {"restarted": False, "error": "Steam down/logged off but Wine is running"}
        sh("pkill", "-f", "Steam.AppBundle/Steam/Contents/MacOS")
        time.sleep(5)
        sh("pkill", "-9", "-f", "Steam.AppBundle/Steam/Contents/MacOS")
        steam_start()
        t0 = time.time()
        while time.time() - t0 < wait_s and not (steam_injected() and not steam_logged_off()):
            time.sleep(3)
        return {"restarted": True, "reason": "not running" if not running else "logged off",
                "injected": steam_injected(), "logged_on": not steam_logged_off()}
    if steam_injected():
        return {"restarted": False}
    if wine_running():
        return {"restarted": False, "error": "Steam lacks NotProton but Wine is running"}
    ok_quit = steam_quit()
    steam_start()
    t0 = time.time()
    while time.time() - t0 < wait_s and not steam_injected():
        time.sleep(3)
    return {"restarted": True, "quit": ok_quit, "injected": steam_injected()}


def steam_logged_off():
    """True when Steam's newest connection log line shows the session ended / logged off (a half-quit client)."""
    try:
        f = Path.home() / "Library/Application Support/Steam/logs/connection_log.txt"
        tail = f.read_text(errors="ignore").splitlines()[-3:]
        last = tail[-1] if tail else ""
        return "Log session ended" in last or ("[Logged Off" in last and "Logged On" not in "".join(tail))
    except Exception:
        return False


def steam_quit():
    steam_orphans_kill()
    sh("open", "-g", "steam://exit")
    for _ in range(15):
        if sh("pgrep", "-x", "steam_osx").returncode != 0:
            return True
        time.sleep(2)
    sh("osascript", "-e", 'quit app id "com.valvesoftware.steam"')
    for _ in range(60):
        if sh("pgrep", "-x", "steam_osx").returncode != 0:
            return True
        time.sleep(2)
    # 2026-11-11: a Steam that started while the network was down sat at ~99% CPU for 78 min, answering every steam://
    # URL with "not allowed yet" (exit and rungameid), so four sweep variants each stalled 18 min at 'launch'. Last resort:
    # SIGKILL the client (never the game: callers only quit Steam between runs).
    sh("pkill", "-TERM", "-x", "steam_osx")  # 2026-11-11 oversee: SIGKILL leaks ~270 POSIX semaphores (see sem_ensure)
    for _ in range(15):
        if sh("pgrep", "-x", "steam_osx").returncode != 0:
            return True
        time.sleep(2)
    sh("pkill", "-9", "-x", "steam_osx")
    time.sleep(3)
    sem_cleaner_start()
    return sh("pgrep", "-x", "steam_osx").returncode != 0


def sem_cleaner_start():
    """Start tools/semclean.py (detached, one instance) to free POSIX semaphores leaked by killed Steam processes."""
    try:
        subprocess.Popen(["/usr/bin/python3", str(LAB.parent / "tools/semclean.py"), "run"], stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    except Exception:
        pass


def sem_ensure(need=300, wait_s=900):
    """2026-11-11 oversee: kern.posix.sem.max (10000) was full of semaphores leaked by Steam's libraries (killed client
    and the overlay inside killed lab games). Steam then starts without its UI ("errno: 28") and refuses every steam://
    URL, so runs stalled 18 min per variant. Before starting Steam make sure `need` slots are free: start the cleaner and
    wait up to wait_s. Returns the free count (>= need is good)."""
    import importlib.util
    try:
        spec = importlib.util.spec_from_file_location("semclean", LAB.parent / "tools/semclean.py")
        sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
    except Exception:
        return -1
    free = sc.headroom(need)
    if free < 0 or free >= need:
        return free
    sem_cleaner_start()
    t0 = time.time()
    while time.time() - t0 < wait_s:
        time.sleep(30)
        free = sc.headroom(need)
        if free >= need:
            break
    return free


def steam_wedged(since_epoch):
    """True if console_log shows a steam:// URL refused with 'not allowed yet' after since_epoch (client never finished startup)."""
    try:
        f = Path.home() / "Library/Application Support/Steam/logs/console_log.txt"
        for l in f.read_text(errors="ignore").splitlines()[-200:]:
            if ("not allowed yet" in l and "rungameid" in l) or "errno: 28" in l:  # errno 28: semaphore table full
                t = time.mktime(time.strptime(l[1:20], "%Y-%m-%d %H:%M:%S"))
                if t >= since_epoch:
                    return True
    except Exception:
        pass
    return False


def steam_start():
    # -silent: no library window popping up on the user's screen after a lab restart (coexistence, 2026-11-01)
    # Always the /Applications bootstrapper: its Info.plist LSEnvironment injects notproton.dylib. If LaunchServices
    # refuses (-600), run the bootstrapper directly with the same DYLD_INSERT_LIBRARIES, never the bare client binary.
    steam_orphans_kill()
    sem_ensure()
    if sh("open", "-g", "-a", str(STEAM_APP), "--args", "-silent").returncode != 0:
        env = dict(os.environ)
        if NP_DYLIB.exists():
            env["DYLD_INSERT_LIBRARIES"] = str(NP_DYLIB)
        subprocess.Popen([str(STEAM_APP / "Contents/MacOS/steam_osx"), "-silent"], env=env, stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(30):  # 2026-11-08: one `open` right after killing leftovers started only ipcserver; retry once
        if sh("pgrep", "-x", "steam_osx").returncode == 0:
            return
        time.sleep(2)
    sh("open", "-g", "-a", str(STEAM_APP), "--args", "-silent")


def set_compat(appid, tool):
    t = CONFIG.read_text()
    shutil.copy(CONFIG, LAB / "config.vdf.bak")
    if re.search(rf'"CompatToolMapping"\s*\{{[\s\S]*?\n\t+"{appid}"\s*\{{', t):
        return
    t = re.sub(r'("CompatToolMapping"\n(\t+)\{\n)',
               lambda m: m.group(1) + f'{m.group(2)}\t"{appid}"\n{m.group(2)}\t{{\n{m.group(2)}\t\t"name"\t\t"{tool}"\n'
                         f'{m.group(2)}\t\t"config"\t\t""\n{m.group(2)}\t\t"priority"\t\t"250"\n{m.group(2)}\t}}\n', t, count=1)
    CONFIG.write_text(t)


def compat_tool(appid, text=None):
    """Tool name Steam's CompatToolMapping holds for appid, or None."""
    t = CONFIG.read_text() if text is None else text
    i = t.find('"CompatToolMapping"')
    m = re.search(rf'\n\t+"{appid}"\n\t+\{{\n\t+"name"\t+"([^"]*)"', t[i:]) if i >= 0 else None
    return m.group(1) if m else None


def prefix_machine(appid):
    """PE machine of the prefix's system32 ntdll: 'aa64' (built by the FEX tool), '8664' (Rosetta tool) or None."""
    f = APPS / "compatdata" / str(appid) / "pfx/drive_c/windows/system32/ntdll.dll"
    try:
        d = f.read_bytes()[:4096]
        o = int.from_bytes(d[60:64], "little")
        return {0xaa64: "aa64", 0x8664: "8664"}.get(int.from_bytes(d[o + 4:o + 6], "little"))
    except (OSError, ValueError):
        return None


def pinned_tool(appid):
    """Steam tool pinned for one game in lab/<appid>/TOOL (first word), if that tool is installed; else None. Lets a
    game run on a lab-built tool (e.g. mullion-rosetta-41073: Mullion D3D12 with 64-bit-atomic emulation on M1) without
    ensure_compat/compat_apply moving it back to the stock NotProton tools (DD2 2026-11-06)."""
    try:
        name = (LAB / str(appid) / "TOOL").read_text().split()[0]
    except (OSError, IndexError):
        return None
    return name if (STEAM / "compatibilitytools.d" / name / "toolmanifest.vdf").exists() else None


def ensure_compat(appid):
    """Point Steam's mapping at the tool flavor that built the prefix. A mapping that drifted to the other flavor makes
    NotProton refuse the prefix ('prefix arch check', exit 1, rebuild dialog) and every run is a no-launch (Crime Scene
    Cleaner 2026-11-04: FEX-built aa64 prefix, mapping flipped to Rosetta). The prefix arch decides, not state.json
    (Warhammer is deliberately on Rosetta). Steam rewrites config.vdf on exit, so it is quit first. Never while Wine runs."""
    have = compat_tool(appid)
    want = {"aa64": TOOL_FEX, "8664": TOOL_ROSETTA}.get(prefix_machine(appid))
    pin = pinned_tool(appid)
    if pin:  # a per-game tool pin wins over the prefix-arch default (DD2 on Mullion, 2026-11-06)
        want = pin
        if have == want:
            return {"changed": False, "tool": have}
        if wine_running():
            return {"changed": False, "tool": have, "want": want, "error": "Wine running"}
        steam_quit()
        (retarget_compat if have else set_compat)(appid, want)
        steam_start()
        return {"changed": True, "from": have, "to": compat_tool(appid), "pinned": True}
    if not want or have not in (TOOL_FEX, TOOL_ROSETTA) or have == want:
        return {"changed": False, "tool": have}
    if wine_running():
        return {"changed": False, "tool": have, "want": want, "error": "Wine running"}
    steam_quit()
    retarget_compat(appid, want)
    steam_start()
    return {"changed": True, "from": have, "to": compat_tool(appid)}


def retarget_compat(appid, want):
    """Rewrite the tool name of an existing CompatToolMapping entry (Steam must be quit)."""
    t = CONFIG.read_text()
    shutil.copy(CONFIG, LAB / "config.vdf.bak")
    i = t.find('"CompatToolMapping"')
    t2 = t[:i] + re.sub(rf'(\n\t+"{appid}"\n\t+\{{\n\t+"name"\t+")[^"]*"', lambda m: m.group(1) + want + '"',
                        t[i:], count=1)
    CONFIG.write_text(t2)


def prefix_arch_refused(appid, log_text=None):
    """'aa64->8664' style string if NotProton's last session refused the prefix arch, else None."""
    if log_text is None:
        f = APPS / "compatdata" / str(appid) / "notproton-run.log"
        log_text = f.read_text(errors="ignore") if f.exists() else ""
    last = log_text[log_text.rfind("verb="):] if "verb=" in log_text else log_text
    m = re.search(r"prefix ntdll is (\w+) and this compatibility tool wants (\w+)", last)
    return f"{m.group(1)}->{m.group(2)}" if m else None


def unset_compat(appid):
    t = CONFIG.read_text()
    t2 = re.sub(rf'\n\t+"{appid}"\n\t+\{{\n\t+"name"[^\n]*\n\t+"config"[^\n]*\n\t+"priority"[^\n]*\n\t+\}}', "", t, count=1)
    if t2 != t:
        CONFIG.write_text(t2)


DXMT_OPT = "CX_GRAPHICS_BACKEND=dxmt"
# Unity engine default (source: https://github.com/synion/mac-wine-games play.sh, which launches Unity games with these
# args). Only added after a fullscreen run crashed or black-screened (unity_windowed flag in state.json).
UNITY_WINDOWED_ARG = "-screen-fullscreen 0"
COMPAT_DB = LAB / "compat-db.json"  # written by tools/compat-import.py from the cloned sources; read only here
COMPAT_ENV = {"CX_GRAPHICS_BACKEND", "DXMT_CONFIG"}  # the only compat env names applied as launch options
COMPAT_LANES = (None, "dxmt", "d3dmetal")  # backends this lab can run; dxvk/vkd3d/wined3d entries are recorded, not applied


def unity_d3d12_builtin(appid, dll):
    """Unity 6000.3 delay-loads d3d12.dll; d3d12 disabled/empty under DXMT/DXVK -> exception 0xc06d007e at startup.
    For Unity games force d3d12=builtin (src: https://github.com/frankea/Whisky/issues/258, knowledge/unity6000-d3d12-delayload-nov16.md)."""
    dll = dict(dll)
    try:
        unity = is_unity(appid)
    except Exception:
        unity = False
    if unity and str(dll.get("d3d12", "builtin")).strip().lower() in ("", "disabled", "d"):
        dll["d3d12"] = "builtin"
    return dll


def compat_plan(appid, db=None):
    """First compat-db entry for appid this lab can run, as launch-option tokens. Reads the db only; None if no entry."""
    p = Path(db) if db else COMPAT_DB
    if not p.exists():
        return None
    for e in json.loads(p.read_text()).get("games", {}).get(str(appid), []):  # already ordered by source trust
        if e.get("backend") not in COMPAT_LANES:
            continue
        tokens, not_applied = [], []
        if e.get("backend") == "dxmt":
            tokens.append(DXMT_OPT)
        for k, v in (e.get("env") or {}).items():
            if k in COMPAT_ENV:
                tok = f"{k}={shlex.quote(str(v))}"
                if tok not in tokens and not (k == "CX_GRAPHICS_BACKEND" and DXMT_OPT in tokens):
                    tokens.append(tok)
            else:
                not_applied.append(k)
        dll = unity_d3d12_builtin(appid, e.get("dll_overrides") or {})
        if dll:  # WINEDLLOVERRIDES as "dll=mode;dll=mode"
            tokens.append("WINEDLLOVERRIDES=" + shlex.quote(";".join(f"{d}={m}" for d, m in dll.items())))
        return {"source": e["source"], "backend": e.get("backend"), "tokens": tokens, "not_applied_env": not_applied,
                "notes": (e.get("notes") or "")[:200]}
    return None


def preflight_plan(appid, pre=None):
    """Backend from the static preflight (backend_hint, a CX_GRAPHICS_BACKEND value) for games with no compat-db entry.
    Reads lab/APPID/preflight.json when pre is not given. None when there is no hint (unknown or opengl/vulkan)."""
    if pre is None:
        p = LAB / str(appid) / "preflight.json"
        pre = json.loads(p.read_text()) if p.exists() else {}
    hint = pre.get("backend_hint")
    if not hint:
        return None
    return {"source": "preflight", "backend": hint, "tokens": [f"CX_GRAPHICS_BACKEND={hint}"], "not_applied_env": [],
            "notes": f"import table: {pre.get('directx_primary')}"}


def dx12_rosetta_plan(appid, pre, dxmt_dir=None, machine=None):
    """DX12-primary game and the bundled DXMT has no d3d12.dll: the only D3D12 lane is the Rosetta tool + D3DMetal (the
    FEX tool has no D3DMetal; Dragon's Dogma 2 2026-11-05). Returns the plan, or None when it does not apply. An aa64
    prefix cannot be used by the Rosetta tool (NotProton refuses the arch): the plan sets replace_prefix and
    replace_dx12_prefix() moves it aside, so the game never stays on the FEX lane (DD2 2026-11-05)."""
    if (pre or {}).get("directx_primary") != "dx12":
        return None
    if (Path(dxmt_dir) if dxmt_dir else RUNNER / "lib/dxmt/x86_64-windows").joinpath("d3d12.dll").exists():
        return None
    return {"source": "dx12-rosetta", "replace_prefix": (machine or prefix_machine(appid)) == "aa64", "backend": "d3dmetal", "tokens": ["CX_GRAPHICS_BACKEND=d3dmetal"], "tool": TOOL_ROSETTA,
            "not_applied_env": [], "notes": "DX12 primary, bundled DXMT has no d3d12.dll: Rosetta tool + D3DMetal"}


def replace_dx12_prefix(appid, pre):
    """DX12 game with an aa64 (FEX-built) prefix: move it aside so the Rosetta tool builds a fresh x86_64 one.
    Run before ensure_compat. Never while Wine runs. Returns the backup path or None."""
    plan = dx12_rosetta_plan(appid, pre)
    if not plan or not plan.get("replace_prefix") or wine_running():
        return None
    src = APPS / "compatdata" / str(appid) / "pfx"
    dst = src.with_name("pfx.aa64-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
    src.rename(dst)
    return str(dst)


def compat_apply(appid, db=None, pre=None):
    """Write the compat-db launch options before the first run (compat-db first, then the preflight backend hint). Same
    Steam quit/start as the DXMT retry. Skipped when the lab already learned a backend for this game (its own result wins)
    or when Wine is running."""
    plan = dx12_rosetta_plan(appid, pre) or compat_plan(appid, db) or preflight_plan(appid, pre)
    if not plan:
        return {"source": None}
    if pinned_tool(appid):  # pinned tool: ensure_compat set it; its launch options are the lab's own (not the db's)
        return {**plan, "applied": [], "skipped": f"tool pinned: {pinned_tool(appid)}"}
    learned = load()["games"].get(str(appid), {}).get("backend")
    if learned and not plan.get("tool"):
        return {**plan, "applied": [], "skipped": f"lab already learned backend {learned}"}
    if learned:  # the tool still follows the plan; only the launch options are the lab's own result
        plan = {**plan, "tokens": []}
    if not plan["tokens"] and not plan.get("tool"):
        return {**plan, "applied": []}
    if wine_running():
        return {**plan, "applied": [], "skipped": "wine running"}
    steam_quit()
    if plan.get("tool") and compat_tool(appid) not in (None, plan["tool"]):
        retarget_compat(appid, plan["tool"])
    elif plan.get("tool") and compat_tool(appid) is None:
        set_compat(appid, plan["tool"])
    changed = []
    for t in plan["tokens"]:  # a preflight guess never overrides a launch option the user set
        changed += set_launch_option(appid, t, keep=plan["source"] == "preflight")
    steam_start()
    return {**plan, "applied": plan["tokens"], "files": sorted(set(changed))}


def game_install_dir(appid):
    d = manifest(appid).get("installdir")
    return APPS / "common" / d if d else None


def is_unity(appid):
    d = game_install_dir(appid)
    return bool(d and (d / "UnityPlayer.dll").exists())


def unity_windowed(appid):
    return bool(load()["games"].get(str(appid), {}).get("unity_windowed"))


def set_launch_args(appid, arg, localconfig=None):
    """Append a game argument after %command% in the app's Steam LaunchOptions (same file rules as set_launch_option).
    Returns files changed."""
    files = [Path(localconfig)] if localconfig else sorted((STEAM / "userdata").glob("[0-9]*/config/localconfig.vdf"))
    changed = []
    for f in files:
        t = f.read_text()
        m = next((x for x in re.finditer(rf'(\n(\t+)"{appid}"\n\2\{{\n)([\s\S]*?)(\n\2\}})', t)
                  if any(k in x.group(3) for k in ('"LastPlayed"', '"LaunchOptions"', '"DefaultLaunchOption"'))), None)
        if not m:
            continue
        body = m.group(3)
        lo = re.search(r'("LaunchOptions"\t+")([^"\n]*)(")', body)
        cur = lo.group(2) if lo else ""
        if arg in cur:
            continue
        new = f"{cur} {arg}".strip() if "%command%" in cur else f"{cur} %command% {arg}".strip()
        if lo:
            body = body[:lo.start(2)] + new + body[lo.end(2):]
        else:
            body = f'{m.group(2)}\t"LaunchOptions"\t\t"{new}"\n' + body
        shutil.copy(f, LAB / "localconfig.vdf.bak")
        f.write_text(t[:m.start(3)] + body + t[m.end(3):])
        changed.append(str(f))
    return changed


def set_launch_option(appid, token, localconfig=None, keep=False):
    """Add env token to the app's Steam LaunchOptions (per-game, not in-game settings). Returns files changed.
    keep=True leaves an env value that is already set (a user choice) and reports it as "kept". Steam must be quit (it
    rewrites localconfig on exit). Backs up to lab/localconfig.vdf.bak."""
    files = [Path(localconfig)] if localconfig else sorted((STEAM / "userdata").glob("[0-9]*/config/localconfig.vdf"))
    changed = []
    for f in files:
        t = f.read_text()
        m = next((x for x in re.finditer(rf'(\n(\t+)"{appid}"\n\2\{{\n)([\s\S]*?)(\n\2\}})', t)  # \2: own brace, not a nested "cloud" one
                  if any(k in x.group(3) for k in ('"LastPlayed"', '"LaunchOptions"', '"DefaultLaunchOption"'))), None)
        if not m or not any(k in m.group(3) for k in ('"LastPlayed"', '"LaunchOptions"', '"DefaultLaunchOption"')):
            continue  # not this user's app block (the other "appid" blocks are hash lists)
        body = m.group(3)
        lo = re.search(r'("LaunchOptions"\t+")([^"\n]*)(")', body)
        if lo:
            if token in lo.group(2):
                continue
            cur = lo.group(2)
            if keep and any(t.startswith(token.split("=", 1)[0] + "=") for t in cur.split()):
                changed.append(f"kept {token.split('=', 1)[0]} in {f}")
                continue
            if "=" in token:  # one value per env name: drop an older one (preflight d3dmetal, then a dxmt retry)
                cur = " ".join(t for t in cur.split() if not t.startswith(token.split("=", 1)[0] + "="))
            new = f"{token} {cur}" if "%command%" in cur else f"{token} {cur} %command%".replace("  ", " ")
            body = body[:lo.start(2)] + new.strip() + body[lo.end(2):]
        else:
            body = f'{m.group(2)}\t"LaunchOptions"\t\t"{token} %command%"\n' + body
        shutil.copy(f, LAB / "localconfig.vdf.bak")
        f.write_text(t[:m.start(3)] + body + t[m.end(3):])
        changed.append(str(f))
    return changed



def appinfo(appid, path=None):
    """This app's section of Steam's binary appcache/appinfo.vdf (v28/v29) as a dict, or {} (read-only)."""
    import struct
    try:
        d = Path(path or STEAM / "appcache/appinfo.vdf").read_bytes()
    except OSError:
        return {}
    magic = struct.unpack_from("<I", d, 0)[0]
    off, strs = 8, None
    if magic == 0x07564429:  # v29: keys are indices into a string table at the end
        st = struct.unpack_from("<q", d, 8)[0]
        off, p, strs = 16, st + 4, []
        for _ in range(struct.unpack_from("<I", d, st)[0]):
            e = d.index(b"\0", p)
            strs.append(d[p:e].decode("utf-8", "replace"))
            p = e + 1

    def cstr(p):
        e = d.index(b"\0", p)
        return d[p:e].decode("utf-8", "replace"), e + 1

    def kv(p):
        out = {}
        while True:
            typ = d[p]; p += 1
            if typ == 8:
                return out, p
            if strs is not None:
                k = strs[struct.unpack_from("<I", d, p)[0]]; p += 4
            else:
                k, p = cstr(p)
            if typ == 0:
                v, p = kv(p)
            elif typ == 1:
                v, p = cstr(p)
            elif typ in (2, 3):
                v = struct.unpack_from("<i" if typ == 2 else "<f", d, p)[0]; p += 4
            elif typ == 7:
                v = struct.unpack_from("<Q", d, p)[0]; p += 8
            else:
                raise ValueError(f"appinfo: value type {typ}")
            out[k] = v
    try:
        while off + 8 <= len(d):
            a, size = struct.unpack_from("<II", d, off)
            if a == 0:
                return {}
            if str(a) == str(appid):
                return kv(off + 8 + 60)[0].get("appinfo", {})  # 60 = infostate..binary_sha1 header
            off += 8 + size
    except (ValueError, IndexError, struct.error):
        pass
    return {}


LAUNCH_TYPES = ("default", "option1", "option2", "option3")  # steamclient's launch-type names (also Dialog, SafeMode, ...)


def launch_url(appid, os_name="windows", info=None):
    """steam:// URL that starts the game without Steam's launch-option chooser (ICARUS DX11/DX12 etc.).
    With 2+ launch entries for this OS Steam asks which one on steam://rungameid (no CLI/config way to answer it:
    LaunchOptions in localconfig does not, the "always use" choice is a cloud-storage hash key). steam://launch/<id>/<type>
    runs the entry of that launch type directly. Type: lab/<appid>/launch-type if saved, else a unique "default", else the
    lowest-numbered entry whose option1..3 type is unique. Falls back to rungameid (chooser; supervisor click)."""
    info = appinfo(appid) if info is None else info
    ents = []
    for k, v in ((info.get("config") or {}).get("launch") or {}).items():
        c = v.get("config") or {}
        if not isinstance(v, dict) or c.get("BetaKey") or (c.get("oslist") and os_name not in c["oslist"].split(",")):
            continue
        ents.append((int(k) if str(k).isdigit() else 999, (v.get("type") or "").lower()))
    if len(ents) < 2:
        return f"steam://rungameid/{appid}"
    f = LAB / str(appid) / "launch-type"
    want = f.read_text().strip().lower() if f.exists() else ""
    types = [t for _, t in sorted(ents)]
    if want and types.count(want) == 1:
        return f"steam://launch/{appid}/{want}"
    for t in (["default"] if types.count("default") == 1 else []) + [t for t in types if t in LAUNCH_TYPES[1:]]:
        if types.count(t) == 1:
            return f"steam://launch/{appid}/{t}"
    return f"steam://rungameid/{appid}"


def reset_claimed_install(appid, apps=None):
    """After claim_free (Steam stopped): remove the manifest and game folder Steam's claim dialog created, so install()
    writes the lab's own (installdir = appid). Only call right after a fresh claim, never for a game the user installed."""
    apps = apps or APPS
    mf = apps / f"appmanifest_{appid}.acf"
    if mf.exists():
        m = dict(re.findall(r'"(\w+)"\t+"([^"]*)"', mf.read_text()))
        d = m.get("installdir", "")
        if d and d != appid and "/" not in d and ".." not in d:
            shutil.rmtree(apps / "common" / d, ignore_errors=True)
        mf.unlink()
    shutil.rmtree(apps / "downloading" / appid, ignore_errors=True)


def install(appid, rosetta=False):
    s = load()
    if s.get("active") and s["active"] != appid:
        sys.exit(f"lab is busy with {s['active']}; one game at a time")
    if appid in installed_ids():
        sys.exit("already installed (by the user?); the lab only installs games that are not installed")
    if not can_run(quiet=True, need_idle_min=5):
        can_run(need_idle_min=5)
        sys.exit("not now")
    info = app_info(appid) or {}
    claimed_now = False
    if not account_knows(appid):
        pool_kind = (json.loads(RISK.read_text()).get(appid) or {}).get("free") if RISK.exists() else None
        if pool_kind:  # free game/demo: get the license first (no sign-in, no payment)
            r = claim_free(appid)
            if r == "deferred":
                sys.exit("free license claim deferred (needs the Mac idle); nothing recorded, will retry")
            if r == "refused":
                s = load()
                s["games"][appid] = {"name": info.get("name"), "status": "skipped", "free_claim": "failed",
                                     "why": "free license refused (not free, or a payment/sign-in screen)"}
                save(s)
                sys.exit("free license claim refused")
            claimed_now = True
    if not steam_quit():
        sys.exit("Steam did not quit")
    if claimed_now:
        # Steam's own install (from the claim dialog) put the game in common/<Name> with its own manifest; the lab keeps
        # its convention (installdir = appid) so run/stop_game find it: drop Steam's fresh copy, keep the license
        reset_claimed_install(appid)
    # a reinstall keeps the game's history and the tool its last attempts settled on (2026-11-05: reinstalling DD2
    # wiped its deep-dive findings and put it back on the FEX lane its deep dive had ruled out)
    prev = s["games"].get(appid, {})
    tool = TOOL_ROSETTA if rosetta else (prev.get("tool") or TOOL_FEX)
    set_compat(appid, tool)
    (APPS / f"appmanifest_{appid}.acf").write_text(
        f'"AppState"\n{{\n\t"appid"\t\t"{appid}"\n\t"Universe"\t\t"1"\n\t"name"\t\t"{info.get("name", appid)}"\n'
        f'\t"StateFlags"\t\t"1026"\n\t"installdir"\t\t"{appid}"\n}}\n')
    steam_start()
    s["active"] = appid
    s["games"][appid] = {**prev, "name": info.get("name") or prev.get("name"), "status": "downloading",
                         "installed_by_lab": True, "tool": tool, "started": datetime.now().isoformat()}
    save(s)
    print(f"installing {appid} {info.get('name')}")


def resume(appid):
    """Restart a lab download that Steam stopped (corrupt staged files, lost connection): quit Steam, mark the app
    'update required' again (keeps the downloaded/staged data, Steam re-validates and fetches only what is missing)
    and start Steam. Only for the lab's own active game, only while no game runs."""
    s = load()
    g = s["games"].get(appid, {})
    if s.get("active") != appid or not g.get("installed_by_lab") or g.get("status") != "downloading":
        sys.exit("not the lab's active download")
    if not can_run(quiet=True, need_idle_min=5):
        can_run(need_idle_min=5)
        sys.exit("not now")
    p = APPS / f"appmanifest_{appid}.acf"
    if not p.exists() or not steam_quit():
        sys.exit("no manifest or Steam did not quit")
    p.write_text(re.sub(r'("StateFlags"\t+)"\d+"', r'\1"1026"', p.read_text()))
    steam_start()
    g["resumes"] = g.get("resumes", 0) + 1
    s["games"][appid] = g
    save(s)
    print(f"resumed {appid} (resume {g['resumes']})")


def manifest(appid):
    p = APPS / f"appmanifest_{appid}.acf"
    if not p.exists():
        return {}
    return dict(re.findall(r'"(\w+)"\t+"([^"]*)"', p.read_text()))


def progress(appid):
    m = manifest(appid)
    flags = int(m.get("StateFlags", 0) or 0)
    done = flags == 4
    total, got = int(m.get("BytesToDownload", 0) or 0), int(m.get("BytesDownloaded", 0) or 0)
    try:
        since = datetime.fromisoformat(load()["games"][appid]["started"]).timestamp() - 120
    except Exception:
        since = time.time() - 86400
    cl = content_log_activity(appid, since)
    print(json.dumps({"appid": appid, "StateFlags": flags, "done": done,
                      "downloaded_gb": round(got / 1e9, 2), "total_gb": round(total / 1e9, 2),
                      "steam_started": cl["started"], "steam_total_gb": cl["total_gb"],
                      "steam_last_activity_min": round((time.time() - cl["last"]) / 60) if cl["last"] else None,
                      "steam_failed": cl["failed"],
                      "steam_failed_min": round((time.time() - cl["failed_at"]) / 60) if cl["failed_at"] else None}))
    return done


def _classify(logs):
    sys.path.insert(0, str(Path(__file__).parent))
    try:
        import importlib.util as u
        sp = u.spec_from_file_location("lab_classify", Path(__file__).parent / "lab-classify.py")
        m = u.module_from_spec(sp); sp.loader.exec_module(m)
        return sorted({i for f in logs.values() for i, _ in m.classify(open(f, errors="ignore").read())})
    except Exception as e:
        return ["classifier-error:" + str(e)]


def guard_state():
    try:
        d = json.loads(GUARD_STATE.read_text())
        return d if time.time() - d.get("updated", 0) < 5 and not d.get("stopped") else {}
    except Exception:
        return {}


LAB_SCREEN_OK_OWNERS = {"Window Server", "Dock", "Steam", "steam_osx", "Steam Helper", "BetterDisplay", "SystemUIServer",
                        "Control Center", "Notification Center", "Wine", "wine", "wine64-preloader", "wine-preloader"}


def foreign_lab_screen_windows():
    """Owner names of on-screen windows on the Lab Screen that are not ours: a process is ours when its open files point
    at notproton/runners or a lab compatdata/scratch prefix, or its owner is in LAB_SCREEN_OK_OWNERS. The user's own
    CrossOver / CrossOver Preview apps (bottles) count as foreign."""
    x0, y0, w0, h0 = LAB_SCREEN
    js = ("ObjC.import('Cocoa');ObjC.import('CoreGraphics');var ws=ObjC.deepUnwrap(ObjC.castRefToObject("
          "$.CGWindowListCopyWindowInfo($.kCGWindowListOptionOnScreenOnly,0)))||[];JSON.stringify(ws.map(function(w){"
          "var b=w.kCGWindowBounds||{};return {pid:w.kCGWindowOwnerPID,owner:w.kCGWindowOwnerName||'',layer:w.kCGWindowLayer,"
          "x:b.X,y:b.Y,w:b.Width,h:b.Height}}))")
    try:
        r = subprocess.run(["osascript", "-l", "JavaScript", "-e", js], capture_output=True, text=True, timeout=10)
        wins = json.loads(r.stdout or "[]")
    except Exception:
        return ["window-list-failed"]
    out, seen = [], {}
    for w in wins:
        if w.get("layer") not in (0,) and (w.get("layer") or 0) < 1000:  # normal app windows + Wine shielding-level
            continue
        if not (w.get("w", 0) > 40 and w.get("h", 0) > 40 and w["x"] < x0 + w0 and w["x"] + w["w"] > x0
                and w["y"] < y0 + h0 and w["y"] + w["h"] > y0) or w.get("owner") in LAB_SCREEN_OK_OWNERS:
            continue
        pid = w.get("pid")
        if pid not in seen:
            try:
                files = subprocess.run(["lsof", "-p", str(pid), "-Fn"], capture_output=True, text=True, timeout=10).stdout
            except Exception:
                files = ""
            ours = any(k in files for k in ("/notproton/runners/", "/compatdata/", "dxmt230/scratch", "/claude-queue/"))
            user_wine = any(k in files for k in ("/CrossOver Preview.app/", "/CrossOver.app/", "/CrossOver/Bottles/"))
            seen[pid] = ours and not user_wine
        if not seen[pid]:
            out.append(w.get("owner") or str(pid))
    return out


def shot(path, timeout=20, full=False):
    """Screenshot via tools/shot-daemon.sh (launchd bash has Screen Recording; claude-started processes don't).
    The lab game window only (screencapture -l), or the whole Lab Screen if no game window exists. The full screen
    (Steam dialogs) only with full=True and nobody at the Mac: the user's own screen is never captured."""
    path = Path(path).resolve()
    req = LAB / "shot-req"
    req.mkdir(exist_ok=True)
    if full and user_present():
        print("refused: full-screen shot while the user is at the Mac; taking the Lab Screen instead", file=sys.stderr)
        full = False
    # 2026-11-11: a stale frame came back byte-identical (two DD2 shots 60 s apart). A reused path already had bytes, so
    # the wait below returned at once with the old image. Remove the old file first and wait for a new one.
    path.unlink(missing_ok=True)
    t0 = time.time()
    if full:
        (req / f"{os.getpid()}-{time.time():.0f}.req").write_text(str(path))
    else:
        wins = guard_state().get("lab_window_ids") or [0]
        # 2026-11-12: with no lab window the whole Lab Screen was captured, and it held one of the user's own CrossOver
        # apps (GoW 2322010 shots + captions showed it, and SHOTS.md is exported). Never capture a user window.
        if wins[0] == 0:
            foreign = foreign_lab_screen_windows()
            if foreign:
                print(f"refused: Lab Screen holds non-lab windows {foreign[:3]}; no screenshot", file=sys.stderr)
                return False
        (req / f"{os.getpid()}-{time.time():.0f}.wreq").write_text(f"{wins[0]} {path}\n")
    for _ in range(timeout):
        time.sleep(1)
        if path.exists() and path.stat().st_size > 0 and path.stat().st_mtime >= t0:
            return True
    return False


HUD_ENV = (("MTL_HUD_ENABLED", "1"), ("MTL_HUD_LOG_ENABLED", "1"), ("MTL_HUD_LOGGING_ENABLED", "1"),
           ("MVK_CONFIG_PERFORMANCE_TRACKING", "1"), ("MVK_CONFIG_ACTIVITY_PERFORMANCE_LOGGING_STYLE", "0"),
           ("MVK_CONFIG_PERFORMANCE_LOGGING_FRAME_COUNT", "600"))


def parse_hud(text):
    """Metal HUD lines (NSLog to the game's stderr): 'metal-HUD: frame#,a,b,(present_ms,gpu_ms)*'.
    The unified log redacts the values (<private>); stderr, which NotProton's launcher sends to notproton-wine.log, has them."""
    pres, gpu = [], []
    for line in text.splitlines():
        if "metal-HUD:" not in line or "<private>" in line:
            continue
        f = line.split("metal-HUD:", 1)[1].strip().split(",")
        try:
            v = [float(x) for x in f[3:]]
        except ValueError:
            continue
        pres += v[0::2]
        gpu += v[1::2][:len(v[0::2])]
    pres = [x for x in pres if x > 0]
    out = {"fps_samples": len(pres), "fps_avg": None, "fps_min": None, "frame_ms_p99": None, "gpu_ms_avg": None}
    if pres:
        sp = sorted(pres)
        out.update(fps_avg=round(1000 * len(pres) / sum(pres), 1), fps_min=round(1000 / sp[-1], 1),
                   frame_ms_p99=sp[min(len(sp) - 1, int(len(sp) * 0.99))],
                   gpu_ms_avg=round(sum(gpu) / len(gpu), 2) if gpu else None)
    return out


def pick_game_pid(ps_text, appid):
    """Busiest wine process of this game. Wine renames its processes (comm = 'C:\\...\\game.exe'), so match the
    full command line (ps -axo pid=,pcpu=,command=): a wine preloader or a game exe under steamapps/common/<appid>."""
    best = None
    for l in ps_text.splitlines():
        f = l.split(None, 2)
        if len(f) < 3 or not f[0].isdigit():
            continue
        pid, cpu, cmd = int(f[0]), float(f[1]), f[2]
        own = f"steamapps/common/{appid}/" in cmd
        if not (own or re.search(r"(^|/)(wine(64)?-preloader|wine-preloader)( |$)", cmd)):
            continue
        if best is None or (own, cpu) > (best[0], best[1]):
            best = (own, cpu, pid)
    return best[2] if best else None


def mst_attach(out, stamp, appid, secs=60):
    """Fallback fps source: xctrace Metal System Trace attached to the busiest wine process of the game (headless).
    Returns (Popen, trace path) or (None, None)."""
    if os.environ.get("LAB_NO_MST"):  # unattended sweeps: xctrace attach can raise macOS "Developer Tools Access" (nobody can answer)
        return None, None
    pid = pick_game_pid(sh("ps", "-axo", "pid=,pcpu=,command=").stdout, appid)
    if not pid:
        return None, None
    trace = out / f"mst-{stamp}.trace"
    p = subprocess.Popen(["xctrace", "record", "--template", "Metal System Trace", "--attach", str(pid),
                          "--time-limit", f"{secs}s", "--output", str(trace), "--no-prompt"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return p, trace


def mst_stats(trace):
    try:
        spec = importlib.util.spec_from_file_location("mstfps", Path(__file__).with_name("mst-fps.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return {**m.trace_fps(str(trace)), "fps_source": "xctrace-mst"}
    except Exception as e:
        return {"fps_samples": 0, "mst_error": str(e)[:200]}


# failure class (tools/lab-classify.py) -> fix. verbs are winetricks verbs (checked against upstream winetricks src).
# auto=False entries are documented but never applied by a run (need a human choice or are too risky).
REMEDIATIONS = {
    "vcredist": {"verbs": ["vcrun2022"], "auto": True, "why": "vcrun2022 = VC++ 2015-2022 redist (msvcp140/vcruntime140)"},
    "dotnet-fw": {"verbs": ["dotnet48"], "auto": True, "why": ".NET 4.8; slow, may need 32-bit prefix, verify by hand"},
    "legacy-directx": {"verbs": ["d3dx9", "d3dx11_43", "d3dcompiler_47"], "auto": True, "why": "missing d3dx9_*/d3dx11_*"},
    "xaudio": {"verbs": ["xact"], "auto": True, "why": "xaudio2_*/xactengine"},
    "missing-dll": {"verbs": ["vcrun2022", "d3dcompiler_47"], "auto": True, "why": "generic import_dll failure: common runtimes"},
    "dxvk-missing": {"verbs": ["dxvk"], "auto": False, "why": "needs MoltenVK; on this setup prefer the dxmt backend"},
    "d3d11-device": {"verbs": [], "auto": False, "why": "switch backend: run() sets per-game launch option CX_GRAPHICS_BACKEND=dxmt and retries"},
}
WINETRICKS = Path(__file__).parent / "vendor/winetricks"
RUNNER = Path.home() / "Library/Application Support/notproton/runners/crossover-27.0.0.41073-fex/CrossOver"


def remediate(appid, classes, dry=False):
    """Apply winetricks fixes for the classes into the game's prefix. Returns [{verbs, ok, ...}]; never raises."""
    verbs = []
    for c in classes:
        r = REMEDIATIONS.get(c)
        if r and r["auto"]:
            verbs += [v for v in r["verbs"] if v not in verbs]
    if not verbs:
        return []
    pfx = Path(os.environ.get("LAB_PFX") or APPS / "compatdata" / appid / "pfx")
    if not pfx.is_dir():
        return [{"verbs": verbs, "ok": False, "error": "no prefix at " + str(pfx)}]
    if dry:
        return [{"verbs": verbs, "ok": None, "dry": True, "prefix": str(pfx)}]
    if wine_running():
        return [{"verbs": verbs, "ok": False, "error": "wine running"}]
    bak = LAB / appid / f"prefix-backup-{datetime.now():%Y%m%d-%H%M%S}"
    bak.mkdir(parents=True, exist_ok=True)
    for f in ("system.reg", "user.reg", "userdef.reg"):
        if (pfx / f).exists():
            shutil.copy2(pfx / f, bak / f)
    env = {**os.environ, "WINEPREFIX": str(pfx), "WINE": str(RUNNER / "lib/wine/aarch64-unix/wine.app/Contents/MacOS/wine"),
           "WINESERVER": str(RUNNER / "bin/wineserver-arm64"),
           "WINEDLLPATH": f"{RUNNER}/lib/wine/x86_64-windows:{RUNNER}/lib/wine/aarch64-unix",
           "PATH": f"{RUNNER}/bin:" + os.environ["PATH"], "WINEDEBUG": "-all", "WINETRICKS_SUPER_QUIET": "1"}
    res = []
    for v in verbs:
        try:
            p = subprocess.run([str(WINETRICKS), "-q", v], env=env, capture_output=True, text=True, timeout=1500)
            out = p.stdout + p.stderr
            # vc_redist.x86.exe /q returns 102 under wine after winetricks already extracted+overrode the DLLs: usable
            res.append({"verb": v, "ok": p.returncode == 0 or "returned status 102" in out,
                        "rc": p.returncode, "tail": re.sub(r"\[mvk-info\].*|\s+", " ", out)[-300:]})
        except Exception as e:
            res.append({"verb": v, "ok": False, "error": str(e)[:200]})
    sh("pkill", "-f", r"^[^ ]*wineserver( |$)")
    return [{"verbs": verbs, "backup": str(bak), "results": res, "ok": all(r["ok"] for r in res)}]


def launch_tail(appid, n=40):
    """Tail of the logs that explain a launch that never reached wine."""
    out = []
    for src in (APPS / "compatdata" / appid / "notproton-run.log", STEAM / "logs" / "compat_log.txt",
                STEAM / "logs" / "gameprocess_log.txt"):
        try:
            out.append(f"== {src.name}\n" + "\n".join(src.read_text(errors="ignore").splitlines()[-n:]))
        except OSError:
            pass
    try:  # Steam's own launch steps (ShowEula / ShowLaunchOption / install script) live only in console_log
        lines = [l for l in STEAM_CONSOLE.read_text(errors="ignore").splitlines()[-20000:] if f"AppID {appid}" in l]
        out.append("== console_log.txt (this app)\n" + "\n".join(lines[-n:]))
    except OSError:
        pass
    return "\n".join(out)


def nolaunch_cause(appid, tail=""):
    """Why steam://rungameid never reached wine: not-installed | update-pending | eula | launch-option-dialog |
    prefix-arch-mismatch | unknown."""
    m = manifest(appid)
    if not m:
        return "not-installed"
    if int(m.get("StateFlags", 0) or 0) != 4:
        return "update-pending"
    marker = (LAB / appid / "NEEDS-USER")
    txt = marker.read_text(errors="ignore").lower() if marker.exists() else ""
    if "eula" in txt or "eula" in tail.lower():
        return "eula"
    if "launch option" in txt:
        return "launch-option-dialog"
    if prefix_arch_refused(appid):
        return "prefix-arch-mismatch"
    return "unknown"


def launcher_running(appid):
    """NotProton's run script (argv holds the game path) is still alive. On a first launch the template wineserver exits
    before the game's starts; calling that gap a crash made stop_game SIGTERM the prefix seed and leave the prefix
    without system.reg (Dota Underlords 2026-11-04, 'aborted during prefix seed (exit 143)', exited_early_at_s 33)."""
    return sh("pgrep", "-f", rf"[\\/]common[\\/]+{appid}[\\/]|launchers/{appid}/").returncode == 0


_NOT_GAME = re.compile(r"(^|/)(claude|node|agentiloop|la|la-cloud|[Pp]ython[0-9.]*|Python)$")


def pkill_safe(pat, sig="TERM"):
    """pkill -f, minus our own agents: their argv carries prompt text (a lab prompt naming launchers/<id>/ or a
    llama-server path matched pkill -f and could kill the Claude run itself, 2026-11-10). Skips claude/node/python/
    agentiloop processes, `sh -c` command strings and this process's ancestors."""
    out = sh("ps", "-axo", "pid=,ppid=,command=").stdout.splitlines()
    rows = {}
    for l in out:
        parts = l.split(None, 2)
        if len(parts) == 3 and parts[0].isdigit():
            rows[int(parts[0])] = (int(parts[1]), parts[2])
    mine, p = set(), os.getpid()
    while p in rows and p not in mine:
        mine.add(p)
        p = rows[p][0]
    hit = []
    for pid, (_, cmd) in rows.items():
        if pid in mine or not re.search(pat, cmd):
            continue
        argv = cmd.split()
        if _NOT_GAME.search(argv[0]) or (len(argv) > 1 and argv[1] == "-c"):
            continue
        hit.append(pid)
    for pid in hit:
        try:
            os.kill(pid, signal.SIGKILL if sig == "KILL" else signal.SIGTERM)
        except OSError:
            pass
    return hit


def stop_game(appid):
    """Close what a lab run launched. The old '^[^ ]*wineserver( |$)' never matched notproton's wineserver-arm64 under
    'Application Support' (space in the path), so lab games kept running and blocked installs (ICARUS, 2026-11-01)."""
    pat = rf"[\\/]common[\\/]+{appid}[\\/]|launchers/{appid}/"
    # 2026-11-11 (sem leak): SIGKILL leaks Steam-overlay POSIX semaphores in every Wine process, so give TERM time to work
    # (poll up to 25 s / 20 s) and only SIGKILL what is still alive.
    wine_pat = r"notproton/runners/[^ ]*/(wineserver(-arm64|-x86)?|wine(64)?-preloader)( |$)|^[^ ]*wineserver( |$)"
    pkill_safe(pat)
    for _ in range(25):
        if sh("pgrep", "-f", pat).returncode != 0:
            break
        time.sleep(1)
    pkill_safe(pat, "KILL")
    sh("pkill", "-f", r"notproton/runners/[^ ]*/(wineserver(-arm64|-x86)?|wine(64)?-preloader)( |$)")
    sh("pkill", "-f", r"^[^ ]*wineserver( |$)")
    for _ in range(20):
        if sh("pgrep", "-f", wine_pat).returncode != 0:
            break
        time.sleep(1)
    sh("pkill", "-9", "-f", r"notproton/runners/[^ ]*/(wineserver(-arm64|-x86)?|wine(64)?-preloader)( |$)|^[^ ]*(wine64-preloader|wineserver)( |$)")


STEAM_CONSOLE = STEAM / "logs/console_log.txt"


def steam_chooser_waiting(appid, since, log_path=None):
    """True if Steam's console log shows this app waiting on its launch-option chooser (e.g. ICARUS DX11/DX12) after
    `since`. Only ShowLaunchOption counts: EULA / sign-in prompts are other tasks and are never clicked."""
    return steam_waiting(appid, since, log_path) == "ShowLaunchOption"


def steam_waiting(appid, since, log_path=None):
    """Name of the Steam pre-launch task this app is waiting on after `since` ("ShowLaunchOption", "ShowEula", ...), or "".
    ShowEula went undetected until 2026-11-13: God of War Ragnarok's runs were filed as no-launch/cause unknown while
    console_log said 'LaunchApp waiting for user response to ShowEula'."""
    lp = Path(log_path) if log_path else STEAM_CONSOLE
    try:
        with open(lp, "rb") as f:
            f.seek(max(0, lp.stat().st_size - 300_000))
            lines = f.read().decode(errors="ignore").splitlines()
    except OSError:
        return False
    for line in reversed(lines):
        m = re.match(r"\[(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\]", line)
        if not m:
            continue
        if datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S").timestamp() < since - 5:
            return ""
        w = re.search(r"waiting for user response to (\w+)", line) if f"AppID {appid}," in line else None
        if w:
            return w.group(1)
    return ""


def screen_click(x, y, game=False):
    """Real mouse click at screen points via the shot daemon; Steam's CEF dialogs ignore System Events clicks.
    Refused while the user is at the Mac (it moves their pointer and clicks into their screen)."""
    if user_present():
        print("refused: real mouse click while the user is at the Mac", file=sys.stderr)
        return False
    req = LAB / "shot-req"; req.mkdir(exist_ok=True)
    name = f"c{int(time.time()*1000)}"
    syn = LAB / "coexist" / "synthetic.json"  # idle_seconds() skips our own click events (see there)
    syn.parent.mkdir(exist_ok=True)
    rec = {"start": time.time(), "end": time.time() + 15, "idle_before": idle_seconds()}
    syn.write_text(json.dumps(rec))
    # game=True: the daemon brings the window's app in front and presses slowly (Wine/Unity ignore a fast background click)
    (req / f"{name}.click").write_text(f"{float(x):.0f} {float(y):.0f}{' game' if game else ''}\n")
    for _ in range(20):
        time.sleep(0.5)
        if not (req / f"{name}.click").exists():
            rec["end"] = time.time() + 12  # picked up; game mode = activate (up to 3 x System Events frontmost + 0.6 s) + slow press: +4 s was too short (2026-11-10)
            syn.write_text(json.dumps(rec))
            return True
    return False


LAB_SCREEN = (-1920, -1080, 1920, 1080)  # BetterDisplay "Lab Screen" global bounds (knowledge/lab-coexistence-mode.md)


def chooser_to_lab_screen(appid):
    """Move this game's Steam launch-option chooser (a Steam Helper window titled with the game name) to the middle of
    the Lab Screen: off the user's display, and Chromium keeps drawing it there (covered, it renders black).
    Returns its (x, y, w, h) in global points, or None if there is no such window."""
    title = manifest(appid).get("name", "").replace('"', "").replace("\\", "")
    if not title:
        return None
    lx, ly, lw, lh = LAB_SCREEN
    out = ui_out(f'''tell application "System Events" to tell process "Steam Helper"
  set w to window "{title}"
  set {{ww, wh}} to size of w
  set position of w to {{{lx} + ({lw} - ww) div 2, {ly} + ({lh} - wh) div 2}}
  set {{px, py}} to position of w
  return (px as text) & " " & (py as text) & " " & (ww as text) & " " & (wh as text)
end tell''', 15) or ""
    try:
        return tuple(int(v) for v in out.split()[:4])
    except ValueError:
        return None


def click_chooser(appid):
    """Steam's launch-option chooser (ICARUS DX11/DX12): move it to the Lab Screen, then, only with nobody at the Mac,
    tick "Always use this option" and press Play with real clicks there (pointer restored), so later launches skip it.
    lab/<appid>/chooser-rel = window-relative points "playX playY [alwaysX alwaysY]". With the user present nothing is
    clicked: Steam's CEF drops every background click (CGEventPostToPid, SkyLight SLEventPostToPid; AX tree is off).
    Returns a log dict, or None if no chooser-rel is saved."""
    rel = LAB / appid / "chooser-rel"
    if not rel.exists():
        return None
    try:
        v = [float(t) for t in rel.read_text().split()]
    except ValueError:
        return None
    b = chooser_to_lab_screen(appid)
    res = {"rel": v, "window": b, "clicked": False}
    if not b:
        res["result"] = "chooser window not found"
    elif user_present():
        res["result"] = "deferred: user at the Mac; one real click is needed while they are away"
    else:
        x0, y0, w0 = b[0], b[1], b[2]
        pts = [(x0 + w0 / 2, y0 + 12)]  # empty title strip: brings the window forward without hitting a control
        if len(v) >= 4:
            pts.append((x0 + v[2], y0 + v[3]))
        pts.append((x0 + v[0], y0 + v[1]))
        ok = True
        for x, y in pts:
            ok = ok and screen_click(x, y)
            time.sleep(0.6)
        res.update(clicked=ok, result="always-use + play" if len(v) >= 4 else "play")
    return res


INGAME_DEFER = {}  # why a due ingame click was not made (poll counts), recorded as ingame_deferred: a silent skip hid a
# broken user_present() for a whole day (2026-11-03)


def ingame_click_step(appid, t0, done):
    """Clicks a game's own start-up dialogs (e.g. Underworlds' "Online or Offline"). lab/<appid>/ingame-clicks holds one
    "after_s relX relY" line per click: seconds after launch, then window-relative points. Each line is clicked once,
    at most one per call, only with nobody at the Mac and a tracked game window. The origin is the Lab Screen's top-left
    (where the guard keeps game windows; exact for full-window games). Never for EULA, terms or sign-in buttons: the file
    has no text matching, so only add coordinates for dialogs that are not those. Appends to `done` (recorded in the result)."""
    path = LAB / appid / "ingame-clicks"
    if not path.exists():
        return
    lines = [ln.split() for ln in path.read_text().splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    for i, v in enumerate(lines):
        if any(d["line"] == i for d in done):
            continue
        try:
            parts = [float(t) for t in v]
        except ValueError:
            parts = []
        if len(parts) != 3:
            done.append({"line": i, "result": "bad line: " + " ".join(v)})
            continue
        after, rx, ry = parts
        if time.time() - t0 < after:
            continue
        if user_present():
            INGAME_DEFER["user present"] = INGAME_DEFER.get("user present", 0) + 1
            return  # deferred until the user is away
        win = guard_state().get("lab_window_ids") or []
        if not win:
            INGAME_DEFER["no game window"] = INGAME_DEFER.get("no game window", 0) + 1
            return  # no tracked game window yet; retry on the next poll
        gx, gy = LAB_SCREEN[0] + rx, LAB_SCREEN[1] + ry
        hold = COEXIST / "focus-hold"
        # labguard lets the game keep focus until this epoch (it caps at 5 s). Not deleted after screen_click: that returns
        # when the daemon picks the request up, before it activates the window, so an early delete voided the hold.
        hold.write_text(f"{time.time() + 9:.1f}\n")
        ok = screen_click(gx, gy, game=True)
        done.append({"line": i, "after_s": after, "rel": [rx, ry], "global": [gx, gy], "window_ids": win,
                     "clicked": ok, "at_s": round(time.time() - t0)})
        return


def live_click_step(appid, t0, done):
    """Clicks queued by `game-lab.py gclick <appid> relX relY` while `run` is in progress, so one lab run can walk a game's
    menus screen by screen (shot, read it, gclick, shot again) instead of learning one click per run. Same limits as
    ingame-clicks (nobody at the Mac, tracked game window, focus hold); never for EULA, terms or sign-in buttons. Each made
    click is appended to ingame-clicks with its launch-relative time, so later runs replay the path without help."""
    q = LAB / appid / "live-clicks"
    reqs = sorted(q.glob("*.click")) if q.exists() else []
    if not reqs:
        return
    if user_present():
        INGAME_DEFER["live: user present"] = INGAME_DEFER.get("live: user present", 0) + 1
        return
    win = guard_state().get("lab_window_ids") or []
    if not win:
        INGAME_DEFER["live: no game window"] = INGAME_DEFER.get("live: no game window", 0) + 1
        return
    f = reqs[0]
    try:
        rx, ry = [float(t) for t in f.read_text().split()[:2]]
    except ValueError:
        f.unlink(missing_ok=True)
        done.append({"live": True, "result": "bad live click"})
        return
    gx, gy = LAB_SCREEN[0] + rx, LAB_SCREEN[1] + ry
    (COEXIST / "focus-hold").write_text(f"{time.time() + 4.5:.1f}\n")
    ok = screen_click(gx, gy, game=True)
    at = round(time.time() - t0)
    path = LAB / appid / "ingame-clicks"
    old = path.read_text() if path.exists() else ""
    n = len([ln for ln in old.splitlines() if ln.strip() and not ln.lstrip().startswith("#")])
    if ok:
        path.write_text(old + ("" if not old or old.endswith("\n") else "\n")
                        + f"# live click {time.strftime('%Y-%m-%d %H:%M')} (gclick)\n{at} {rx:.0f} {ry:.0f}\n")
    # mark the appended line done so this run does not replay it
    done.append({"line": n, "live": True, "rel": [rx, ry], "global": [gx, gy], "window_ids": win, "clicked": ok, "at_s": at})
    (f.with_suffix(".done")).write_text(json.dumps({"clicked": ok, "at_s": at}))
    f.unlink(missing_ok=True)


KEYCODES = {"e": 14, "enter": 36, "return": 36, "space": 49, "escape": 53, "esc": 53, "tab": 48, "y": 16, "f": 3, "x": 7,
            "up": 126, "down": 125, "left": 123, "right": 124}


def screen_key(keycode):
    """Key press posted to the game's process only (CGEventPostToPid, after activating its window) via the shot daemon.
    Window found at the Lab Screen centre. Refused while the user is at the Mac. Returns True once the daemon took it."""
    if user_present():
        print("refused: key press while the user is at the Mac", file=sys.stderr)
        return False
    req = LAB / "shot-req"; req.mkdir(exist_ok=True)
    name = f"k{int(time.time()*1000)}"
    syn = LAB / "coexist" / "synthetic.json"
    syn.parent.mkdir(exist_ok=True)
    rec = {"start": time.time(), "end": time.time() + 15, "idle_before": idle_seconds()}
    syn.write_text(json.dumps(rec))
    cx, cy = LAB_SCREEN[0] + LAB_SCREEN[2] // 2, LAB_SCREEN[1] + LAB_SCREEN[3] // 2
    (COEXIST / "focus-hold").write_text(f"{time.time() + 4.5:.1f}\n")
    (req / f"{name}.key").write_text(f"{int(keycode)} {cx} {cy}\n")
    for _ in range(20):
        time.sleep(0.5)
        if not (req / f"{name}.key").exists():
            rec["end"] = time.time() + 12  # post-key.sh: up to 3 frontmost tries x ~1 s + the key (2026-11-10: +4 s let our own key read as the user)
            syn.write_text(json.dumps(rec))
            return True
    return False


WINDOW_DIAG_DONE = set()


def lab_centre_exe_windows(appid=None):
    """On-screen windows at the Lab Screen centre (any layer), for the key step when the guard lists no game window.
    Wine raises an active fullscreen window on captured displays to CGShieldingWindowLevel()+1, which the guard's old
    layer 0..30 filter skipped (KCD2 2026-11-12: game rendered on the Lab Screen, 17 key presses deferred). The first
    call per run writes every window there to lab/<appid>/window-diag-*.json so a miss can be diagnosed from data."""
    cx, cy = LAB_SCREEN[0] + LAB_SCREEN[2] // 2, LAB_SCREEN[1] + LAB_SCREEN[3] // 2
    js = ("ObjC.import('Cocoa');ObjC.import('CoreGraphics');var ws=ObjC.deepUnwrap(ObjC.castRefToObject("
          "$.CGWindowListCopyWindowInfo($.kCGWindowListOptionOnScreenOnly,0)))||[];JSON.stringify(ws.filter(function(w){"
          f"var b=w.kCGWindowBounds||{{}};return {cx}>=b.X&&{cx}<b.X+b.Width&&{cy}>=b.Y&&{cy}<b.Y+b.Height}}).map(function(w){{"
          "var b=w.kCGWindowBounds;return {num:w.kCGWindowNumber,pid:w.kCGWindowOwnerPID,owner:w.kCGWindowOwnerName||'',"
          "layer:w.kCGWindowLayer,x:b.X,y:b.Y,w:b.Width,h:b.Height}}))")
    try:
        r = subprocess.run(["osascript", "-l", "JavaScript", "-e", js], capture_output=True, text=True, timeout=10)
        wins = json.loads(r.stdout or "[]")
    except Exception:
        wins = []
    if appid and appid not in WINDOW_DIAG_DONE:
        WINDOW_DIAG_DONE.add(appid)
        try:
            (LAB / appid / f"window-diag-{time.strftime('%Y%m%d-%H%M%S')}.json").write_text(json.dumps(
                {"guard_ids": guard_state().get("lab_window_ids"), "at": [cx, cy], "windows": wins}, indent=1))
        except Exception:
            pass
    return [w for w in wins if str(w.get("owner", "")).lower().endswith(".exe") and w.get("w", 0) > 40 and w.get("h", 0) > 40]


def ingame_key_step(appid, t0, done):
    """Key presses for a game's own start-up screens ("press E to continue"). lab/<appid>/ingame-keys holds one
    "after_s KEY" line per press (KEY = a name in KEYCODES). Same limits as ingame-clicks: each line once, at most one per
    call, only with nobody at the Mac and a tracked game window (or a *.exe window at the Lab Screen centre); no text
    matching. EULA/terms keys are allowed under the user's standing permission (2026-11-04, logged in lab/AGREEMENTS.md);
    never sign-in or purchase screens. Also drains `gkey` requests (lab/<appid>/live-keys), appending them to ingame-keys."""
    path = LAB / appid / "ingame-keys"
    q = LAB / appid / "live-keys"
    reqs = sorted(q.glob("*.key")) if q.exists() else []
    if reqs:
        if user_present():
            INGAME_DEFER["live key: user present"] = INGAME_DEFER.get("live key: user present", 0) + 1
            return
        win = guard_state().get("lab_window_ids") or lab_centre_exe_windows(appid)
        if not win:
            INGAME_DEFER["live key: no game window"] = INGAME_DEFER.get("live key: no game window", 0) + 1
            return
        f = reqs[0]
        key = f.read_text().strip().lower()
        code = KEYCODES.get(key)
        at = round(time.time() - t0)
        old = path.read_text() if path.exists() else ""
        n = len([ln for ln in old.splitlines() if ln.strip() and not ln.lstrip().startswith("#")])
        ok = bool(code is not None and screen_key(code))
        if ok:
            path.write_text(old + ("" if not old or old.endswith("\n") else "\n")
                            + f"# live key {time.strftime('%Y-%m-%d %H:%M')} (gkey)\n{at} {key}\n")
        done.append({"line": -1, "kline": n, "key_live": True, "key": key, "pressed": ok, "at_s": at})
        f.with_suffix(".done").write_text(json.dumps({"pressed": ok, "at_s": at}))
        f.unlink(missing_ok=True)
        return
    if not path.exists():
        return
    lines = [ln.split() for ln in path.read_text().splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    for i, v in enumerate(lines):
        if any(d.get("kline") == i for d in done):
            continue
        if len(v) != 2 or v[1].lower() not in KEYCODES or not v[0].replace(".", "", 1).isdigit():
            done.append({"line": -1, "kline": i, "key": " ".join(v), "result": "bad line"})
            continue
        if time.time() - t0 < float(v[0]):
            continue
        if user_present():
            INGAME_DEFER["key: user present"] = INGAME_DEFER.get("key: user present", 0) + 1
            return
        if not (guard_state().get("lab_window_ids") or lab_centre_exe_windows(appid)):
            INGAME_DEFER["key: no game window"] = INGAME_DEFER.get("key: no game window", 0) + 1
            return
        ok = screen_key(KEYCODES[v[1].lower()])
        done.append({"line": -1, "kline": i, "key": v[1].lower(), "after_s": float(v[0]), "pressed": ok, "at_s": round(time.time() - t0)})
        return


def looks_failed(result):
    return bool(result.get("exited_early_at_s")) or not result.get("wine_started")


UI_OK_APPS = {"system events", "steam", "com.valvesoftware.steam", "com.apple.systemevents"}


def ui_bad_target(script):
    """First AppleScript target app that has no Automation consent (would pop a TCC prompt), else None.
    Also refuses any mention of Finder: a `process "Finder"` / `tell app "Finder"` pops "bash wants to control Finder" (2026-10-31)."""
    m = re.search(r'finder', script, re.I)
    if m:
        return "Finder"
    for m in re.finditer(r'(?:app(?:lication)?|tell)(?: id)?\s+"([^"]+)"', script, re.I):
        if m.group(1).lower() not in UI_OK_APPS:
            return m.group(0)
    return None


OCR_BIN = Path(__file__).with_name("ocr-vision")  # built from ocr-vision.swift (Apple Vision, no network)
MENU_TEXT = re.compile(r"^\s*(pick your language|start game|new game|continue|load game|options|settings|credits"
                       r"|quit( game)?|exit( game)?|load from last sav\w* data|select sav\w* data to load|change sav\w* slot"
                       r"|no sav\w* data found\.?|proceed\??)\s*$", re.I)
LOADING_TEXT = re.compile(r"^\s*(compiling( \w+)? shaders?\.*|(now )?loading\.*|please wait\.*|preparing\.*|building shader cache\.*)\s*$", re.I)
ADVANCE_TEXT = re.compile(r"^\s*(start game|new game|continue)\s*$", re.I)
MENU_CLICK_MAX = 3  # live clicks queued per run for menu advances
MENU_LABEL_MAX = 2  # ...and at most this many for the same label


# Steam's "You are logged in on another computer already playing X. Launching here will disconnect the other session"
# (2026-11-08: the user played Enshrouded elsewhere for hours; every lab/sweep launch stalled on this dialog). Never press
# Continue (it kicks the user's own session); record it, quit Steam (dismisses the dialog) and back off.
STEAM_ELSEWHERE = re.compile(r"logged in on another computer|will disconnect the other session", re.I)
ELSEWHERE_BACKOFF_S = 45 * 60


def steam_elsewhere_text(text):
    return bool(STEAM_ELSEWHERE.search(text or ""))


def mark_steam_elsewhere(text):
    m = re.search(r"already playing ([^.\n]+)", text or "")
    prev = steam_elsewhere_recent(3 * ELSEWHERE_BACKOFF_S) or {}   # one streak while seen again within 2 h 15 min
    (LAB / ".steam-in-use-elsewhere").write_text(json.dumps({"t": time.time(), "when": datetime.now().isoformat(timespec="seconds"),
                                          "first_seen": prev.get("first_seen", time.time()),
                                          "other_game": m.group(1).strip() if m else None}))


def steam_elsewhere_recent(max_age=ELSEWHERE_BACKOFF_S):
    """Marker dict if the user's account was seen in-game on another computer within max_age seconds, else None."""
    try:
        d = json.loads((LAB / ".steam-in-use-elsewhere").read_text())
        return d if time.time() - d.get("t", 0) < max_age else None
    except (OSError, ValueError):
        return None


def ocr_lines(path, timeout=60):
    """Apple Vision OCR of a screenshot. Returns (lines, (w, h)) with lines = [(x, y, w, h, text)] as fractions of the
    image, origin top-left. Empty on any failure: a missing or failed OCR is 'no evidence', never a crash."""
    try:
        r = subprocess.run([str(OCR_BIN), str(path)], capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return [], None
    size, lines = None, []
    for ln in r.stdout.splitlines():
        if ln.startswith("# "):
            size = tuple(int(t) for t in ln[2:].split()[:2])
            continue
        geo, _, text = ln.partition("\t")
        try:
            x, y, w, h = (float(t) for t in geo.split())
        except ValueError:
            continue
        lines.append((x, y, w, h, text))
    return lines, size


def menu_evidence(lines):
    """Menu screen by OCR: boxes whose whole text is a menu label, outside the Metal HUD panel (top-right). 'advance' is
    the centre of the obvious button (Start game / New game / Continue) as image fractions, or None. Nothing is advanced
    when the screen also says terms, sign-in, purchase etc. (CLICK_REFUSE)."""
    body = [b for b in lines if not (b[0] >= 0.79 and b[1] <= 0.27)]
    labels = [b[4].strip() for b in body if MENU_TEXT.match(b[4])]
    adv = None
    if labels and not CLICK_REFUSE.search(" ".join(b[4] for b in body)):
        for x, y, w, h, t in body:
            if ADVANCE_TEXT.match(t):
                adv = {"label": t.strip(), "fx": x + w / 2, "fy": y + h / 2}
                break
    loading = [b[4].strip() for b in body if LOADING_TEXT.match(b[4])]
    return {"labels": labels, "advance": adv, "loading": loading}


def stage_of(hud, saw_wine, menu=False, loading=False):
    """Where the run got to. 'menu' when the last screenshot shows menu labels (a menu has a steady HUD fps too, so
    fps alone is not gameplay). 'gameplay' only when frames were presented; a running game with no presents is
    most likely the launcher/menu (e.g. the Enshrouded settings dialog with Play!), so it is recorded, not a silent 0."""
    if not saw_wine:
        return "no-launch"
    if loading and not menu:
        return "loading"  # shader-compile / loading screen: steady HUD fps, but no gameplay yet
    if menu:
        return "menu"
    if hud.get("fps_samples", 0) > 0:
        return "gameplay"
    return "launcher-or-menu-no-frames"


def user_save_files(appid):
    """Steam Cloud save files of appid that predate the lab's first result for it, i.e. the user's own progress (DD2
    2026-11-06: data001Slot.bin from 2026-10-18, synced in when the lab installed the game). [] if none."""
    first = [f.stat().st_mtime for f in (LAB / str(appid)).glob("result-*.json")]
    t0 = min(first) if first else time.time()
    return [f for f in STEAM.glob(f"userdata/[0-9]*/{appid}/remote/**/*") if f.is_file() and f.stat().st_mtime < t0]


def backup_user_saves(appid, keep=5):
    """Copy the game's Steam Cloud save dirs to lab/<appid>/save-backups/<stamp> before a run when they hold the user's
    own saves (never lose user data to a lab run). Keeps the newest `keep`. Returns the backup dir or None."""
    if not user_save_files(appid):
        return None
    dst = LAB / str(appid) / "save-backups" / datetime.now().strftime("%Y%m%d-%H%M%S")
    for src in STEAM.glob(f"userdata/[0-9]*/{appid}/remote"):
        shutil.copytree(src, dst / src.parent.parent.name / "remote", dirs_exist_ok=True)
    olds = sorted((LAB / str(appid) / "save-backups").iterdir())[:-keep]
    for o in olds:
        shutil.rmtree(o, ignore_errors=True)
    return dst


def queue_menu_advance(appid, shot_path, queued):
    """If a screenshot shows a menu with an obvious advance button (Start game, New game, Continue), queue a live click
    on it. The click runs in live_click_step, so the user-present, game-window and focus checks still apply.
    `queued` is the list of labels already queued this run. Returns the queued entry or None."""
    lines, size = ocr_lines(shot_path)
    adv = menu_evidence(lines)["advance"]
    if not adv or not size or len(queued) >= MENU_CLICK_MAX or queued.count(adv["label"]) >= MENU_LABEL_MAX:
        return None
    # the user's own saves: never start a new game over them or continue (and autosave) into them; a title screen's
    # "Start game" only opens the menu
    if re.match(r"\s*(new game|continue)\s*$", adv["label"], re.I) and user_save_files(appid):
        return None
    q = LAB / appid / "live-clicks"
    q.mkdir(parents=True, exist_ok=True)
    rx, ry = adv["fx"] * size[0], adv["fy"] * size[1]
    (q / f"menu-{int(time.time() * 1000)}.click").write_text(f"{rx:.0f} {ry:.0f}\n")
    queued.append(adv["label"])
    return {"label": adv["label"], "rel": [round(rx), round(ry)], "shot": shot_path.name}


CLICK_OK = re.compile(r"^\s*(play!?|launch|start|ok)\s*$", re.I)
CLICK_REFUSE = re.compile(r"eula|terms|agreement|accept|license|sign in|log in|password|purchase|buy", re.I)
AUTO_CLICK_MAX = 2


def click_allowed(label, window_text=""):
    """Hard guard for the automatic launcher step: only Play/Play!/Launch/Start/OK, never EULA/login/purchase text."""
    if CLICK_REFUSE.search(label or "") or CLICK_REFUSE.search(window_text or ""):
        return False
    return bool(CLICK_OK.match(label or ""))


def ui_out(script, timeout=30):
    """Like ui() but returns the helper's output text (None on refusal/timeout)."""
    if ui_bad_target(script) or keys_refused(script):
        return None
    req = LAB / "shot-req"
    name = f"{os.getpid()}-{time.time():.0f}"
    (req / f"{name}.applescript").write_text(script)
    out = req / f"{name}.out"
    for _ in range(timeout):
        time.sleep(1)
        if out.exists():
            time.sleep(0.5)
            t = out.read_text()
            out.unlink()
            return t
    return None


def auto_click_launcher():
    """Find a launcher/settings window of the Wine game and press an allowed button via AX. Returns a log dict or None."""
    listing = ui_out("""tell application "System Events"
  set r to ""
  repeat with p in (every process whose name is "wine64-preloader" or name is "wine" or name is "wine-preloader" or name ends with ".exe")
    repeat with w in windows of p
      set wt to name of w
      try
        set wt to wt & " " & ((value of every static text of w) as string)
      end try
      repeat with b in (buttons of w)
        set r to r & (name of p) & tab & wt & tab & (name of b) & linefeed
      end repeat
    end repeat
  end repeat
  return r
end tell""")
    for line in (listing or "").splitlines():
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        pname, wtext, label = parts[0], parts[1], parts[2]
        if not click_allowed(label, wtext):
            continue
        q = lambda x: x.replace("\\", "\\\\").replace('"', '\\"')
        res = ui_out('tell application "System Events" to tell process "%s"\n  click (first button of (first window whose (name of every button) contains "%s") whose name is "%s")\nend tell' % (q(pname), q(label), q(label)))
        return {"process": pname, "label": label, "window_text": wtext[:120], "when": datetime.now().isoformat(timespec="seconds"), "result": (res or "no-output").strip()[:120]}
    return None


KEYS = re.compile(r"\b(keystroke|key code|key down|key up)\b", re.I)


def keys_refused(script):
    """Keystrokes go to the frontmost app, which in coexistence mode is the user's: refuse them while the user is at the
    Mac or a lab guard runs. Game input only through window-targeted actions (click button of window ...)."""
    if KEYS.search(script) and (user_present() or GUARD_ON.exists()):
        return "keystrokes while the user is at the Mac / coexistence guard on (they would land in the user's app)"
    return None


def ui(script, timeout=30):
    """Run AppleScript through the helper (it has Accessibility; claude-started processes don't). Prints its output."""
    bad = ui_bad_target(script) or keys_refused(script)
    if bad:
        print(f"refused: {bad} (only System Events/Steam allowed; other apps trigger a macOS Automation prompt)")
        return False
    req = LAB / "shot-req"
    name = f"{os.getpid()}-{time.time():.0f}"
    (req / f"{name}.applescript").write_text(script)
    out = req / f"{name}.out"
    for _ in range(timeout):
        time.sleep(1)
        if out.exists():
            time.sleep(0.5)
            print(out.read_text())
            out.unlink()
            return True
    return False


def guard_start(appid, timeout=15):
    """Turn on the coexistence guard (shot daemon starts labguard.js within ~1 s). True once it reports."""
    COEXIST.mkdir(exist_ok=True)
    GUARD_ON.write_text(f"{appid} {os.getpid()}\n")
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            if json.loads(GUARD_STATE.read_text()).get("updated", 0) > t0 and guard_state():
                return True
        except Exception:
            pass
        time.sleep(0.5)
    return False


def guard_stop():
    """Turn the guard off and return its final counters (thefts, max_theft_ms, on_main_events, max_on_main_ms...)."""
    GUARD_ON.unlink(missing_ok=True)
    for _ in range(10):
        time.sleep(0.5)
        try:
            d = json.loads(GUARD_STATE.read_text())
            if d.get("stopped"):
                return d
        except Exception:
            pass
    return {"error": "guard did not report a stop"}


# --- pre-launch static checks: detection only, nothing is modified, bypassed or launched ---
NOTPROTON = Path.home() / "Library/Application Support/notproton"
PE_ARCH = {0x14C: "x86", 0x8664: "x64", 0xAA64: "ARM64"}
# basenames and folder names; any hit is an anti-cheat that runs at kernel level (or EAC, which the lab does not run)
AC_PATTERNS = ["easyanticheat*", "eaanticheat*", "beservice*", "bedaisy*", "battleye*", "vgk.sys", "vgc.exe", "vgc.sys",
               "xigncode*", "xhunter1.sys", "x3.xem", "gameguard*", "nprotect*", "mhyprot*", "ace-*"]
# priority order: first API found wins; backend_hint is a CX_GRAPHICS_BACKEND value (CrossOver 27 accepts d3dmetal, dxmt,
# dxvk, wined3d) or None. dx12 -> d3dmetal and dx10/11 -> dxmt follow knowledge/d3dmetal-crossover.md and dxmt.md (DXMT
# implements D3D10/11 only). vulkan and opengl have no CX_GRAPHICS_BACKEND value: MoltenVK sits under Wine's Vulkan driver.
DX_APIS = [("dx12", ("d3d12.dll",), "d3dmetal"), ("dx11", ("d3d11.dll",), "dxmt"),
           ("dx10", ("d3d10.dll", "d3d10_1.dll", "d3d10core.dll"), "dxmt"), ("dx9", ("d3d9.dll",), None),
           ("vulkan", ("vulkan-1.dll",), None), ("opengl", ("opengl32.dll",), None)]
PE_SKIP = re.compile(r"unins|redist|setup|crash|prereq|dxsetup|directx|dotnet|launcher|eac|beservice", re.I)
PE_CAP = 400
CACHE_NAME = re.compile(r"(dxmt|d3dmetal|metal).*cache|cache.*(dxmt|d3dmetal|metal)", re.I)
PRE_EXTRA = {}  # appid -> {preflight, versions, shader_cache_reset}; merged into every result json of this run


def is_ac(name):
    return any(fnmatch.fnmatch(name.lower(), p) for p in AC_PATTERNS)


def pe_scan(path):
    """(arch, imported DLL names) from the PE headers and the import + delay-import directories. Bounded reads only."""
    with open(path, "rb") as f:
        if f.read(2) != b"MZ":
            raise ValueError("no MZ header")
        f.seek(0x3C)
        e = struct.unpack("<I", f.read(4))[0]
        f.seek(e)
        if f.read(4) != b"PE\0\0":
            raise ValueError("no PE signature")
        machine, nsec, _, _, _, optsz, _ = struct.unpack("<HHIIIHH", f.read(20))
        opt = f.read(optsz)
        magic = struct.unpack_from("<H", opt, 0)[0]
        if magic == 0x20B:  # PE32+
            ibase, ndd_off = struct.unpack_from("<Q", opt, 24)[0], 108
        elif magic == 0x10B:  # PE32
            ibase, ndd_off = struct.unpack_from("<I", opt, 28)[0], 92
        else:
            raise ValueError("bad optional header magic")
        ndd = min(16, struct.unpack_from("<I", opt, ndd_off)[0])
        dirs = [struct.unpack_from("<II", opt, ndd_off + 4 + 8 * i) for i in range(ndd)]
        f.seek(e + 24 + optsz)
        secs = []
        for _ in range(nsec):
            s = f.read(40)
            vs, va, raw, ptr = struct.unpack_from("<IIII", s, 8)
            secs.append((va, max(vs, raw), ptr))

        def off(rva):
            for va, size, ptr in secs:
                if va <= rva < va + size:
                    return rva - va + ptr
            return None

        def cstr(rva):
            o = off(rva)
            if o is None:
                return ""
            f.seek(o)
            return f.read(256).split(b"\0", 1)[0].decode("latin-1", "replace").lower()

        names = []
        for idx, delay in ((1, False), (13, True)):
            if idx >= len(dirs) or not dirs[idx][0] or off(dirs[idx][0]) is None:
                continue
            size = 32 if delay else 20
            for i in range(256):
                f.seek(off(dirs[idx][0]) + i * size)
                d = f.read(size)
                if len(d) < size:
                    break
                if delay:
                    attrs, nrva = struct.unpack_from("<II", d, 0)
                    if not nrva:
                        break
                    if not (attrs & 1):  # old-style descriptor: DllNameRVA holds a VA
                        nrva -= ibase
                else:
                    nrva = struct.unpack_from("<I", d, 12)[0]
                    if not nrva:
                        break
                n = cstr(nrva)
                if n:
                    names.append(n)
    return PE_ARCH.get(machine, f"0x{machine:x}"), sorted(set(names))


def preflight(appid):
    """Read-only scan of an installed game's .exe/.dll files. verdict blocked-ac when an anti-cheat marker is an imported
    DLL or a file/folder name under the install; otherwise ok. Never launches, writes or bypasses anything."""
    root = APPS / "common" / (manifest(appid).get("installdir") or "__none__")
    if not root.is_dir():
        return {"appid": appid, "verdict": "unknown", "error": f"install dir not found: {root.name}"}
    pes, ac = [], set()
    for dp, dns, fns in os.walk(root):
        rel = Path(dp).relative_to(root)
        if len(rel.parts) >= 6:
            dns[:] = []
        if rel.parts and is_ac(rel.name):
            ac.add(f"folder {rel}")
        for fn in fns:
            if is_ac(fn):
                ac.add(f"file {rel / fn}")
            if fn.lower().endswith((".exe", ".dll")) and len(pes) < PE_CAP:
                pes.append((Path(dp) / fn, rel / fn))
    arch_counts, unreadable, imports, exes = {}, 0, set(), []
    for p, rel in pes:
        try:
            arch, imps = pe_scan(p)
        except (OSError, ValueError, struct.error):
            unreadable += 1
            continue
        arch_counts[arch] = arch_counts.get(arch, 0) + 1
        imports.update(imps)
        for imp in imps:
            if is_ac(imp):
                ac.add(f"{rel} imports {imp}")
        if rel.suffix.lower() == ".exe" and not PE_SKIP.search(rel.name):
            exes.append((p.stat().st_size, str(rel), arch))
    game_size, game_exe, game_arch = max(exes, default=(0, None, None))
    apis = [(name, backend) for name, dlls, backend in DX_APIS if any(d in imports for d in dlls)]
    primary = apis[0] if apis else (None, None)
    out = {"appid": appid, "root": root.name, "game_exe": game_exe, "game_arch": game_arch, "arch_counts": arch_counts,
           "pe_scanned": len(pes) - unreadable, "pe_unreadable": unreadable, "directx": [a for a, _ in apis],
           "directx_primary": primary[0] or "unknown", "backend_hint": primary[1], "anticheat": sorted(ac),
           "verdict": "blocked-ac" if ac else ("not-installed" if not pes else "ok")}
    (LAB / str(appid)).mkdir(parents=True, exist_ok=True)
    (LAB / str(appid) / "preflight.json").write_text(json.dumps(out, indent=1))
    return out


def runner_versions():
    """Versions recorded in every result: NotProton runner, NotProton app, D3DMetal (both GPTK lines), DXMT, macOS. Read-only."""
    v = {"runner": RUNNER.parent.name, "notproton": None, "apple_gptk": None, "apple_gptk3": None, "dxmt": None,
         "macos_product": None, "macos_build": None}
    try:
        v["notproton"] = json.loads((NOTPROTON / "install-build.json").read_text()).get("version")
    except Exception:
        pass
    for key in ("apple_gptk", "apple_gptk3"):
        try:
            p = RUNNER / "lib" / key / "external/D3DMetal.framework/Resources/Info.plist"
            v[key] = plistlib.loads(p.read_bytes()).get("CFBundleShortVersionString")
        except Exception:
            pass
    try:
        m = re.search(rb"v0\.\d+(?:-\d+-g[0-9a-f]+)?", (RUNNER / "lib/dxmt/x86_64-windows/d3d11.dll").read_bytes())
        v["dxmt"] = m.group(0).decode() if m else None
    except OSError:
        pass
    for key, flag in (("macos_product", "-productVersion"), ("macos_build", "-buildVersion")):
        r = subprocess.run(["sw_vers", flag], capture_output=True, text=True)
        v[key] = r.stdout.strip() or None
    return v


def shader_cache_reset(appid, versions):
    """If any version changed since this game's last recorded run, delete its D3DMetal/DXMT cache entries inside its own
    bottle (compatdata/APPID only). The default Metal cache under ~/Library/Caches is never touched. The caller stores the
    new versions only when ok is true. First sighting records versions without deleting anything."""
    prev = load()["games"].get(str(appid), {}).get("versions")
    if prev is None:
        return {"ok": True, "changed": [], "removed": [], "note": "first run: versions recorded, nothing cleared"}
    changed = sorted(k for k in set(prev) | set(versions) if prev.get(k) != versions.get(k))
    if not changed:
        return {"ok": True, "changed": [], "removed": []}
    if wine_running():
        return {"ok": False, "changed": changed, "removed": [], "note": "wine running; reset skipped, retried next run"}
    bottle = APPS / "compatdata" / str(appid)
    removed, ok = [], True
    targets = [Path(dp) / n for dp, dns, fns in os.walk(bottle) for n in dns + fns if CACHE_NAME.search(n)] if bottle.is_dir() else []
    for p in targets:
        if str(appid) not in str(p) or p == bottle or not (p.exists() or p.is_symlink()):
            continue
        try:
            if p.is_dir() and not p.is_symlink():
                shutil.rmtree(p)
            else:
                p.unlink()
            removed.append(str(p.relative_to(bottle)))
        except OSError as e:
            ok = False
            removed.append(f"{p.name}: {e}")
    note = None if removed else ("no D3DMetal/DXMT cache entries in the bottle; DXMT's default cache is the system Metal cache, "
                                 "which is not touched")
    return {"ok": ok, "changed": changed, "removed": removed, "note": note}


def record_blocked(appid, pre, versions):
    out = LAB / str(appid)
    out.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    result = {"appid": appid, "when": stamp, "stage": "blocked", "wine_started": False, "launched": False,
              "failure_classes": ["blocked-ac"], "preflight": pre, "versions": versions,
              "note": "anti-cheat marker found by static PE scan before launch; nothing started, modified or bypassed"}
    (out / f"result-{stamp}.json").write_text(json.dumps(result, indent=1))
    s = load()
    s["games"].setdefault(str(appid), {})["last_result"] = str(out / f"result-{stamp}.json")
    save(s)
    print(json.dumps(result, indent=1))
    return result


def record_not_installed(appid, pre, versions, steam=None):
    """No .exe/.dll under the install dir: Steam marked an empty folder 'Fully Installed' (0 mounted depots). Never launch;
    for the lab's own game mark the manifest 'update required' and hand it back to the download monitor."""
    s = load()
    g = s["games"].setdefault(str(appid), {})
    out = {"appid": appid, "when": datetime.now().strftime("%Y%m%d-%H%M%S"), "failure_classes": ["not-installed"],
           "stage": "not-installed", "preflight": pre, "versions": versions, "steam": steam or {}, "wine_started": False}
    p = APPS / f"appmanifest_{appid}.acf"
    if g.get("installed_by_lab") and p.exists() and not wine_running() and steam_quit():
        p.write_text(re.sub(r'("StateFlags"\t+)"\d+"', r'\1"1026"', p.read_text()))
        steam_start()
        g.update(status="downloading", started=datetime.now().isoformat())
        out["redownload"] = True
    save(s)
    (LAB / str(appid)).mkdir(parents=True, exist_ok=True)
    (LAB / str(appid) / f"result-{out['when']}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


def free_local_model(log=None):
    """user, 2026-11-08: the local model must be completely stopped while a game runs (GPU memory/bandwidth, fair
    fps). Unload every loaded Ollama model; returns the names that were unloaded."""
    out = []
    try:
        ps = json.load(urllib.request.urlopen("http://127.0.0.1:11434/api/ps", timeout=5)).get("models", [])
    except Exception:
        return out
    for m in ps:
        try:
            req = urllib.request.Request("http://127.0.0.1:11434/api/generate", method="POST",
                                         data=json.dumps({"model": m["name"], "keep_alive": 0}).encode(),
                                         headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=30).read()
            out.append(m["name"])
        except Exception:
            pass
    if out and log:
        with open(LAB / "local-model-unloads.log", "a") as f:
            f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {log}: unloaded {out}\n")
    return out


def pause_local_ai(appid):
    """user, 2026-11-08 ('is that the best possible'): during a game run the local AI is fully OFF: unload the model,
    quit Ollama (so nothing can reload it), stop the CPU llama-server (6 threads would compete with Rosetta/FEX).
    The marker holds this run's pid; resume_local_ai() runs at exit, and local-worker resumes if this pid died."""
    import atexit
    free_local_model(f"before game run {appid}")
    sh("osascript", "-e", 'quit app "Ollama"', check=False)
    sh("pkill", "-f", r"^/Applications/Ollama\.app/Contents/", check=False)  # the app restarts its server: stop both (anchored: never a prompt that names it)
    sh("launchctl", "bootout", f"gui/{os.getuid()}/local.claude-llama-cpu", check=False)
    (LAB / ".local-ai-paused").write_text(str(os.getpid()))
    # wait until they are really gone (bootout/quit only ask): the 02:30 run-env snapshot on 2026-11-10 still showed the
    # dying llama-server at 49% CPU / 5.7 GB. Whatever is left after 15 s is killed, and the log says so.
    # anchored to the executables: an unanchored "llama-server" also matched claude -p runs whose PROMPT mentions it
    pat = r"^(/opt/homebrew/bin/llama-server|/Applications/Ollama\.app/Contents/)"
    for _ in range(15):
        if sh("pgrep", "-f", pat).returncode != 0:
            break
        time.sleep(1)
    left = sh("pgrep", "-f", pat).stdout.split()
    if left:
        sh("pkill", "-9", "-f", pat)
    with open(LAB / "local-model-unloads.log", "a") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} game run {appid}: Ollama quit, llama-cpu stopped"
                f"{' (killed -9: ' + ','.join(left) + ')' if left else ''}\n")
    atexit.register(resume_local_ai)
    import signal
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(143))  # so a stopped run still resumes the local AI
    # what else uses the Mac at launch (user, 2026-11-08: "a huge oversight"): saved next to the run so every result
    # shows its competition; the supervisor flags anything heavy that is ours
    try:
        snap = sh("ps", "-axo", "pcpu,rss,comm", "-r").stdout.splitlines()[:12]
        (LAB / str(appid) / f"run-env-{datetime.now():%Y%m%d-%H%M%S}.txt").write_text("\n".join(snap) + "\n")
    except Exception:
        pass


def resume_local_ai():
    m = LAB / ".local-ai-paused"
    if not m.exists():
        return
    try:
        if int(m.read_text().strip()) != os.getpid():
            return  # another game run owns the pause now: leave the local AI off
    except ValueError:
        pass
    m.unlink(missing_ok=True)
    if (Path.home() / "claude-queue/PAUSE-LOCAL").exists():
        return  # the user paused the local model: a game run ending must not restart it
    sh("open", "-g", "-a", "Ollama", check=False)
    pl = os.path.expanduser("~/Library/LaunchAgents/local.claude-llama-cpu.plist")
    if os.path.exists(pl):
        sh("launchctl", "bootstrap", f"gui/{os.getuid()}", pl, check=False)
    with open(LAB / "local-model-unloads.log", "a") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} game run over: local AI resumed\n")


def refuse_system_lane(what="run"):
    """Runner parallel lanes (2026-11-09): only lane G may launch a game (one GPU, fps measured alone). The runner sets
    RUNNER_LANE for every claude -p child; unset (user, local worker) stays allowed. Must be the FIRST thing a launch does."""
    lane = os.environ.get("RUNNER_LANE", "")
    if lane.startswith("S"):
        print(f"REFUSED: game {what} from system lane {lane}. Only game lane G may launch games; queue a "
              f"~/claude-queue/tasks/<date>-lab-<appid>.md task (or a sweep matrix) instead.", file=sys.stderr)
        sys.exit(3)


def refuse_user_game(appid, what="run"):
    """Hard limit (RULES: never touch the user's own games, e.g. Enshrouded): 2026-11-17 a discovery run queued a task to
    launch Enshrouded for a GPU capture and nothing in code would have stopped it. List: tools/cursorfix.py USER_GAMES."""
    USER_GAMES = set(re.findall(r'"(\d+)"', re.search(r"^USER_GAMES = \{(.*?)\}", Path(__file__).with_name(
        "cursorfix.py").read_text(), re.M).group(1)))  # parsed, not imported: cursorfix.py runs main() on import
    if str(appid) in USER_GAMES | {"228980"}:
        sys.exit(f"refusing {what} {appid}: the user's own game (never launched, configured or uninstalled by the lab)")


def run(appid, seconds=300):
    refuse_system_lane("run")
    refuse_user_game(appid, "run")
    # NotProton overlay first (user 2026-11-06): re-apply every lab change after an update, before any launch
    ov = subprocess.run([sys.executable, str(Path(__file__).with_name("notproton-overlay.py")), "--apply"],
                        capture_output=True, text=True, timeout=900)
    if ov.returncode:
        print("overlay: still broken after --apply:\n" + ov.stdout + ov.stderr, file=sys.stderr)
    # static checks first: a blocked game never gets Steam, compat or launch-option changes
    pre, versions = preflight(appid), runner_versions()
    if pre["verdict"] == "blocked-ac":
        return record_blocked(appid, pre, versions)
    busy = steam_elsewhere_recent()
    if busy:
        sys.exit(f"not launching: the user's Steam account is in-game on another computer ({busy.get('other_game')}, seen "
                 f"{busy.get('when')}); pressing Continue would kick them. Retry after {ELSEWHERE_BACKOFF_S // 60} min.")
    steam = steam_ensure()
    if steam.get("restarted"):
        print(f"steam: restarted without NotProton injection -> {steam}", file=sys.stderr)
    if pre["verdict"] == "not-installed":
        return record_not_installed(appid, pre, versions, steam)
    pause_local_ai(appid)
    reset = shader_cache_reset(appid, versions)
    if not reset["ok"]:
        sys.exit(f"shader cache reset incomplete, not launching: {reset}")
    for f in (LAB / str(appid) / "live-clicks").glob("*.click"):
        f.unlink(missing_ok=True)  # stale requests from an earlier run would click at the wrong screen
    s = load()
    s["games"].setdefault(str(appid), {})["versions"] = versions
    save(s)
    PRE_EXTRA[str(appid)] = {"preflight": pre, "versions": versions, "shader_cache_reset": reset}
    if is_unity(appid) and unity_windowed(appid) and not wine_running():
        # Unity default: an earlier fullscreen run crashed or black-screened, so launch windowed (Steam must be quit to write)
        steam_quit()
        ch = set_launch_args(appid, UNITY_WINDOWED_ARG)
        steam_start()
        print(f"unity: windowed default {UNITY_WINDOWED_ARG!r} in LaunchOptions -> {ch}", file=sys.stderr)
    # free the local model's memory (~21 GB + KV) for the game; free-model tools use the cloud while Wine runs
    # (2026-11-08: the old `ollama stop` CLI call here RELAUNCHED the Ollama app after pause_local_ai() quit it, and the
    # model reloaded mid-run. pause_local_ai() above does all of it now; never call the ollama CLI during a run.)
    replaced = replace_dx12_prefix(appid, pre)
    if replaced:
        print(f"compat: aa64 prefix on a DX12 game moved to {replaced}", file=sys.stderr)
    mapping = ensure_compat(appid)
    if mapping.get("changed"):
        print(f"compat: Steam mapping fixed -> {mapping}", file=sys.stderr)
        time.sleep(30)
    compat = compat_apply(appid, pre=pre)
    saves = backup_user_saves(appid)
    if saves:
        print(f"saves: user's cloud saves backed up to {saves}", file=sys.stderr)
    result = run_once(appid, seconds, compat)
    if mapping.get("changed"):
        result["compat_mapping_fixed"] = mapping
    if result.get("failure_classes") == ["no-launch"] and not wine_running():
        print("no-launch: retrying once", file=sys.stderr)
        r2 = run_once(appid, seconds, compat)
        r2["retry_of"] = result.get("when")
        (LAB / appid / f"result-{r2['when']}.json").write_text(json.dumps(r2, indent=1))
        result = r2
    if "d3d11-device" in result.get("failure_classes", []) and looks_failed(result) and not wine_running():
        steam_quit()
        ch = set_launch_option(appid, DXMT_OPT)
        steam_start()
        if ch:
            r2 = run_once(appid, seconds, compat)
            r2["backend_retry"] = {"backend": "dxmt", "launch_option_files": ch, "first_result": result.get("when")}
            if not looks_failed(r2) and "d3d11-device" not in r2.get("failure_classes", []):
                s = load()
                s["games"].setdefault(appid, {})["backend"] = "dxmt"
                save(s)
            (LAB / appid / f"result-{r2['when']}.json").write_text(json.dumps(r2, indent=1))
            print(json.dumps(r2, indent=1))
            return
    todo = [c for c in result.get("failure_classes", []) if REMEDIATIONS.get(c, {}).get("auto")]
    if todo and looks_failed(result):
        rem = remediate(appid, todo)
        if rem and rem[0].get("ok"):
            r2 = run_once(appid, seconds, compat)
            r2["remediation"] = {"classes": todo, "applied": rem, "first_result": result.get("when")}
            (LAB / appid / f"result-{r2['when']}.json").write_text(json.dumps(r2, indent=1))
            print(json.dumps(r2, indent=1))
            return
        result["remediation"] = {"classes": todo, "applied": rem, "retried": False}
        (LAB / appid / f"result-{result['when']}.json").write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


def run_once(appid, seconds=300, compat=None):
    if wine_running():
        sys.exit("Wine already running; not launching")
    if manifest(appid) and int(manifest(appid).get("StateFlags", 0) or 0) != 4:
        print(f"warning: {appid} appmanifest StateFlags != 4 (not fully installed/updated); launch will likely not start", file=sys.stderr)
    out = LAB / appid
    out.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    # Coexistence: the guard runs for every launch (harmless when nobody is at the Mac). Without it a user at the Mac
    # would get the game window and focus, so the run is refused unless the user is away.
    idle0, front0 = idle_seconds(), front_app()
    # The Steam restart below makes Steam take focus for ~45 s: when the guard was already on, a DD2 launch lost focus
    # to Steam 5 times, up to 1130 ms (lab/coexist/guard.log, 2026-11-09 22:42). So restart Steam BEFORE the guard,
    # and only when the user is away (the same rule the guard refusal below enforces).
    steam_restarted = False
    if (LAB / "AWAY").exists() or idle0 >= 20 * 60:
        restart_steam_for_env(appid)
        steam_restarted = True
        idle0, front0 = idle_seconds(), front_app()
    guarded = guard_start(appid)
    if not guarded:
        GUARD_ON.unlink(missing_ok=True)
        if idle0 < 20 * 60 and not (LAB / "AWAY").exists():
            sys.exit("coexistence guard did not start and the user is active; not launching")
    try:
        return _run_once(appid, seconds, out, stamp, guarded, idle0, front0, compat, steam_restarted)
    finally:
        if guarded:
            GUARD_ON.unlink(missing_ok=True)


def launch_env_tokens(appid):
    """lab/<appid>/launch-env: per-game KEY=VALUE env tokens (one per line, # comments) the lab puts in the app's Steam
    LaunchOptions, e.g. God of War Ragnarok SteamDeck=1 (umu-protonfixes gamefixes-steam/2322010.py: avoids the PlayStation
    PC SDK install error). Applied while Steam is quit in restart_steam_for_env(appid)."""
    f = LAB / str(appid) / "launch-env"
    if not appid or not f.exists():
        return []
    return [t for t in (l.split("#")[0].strip() for l in f.read_text().splitlines())
            if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=\S+", t)]


def restart_steam_for_env(appid=None):
    # Games inherit env from Steam, so the vars must be in launchd's env BEFORE Steam starts: restart Steam.
    for k, v in HUD_ENV:
        sh("launchctl", "setenv", k, v)
    toks = launch_env_tokens(appid)
    running = sh("pgrep", "-x", "steam_osx").returncode == 0
    if running or toks:
        if running:
            steam_quit()
        for t in toks:  # Steam is quit: localconfig edits survive (it rewrites the file on exit)
            try:
                set_launch_option(appid, t)
            except OSError as e:
                print(f"launch-env {t}: {e}", file=sys.stderr)
        steam_start()
        time.sleep(45)


def _run_once(appid, seconds, out, stamp, guarded, idle0, front0, compat=None, steam_restarted=False):
    wins_seen = 0
    idle_min = idle0
    if not steam_restarted:
        restart_steam_for_env(appid)
    (LAUNCHERS / appid / "notproton-wine.log").unlink(missing_ok=True)
    t0 = time.time()
    url = launch_url(appid)  # steam://launch/<id>/<type> skips the launch-option chooser
    sh("open", "-g", url)  # -g: Steam stays in the background
    crashed_at, shots, saw_wine = None, 0, False
    mst_p, mst_trace = None, None
    auto_clicks, wine_since = [], None
    chooser_seen, chooser_clicks, chooser_last = False, [], 0.0
    eula_seen, eula_tries, eula_last = False, [], 0.0
    ingame = []
    last_shot, menu_clicks, menu_log = None, [], []
    elsewhere = False
    while time.time() - t0 < seconds:
        time.sleep(15)
        idle_min = min(idle_min, idle_seconds())
        if wine_running():
            saw_wine = True
            wine_since = wine_since or time.time()
            if len(auto_clicks) < AUTO_CLICK_MAX and time.time() - wine_since > 30 * (len(auto_clicks) + 1):
                wl0 = LAUNCHERS / appid / "notproton-wine.log"
                h0 = parse_hud(wl0.read_text(errors="ignore")) if wl0.exists() else {}
                if h0.get("fps_samples", 0) == 0:
                    c = auto_click_launcher()
                    if c:
                        auto_clicks.append(c)
            if mst_p is None and time.time() - t0 > 90:
                mst_p, mst_trace = mst_attach(out, stamp, appid)
        elif saw_wine and not launcher_running(appid):
            crashed_at = round(time.time() - t0)
            break
        elif (waiting := steam_waiting(appid, t0)) == "ShowEula":
            # Steam's pre-launch EULA (KCD2, God of War Ragnarok): standing permission 2026-11-04 -> OCR + press Accept
            eula_seen = True
            if len(eula_tries) < 3 and time.time() - eula_last > 45:
                eula_last = time.time()
                if user_present():
                    eula_tries.append("deferred: user at the Mac")
                else:
                    eula_tries.append(claim_dialog_step(appid, manifest(appid).get("name", appid), out / f"eula-{stamp}.png",
                                      "Steam pre-launch EULA; Accept clicked by game-lab run") or "no Accept button found")
        elif waiting == "ShowLaunchOption":
            chooser_seen = True
            chooser_to_lab_screen(appid)  # off the user's display at once; clicking waits for the 45 s spacing
            if len(chooser_clicks) < 2 and time.time() - chooser_last > 45:
                chooser_last = time.time()
                c = click_chooser(appid)
                if c:
                    chooser_clicks.append(c)
        ingame_click_step(appid, t0, ingame)
        live_click_step(appid, t0, ingame)
        ingame_key_step(appid, t0, ingame)
        if guarded:
            wins_seen = max(wins_seen, len(guard_state().get("lab_window_ids") or []))
        if shots == 0 or int(time.time() - t0) % 60 < 15:
            p = out / f"shot-{stamp}-{shots:02d}.png"
            if shot(p):
                shots += 1
                last_shot = p
                if not wine_running():
                    txt = "\n".join(x[-1] for x in ocr_lines(p)[0])
                    if steam_elsewhere_text(txt):
                        mark_steam_elsewhere(txt)
                        elsewhere = True
                        steam_quit()   # dismisses the dialog without pressing Continue
                        break
                if wine_running() and not user_present():
                    m = queue_menu_advance(appid, p, menu_clicks)
                    if m:
                        menu_log.append(m)
    if mst_p:
        try:
            mst_p.wait(timeout=90)
        except subprocess.TimeoutExpired:
            mst_p.terminate()
    # stop the game
    stop_game(appid)
    coexist = guard_stop() if guarded else {"guard": "off"}
    for k, _ in HUD_ENV:
        sh("launchctl", "unsetenv", k)
    logs = {}
    for src in (LAUNCHERS / appid / "notproton-wine.log", APPS / "compatdata" / appid / "notproton-run.log"):
        if src.exists():
            dst = out / f"{src.stem}-{stamp}.log"
            shutil.copy(src, dst)
            logs[src.name] = str(dst)
    wl = LAUNCHERS / appid / "notproton-wine.log"
    hud = parse_hud(wl.read_text(errors="ignore")) if wl.exists() else parse_hud("")
    if hud["fps_samples"] == 0 and mst_trace and mst_trace.exists():
        hud = {**hud, **mst_stats(mst_trace)}
    result = {"appid": appid, "when": stamp, "seconds_requested": seconds, "wine_started": saw_wine,
              "exited_early_at_s": crashed_at, "screenshots": shots, "logs": logs,
              **hud,
              "failure_classes": _classify(logs),
              **PRE_EXTRA.get(str(appid), {})}
    if elsewhere:
        result["failure_classes"] = result["failure_classes"] + ["steam-in-use-elsewhere"]
        result["steam_in_use_elsewhere"] = steam_elsewhere_recent()
    menu = menu_evidence(ocr_lines(last_shot)[0]) if last_shot else {"labels": [], "advance": None, "loading": []}
    result["menu_labels"] = menu["labels"]
    result["stage"] = stage_of(result, saw_wine, bool(menu["labels"]), bool(menu.get("loading")))
    coexist.update({"user_idle_s_at_start": round(idle0), "user_idle_s_min": round(idle_min), "front_at_start": front0,
                    "front_at_end": front_app()})
    coexist.pop("lab_window_ids", None)
    # Frames without a tracked game window: the screenshots show the empty Lab Screen, not the game (Underworlds' 52 fps
    # on 2026-11-03 was its Online/Offline dialog on the user's main display). Measured, but not visually verified.
    result["game_windows_seen"] = wins_seen if guarded else None
    if guarded and not wins_seen and result.get("fps_samples"):
        result["window_note"] = "frames presented but the guard tracked no game window; screenshots do not show the game"
    result["coexist"] = coexist
    if auto_clicks:
        result["auto_click"] = auto_clicks
    if menu_log:
        result["menu_advance"] = menu_log
    if ingame:
        result["ingame_clicks"] = ingame
    if INGAME_DEFER:
        result["ingame_deferred"] = dict(INGAME_DEFER)
    result["launch_url"] = url
    result["compat_source"] = compat or {"source": None}
    if eula_seen:
        result["steam_eula"] = eula_tries or "seen"
    if chooser_seen:
        result["launch_option_chooser"] = chooser_clicks or "seen; no lab/<appid>/chooser-rel saved"
    if result["stage"] == "menu":
        result["stage_note"] = "last screenshot is a menu (OCR: " + ", ".join(menu["labels"]) + "); fps was measured on the menu, not gameplay"
    elif result["stage"] == "loading":
        result["stage_note"] = "last screenshot is a loading/shader-compile screen (OCR: " + ", ".join(menu["loading"]) + "); fps is not gameplay"
    elif result["stage"] != "gameplay":
        result["stage_note"] = "no presented frames; check the screenshots for a launcher/settings dialog that needs Play (not measured)"
    if not saw_wine:
        result["failure_classes"] = sorted(set(result["failure_classes"]) | {"no-launch"})
        tail = launch_tail(appid)
        (out / f"launch-tail-{stamp}.log").write_text(tail)
        result["log_tail"] = tail.splitlines()[-40:]
        result["no_launch_cause"] = "launch-option-dialog" if chooser_seen else ("eula" if eula_seen else nolaunch_cause(appid, tail))
    # Unity default (see UNITY_WINDOWED_ARG): a fullscreen first run that crashed or black-screened -> windowed next time
    unity_fail = is_unity(appid) and not unity_windowed(appid) \
        and (crashed_at is not None or (saw_wine and not result.get("fps_samples")))
    if unity_fail:
        result["engine_default"] = {"engine": "unity", "arg": UNITY_WINDOWED_ARG, "applies_from": "next run",
                                    "reason": "crashed" if crashed_at is not None else "black screen (no presented frames)"}
    (out / f"result-{stamp}.json").write_text(json.dumps(result, indent=1))
    s = load()
    s["games"].setdefault(appid, {})["last_result"] = str(out / f"result-{stamp}.json")
    if unity_fail:
        s["games"][appid]["unity_windowed"] = True
    save(s)
    return result


def uninstall(appid):
    s = load()
    g = s["games"].get(appid, {})
    if not g.get("installed_by_lab"):
        sys.exit("refusing: the lab did not install this game")
    if appid in focus_ids() and "--force" not in sys.argv:
        sys.exit("refusing: this game is pinned in lab/FOCUS (the user's top priority); it stays installed")
    if wine_running():
        sys.exit("Wine running; try later")
    if not steam_quit():
        sys.exit("Steam did not quit")
    m = manifest(appid)
    for p in (APPS / "common" / (m.get("installdir") or "__none__"), APPS / "compatdata" / appid,
              APPS / "shadercache" / appid, APPS / "downloading" / appid, LAUNCHERS / appid):
        if p.exists() and str(p).count(str(appid)) or p.parent.name == "common" and p.exists():
            shutil.rmtree(p, ignore_errors=True)
    (APPS / f"appmanifest_{appid}.acf").unlink(missing_ok=True)
    unset_compat(appid)
    steam_start()
    g["installed_by_lab"] = False
    g["removed"] = datetime.now().isoformat()
    if s.get("active") == appid:
        s["active"] = None
    s["games"][appid] = g
    save(s)
    print(f"removed {appid}; {free_gb():.0f} GB free")


def owned(query):
    """2026-11-20 oversee: discovery queued tasks for games not owned (Arma Reforger, Mafia 2002, RE Requiem), each a
    Claude run + verify that ended in a NEEDS-USER 'confirm you own it'. Answer it from local data instead:
    Steam = appcache/librarycache dirs (the account's library, what candidates() uses) + any account's localconfig;
    Epic/GOG = Heroic's store caches. QUERY is a Steam appid or a name (name -> Steam store search appids).
    Returns (owned: bool, detail: str)."""
    hits, ids, q = [], [], str(query).strip()
    if q.isdigit():
        ids = [q]
    else:
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(
                "https://store.steampowered.com/api/storesearch/?cc=us&l=english&term=" + urllib.parse.quote(q),
                headers={"User-Agent": "Mozilla/5.0"}), timeout=20))
            ids = [str(i["id"]) for i in r.get("items", [])[:5]]
        except Exception as e:
            print("store search failed:", e, file=sys.stderr)
    lib = {p.name for p in (STEAM / "appcache/librarycache").iterdir() if p.name.isdigit()} \
        if (STEAM / "appcache/librarycache").is_dir() else set()
    lc = " ".join(f.read_text(errors="ignore") for f in STEAM.glob("userdata/*/config/localconfig.vdf"))
    for i in ids:
        if i in lib or i in installed_ids():
            hits.append(f"steam {i} in library")
        elif f'"{i}"' in lc:
            hits.append(f"steam {i} mentioned in an account's localconfig")
    hs = Path.home() / "Library/Application Support/heroic/store_cache"
    words = [w for w in re.findall(r"[a-z0-9]+", q.lower()) if len(w) > 1] if not q.isdigit() else []
    for f, key in (("legendary_library.json", "library"), ("gog_library.json", "games")):
        try:
            games = json.loads((hs / f).read_text()).get(key) or []
        except Exception:
            games = []
        for g in games:
            t = str(g.get("title", "")).lower()
            if words and all(w in re.findall(r"[a-z0-9]+", t) for w in words):
                hits.append(f"{f.split('_')[0]}: {g.get('title')}")
    detail = "; ".join(hits) if hits else (f"no match (steam ids checked {ids or '-'}; steam library {len(lib)} apps; "
                                          "Heroic Epic/GOG caches searched)")
    return bool(hits), detail


if __name__ == "__main__":
    a = sys.argv[1:] or ["state"]
    cmd = a[0]
    if cmd == "coexist":
        if a[1:2] == ["check"]:
            d = coexist_selfcheck()
        else:
            ok, why = coexist_ok(refresh=False)
            d = {"ok": ok, "why": why, "guard": guard_state() or "off", "user_present": user_present(), "front": front_app()}
        print(json.dumps(d, indent=1))
        sys.exit(0 if d.get("ok") else 1)
    elif cmd == "preflight":
        print(json.dumps(preflight(a[1]), indent=1))
    elif cmd == "compat":
        print(json.dumps(compat_plan(a[1]), indent=1))
    elif cmd == "steam-start":
        steam_start()
    elif cmd == "steam-check":
        d = {"running": sh("pgrep", "-x", "steam_osx").returncode == 0, "injected": steam_injected(),
             "orphans_killed": steam_orphans_kill()}
        print(json.dumps(d))
        sys.exit(0 if d["injected"] else 1)
    elif cmd == "can-run":
        sys.exit(0 if can_run() else 1)
    elif cmd == "owned":
        _o, _d = owned(" ".join(a[1:]))
        print(("OWNED: " if _o else "NOT OWNED: ") + _d)
        sys.exit(0 if _o else 1)
    elif cmd == "launch-url":
        print(launch_url(a[1]))
    elif cmd == "can-install":
        sys.exit(0 if can_run(need_idle_min=5) else 1)
    elif cmd == "candidates":
        candidates(int(a[1]) if len(a) > 1 else 10, int(os.environ.get("LAB_SCAN", 40)))
    elif cmd == "free-pool":
        os.environ["FREE_POOL_FORCE"] = "1" if "--force" in a else os.environ.get("FREE_POOL_FORCE", "")
        print(json.dumps(free_pool_refresh(int(os.environ.get("LAB_SCAN", 12))), indent=1))
    elif cmd == "claim":
        r = claim_free(a[1])
        print(r)
        sys.exit(0 if r == "ok" else 1)
    elif cmd == "install":
        install(a[1], "--rosetta" in a)
    elif cmd == "resume":
        resume(a[1])
    elif cmd == "progress":
        sys.exit(0 if progress(a[1]) else 1)
    elif cmd == "run":
        # `run -h` once launched a real run with appid "-h" (2026-11-08): only a numeric appid runs
        if len(a) < 2 or not a[1].isdigit() or (len(a) > 2 and not a[2].isdigit()):
            print("usage: game-lab.py run <appid> [seconds]", file=sys.stderr)
            sys.exit(2)
        dd2_lessons_first(a[1])
        run(a[1], int(a[2]) if len(a) > 2 else 300)
    elif cmd == "remediate":
        print(json.dumps(remediate(a[1], a[2:], dry=os.environ.get("LAB_DRY") == "1"), indent=1))
    elif cmd == "ui":
        sys.exit(0 if ui(Path(a[1]).read_text() if Path(a[1]).exists() else a[1]) else 1)
    elif cmd == "click":
        # Real mouse click at screen points (x y); Steam's CEF dialogs ignore System Events "click at".
        # Points = screenshot pixels / 2 on this Retina display. Never while the user is at the Mac.
        if user_present():
            sys.exit("refused: real mouse click while the user is at the Mac (HID idle < 120 s)")
        req = LAB / "shot-req"; req.mkdir(exist_ok=True)
        name = f"c{int(time.time()*1000)}"
        (req / f"{name}.click").write_text(f"{float(a[1]):.0f} {float(a[2]):.0f}\n")
        for _ in range(20):
            time.sleep(0.5)
            if not (req / f"{name}.click").exists():
                break
        sys.exit(0)
    elif cmd == "gclick":
        # Queue a click into the running game's window (window-relative points, 1920x1080 = window pixels) for `run`'s
        # poll loop; waits up to 50 s and prints the outcome. Use during a background `run` to walk menus in one run.
        q = LAB / a[1] / "live-clicks"; q.mkdir(parents=True, exist_ok=True)
        f = q / f"{int(time.time()*1000)}.click"
        f.write_text(f"{float(a[2]):.0f} {float(a[3]):.0f}\n")
        for _ in range(100):  # run polls every 15 s, plus a shot
            time.sleep(0.5)
            d = f.with_suffix(".done")
            if d.exists():
                print(d.read_text()); d.unlink(missing_ok=True)
                if "--shot" in a:  # `--shot FILE`: the next screen, after the game reacts
                    time.sleep(8)
                    shot(a[a.index("--shot") + 1])
                sys.exit(0)
        f.unlink(missing_ok=True)
        sys.exit("gclick: not made in 50 s (no `run` in progress, user at the Mac, or no game window)")
    elif cmd == "gkey":
        # Queue a key press (name from KEYCODES, e.g. e, enter, space) into the running game for `run`'s poll loop; waits up
        # to 50 s and prints the outcome. Same guards as gclick.
        if a[2].lower() not in KEYCODES:
            sys.exit("gkey: unknown key " + a[2] + "; known: " + ", ".join(KEYCODES))
        q = LAB / a[1] / "live-keys"; q.mkdir(parents=True, exist_ok=True)
        f = q / f"{int(time.time()*1000)}.key"
        f.write_text(a[2].lower() + "\n")
        for _ in range(100):
            time.sleep(0.5)
            d = f.with_suffix(".done")
            if d.exists():
                print(d.read_text()); d.unlink(missing_ok=True)
                if "--shot" in a:
                    time.sleep(8)
                    shot(a[a.index("--shot") + 1])
                sys.exit(0)
        f.unlink(missing_ok=True)
        sys.exit("gkey: not pressed in 50 s (no `run` in progress, user at the Mac, or no game window)")
    elif cmd == "stop":
        stop_game(a[1])
        sys.exit(0 if not wine_running() else 1)
    elif cmd == "hud":
        wl = LAUNCHERS / a[1] / "notproton-wine.log"
        h = parse_hud(wl.read_text(errors="ignore")) if wl.exists() else parse_hud("")
        print(json.dumps({**h, "log_mtime": wl.stat().st_mtime if wl.exists() else 0}))
    elif cmd == "shot":
        sys.exit(0 if shot(a[1], full="--full" in a) else 1)
    elif cmd == "uninstall":
        uninstall(a[1])
    else:
        print(json.dumps(load(), indent=1))
