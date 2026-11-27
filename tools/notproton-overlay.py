#!/usr/bin/env python3
"""NotProton overlay: re-apply every lab change to NotProton / CrossOver runners after an update.
  --check   list drift and problems from the recipe (exit 1 if any)
  --apply   re-apply drifted 'lab' entries (idempotent), then re-check; exit 1 if still broken
Recipe: knowledge/notproton-overlay.json (every lab change goes there, see RULES.md).
owner 'record' and 'user' entries are only detected, never written.
Scheduled by local-worker (every 30 min) and run by game-lab.py before every launch.
Mullion is handled by tools/notproton-mullion.py (called as a handler, not scheduled on its own).
Env overrides for tests: NP_SUPPORT, NP_STEAM_TOOLS, CX_PREVIEW, NP_STATE (passed on to the Mullion handler),
OVERLAY_STATE, OVERLAY_RECIPE, EVERYTHING_BOTTLE (the user's CrossOver Preview "Everything" bottle, scope cxp-everything), CXP_WINE.
OVERLAY_ASSUME_IDLE bypasses the Wine guard for NotProton-only writes.
Scope cxp-everything (user, 2026-11-12): every lab entry must say what happens in the Everything bottle: either its own bottle-level
entry (handlers bottle-env / bottle-reg / bottle-plist, file-based detect, never overwrites a value the user set) or a
"cxp_everything": {"status": "runner-only|skipped|n/a|already-set", "reason": ...} field. --check flags lab entries with neither."""
import json, os, plistlib, re, shutil, subprocess, sys
H = os.path.expanduser("~")
Q = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NP = os.environ.get("NP_SUPPORT", f"{H}/Library/Application Support/notproton")
TOOLS = os.environ.get("NP_STEAM_TOOLS", f"{H}/Library/Application Support/Steam/compatibilitytools.d")
PREV = os.environ.get("CX_PREVIEW", "/Applications/CrossOver Preview.app")
RECIPE = os.environ.get("OVERLAY_RECIPE", f"{Q}/knowledge/notproton-overlay.json")
STATE = os.environ.get("OVERLAY_STATE", f"{Q}/lab/notproton-overlay-state.json")
MULLION = f"{Q}/tools/notproton-mullion.py"
EB = os.environ.get("EVERYTHING_BOTTLE", f"{H}/Library/Application Support/CrossOver/Bottles/Everything")
CXP_WINE = os.environ.get("CXP_WINE", f"{PREV}/Contents/SharedSupport/CrossOver/bin/wine")
# Wine processes: never write into runners while one runs (same pattern as game-lab.py WINE_RE)
WINE_RE = r"(^|/)(wineserver(-arm64|-x86)?|wine(64)?-preloader)( |$)|notproton/runners/[^ ]*/wineserver-x86( |$)"


def wine_running():
    if os.environ.get("OVERLAY_ASSUME_IDLE"):  # NotProton-only apply
        return False
    return subprocess.run(["pgrep", "-f", WINE_RE], capture_output=True).returncode == 0


def plist_ver(app):
    try:
        with open(f"{app}/Contents/Info.plist", "rb") as f:
            p = plistlib.load(f)
        return f'{p.get("CFBundleShortVersionString")}/{p.get("CFBundleVersion")}'
    except Exception:
        return None


def snapshot():
    try:
        npv = json.load(open(f"{NP}/install-build.json")).get("version")
    except Exception:
        npv = None
    return {"notproton": npv, "crossover_preview": plist_ver(PREV)}


def mullion(args):
    r = subprocess.run([sys.executable, MULLION, *args], capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout + r.stderr


def handle_check(e):
    d = e["detect"]
    h = d["handler"]
    if h == "mullion-check":
        rc, out = mullion(["--check"])
        if rc and not any(l.startswith("PROBLEM:") for l in out.splitlines()):
            return [f"{e['id']}: Mullion check failed ({rc}): {out.strip()}"]
        return [f"{e['id']}: {l[8:]}" for l in out.splitlines() if l.startswith("PROBLEM:") and " changed " not in l]
    if h == "file-exists":
        path = d["path"].replace("{mullion}", newest_mullion() or "none")
        p = f"{NP}/{path}"
        return [] if os.path.exists(p) else [f"{e['id']}: missing {path}"]
    if h.startswith("bottle-"):
        return bottle_check(e)
    if h == "tool-present":
        num = newest_fex_build()
        if num is None:
            return [f"{e['id']}: no fex runner found"]
        name = d["name"].replace("{num}", num)
        p = f"{TOOLS}/{name}/compatibilitytool.vdf"
        return [] if os.path.exists(p) else [f"{e['id']}: missing compat tool {name}"]
    return []  # record / version: informational, never a problem by itself


def newest_mullion():
    """Name of the newest crossover-27.0.0.<n>-mullion runner, or None."""
    try:
        names = [n for n in os.listdir(f"{NP}/runners") if re.match(r"crossover-[\d.]+-mullion$", n)]
    except FileNotFoundError:
        return None
    return max(names, key=lambda n: tuple(int(x) for x in n.split("-")[1].split("."))) if names else None


def newest_fex_build():
    """Build number (last field) of the newest crossover-27.0.0.<n>-fex runner, or None."""
    try:
        names = [n for n in os.listdir(f"{NP}/runners") if re.match(r"crossover-[\d.]+-fex$", n)]
    except FileNotFoundError:
        return None
    if not names:
        return None
    newest = max(names, key=lambda n: tuple(int(x) for x in n.split("-")[1].split(".")))
    return newest.split("-")[1].split(".")[-1]


def handle_apply(e):
    if e.get("apply") is None:
        return []
    if e["apply"]["handler"].startswith("bottle-"):
        return bottle_apply(e)
    if e["apply"]["handler"] == "mullion-apply":
        log = restore_dxmt()
        rc, out = mullion(["--apply"])
        log += [l for l in out.splitlines() if l.startswith("apply:")]
        return log
    return []


def restore_dxmt():
    """Copy lib/dxmt (carries the archive-off build) from the previous Mullion runner into the newest one when it is missing.
    notproton-mullion.py only copies dxmt when it builds a runner; a same-version runner that lost it stayed broken."""
    cur = newest_mullion()
    if not cur:
        return []
    dst = f"{NP}/runners/{cur}/CrossOver/lib/dxmt"
    if os.path.isdir(f"{dst}/x86_64-windows"):  # the archive-off build lives in x86_64-windows
        return []
    older = sorted(
        (n for n in os.listdir(f"{NP}/runners")
         if re.fullmatch(r"crossover-[\d.]+-mullion(?:\.old-\d{8}(?:\.\d+)?)?", n) and n != cur
         and os.path.isdir(f"{NP}/runners/{n}/CrossOver/lib/dxmt/x86_64-windows")),
        key=lambda n: (tuple(int(x) for x in n.split("-")[1].split(".")), ".old-" not in n, n))
    if not older:
        return [f"restore: no older Mullion runner to copy dxmt from into {cur}"]
    shutil.copytree(f"{NP}/runners/{older[-1]}/CrossOver/lib/dxmt", dst, symlinks=True, dirs_exist_ok=True)
    return [f"apply: restored lib/dxmt in {cur} from {older[-1]}"]


# ---- scope cxp-everything: the user's CrossOver Preview "Everything" bottle (file-based detect, no Wine spawned) ----
def _conf_env(conf):
    """[EnvironmentVariables] of cxbottle.conf as {key: value}."""
    out, sec = {}, None
    for l in open(conf, errors="replace"):
        m = re.match(r"\[(\w+)\]", l)
        if m:
            sec = m.group(1)
        elif sec == "EnvironmentVariables":
            m = re.match(r'"([^"]+)"\s*=\s*"(.*)"\s*$', l)
            if m:
                out[m.group(1)] = m.group(2)
    return out


def _reg_value(regfile, section, name="@"):
    """Raw (still escaped) value of name in [section] of a Wine .reg file, or None."""
    want = "[" + section.replace("\\", "\\\\") + "]"
    on = False
    for l in open(regfile, errors="replace"):
        if l.startswith("["):
            on = l.startswith(want)
        elif on and l.startswith(f'{name}="' if name == "@" else f'"{name}"="'):
            return l.split("=", 1)[1].strip()[1:-1]
    return None


def _plist_has_scheme(app, scheme):
    try:
        with open(f"{app}/Contents/Info.plist", "rb") as f:
            p = plistlib.load(f)
    except Exception:
        return None
    return any(scheme in t.get("CFBundleURLSchemes", []) for t in p.get("CFBundleURLTypes", []))


def bottle_check(e):
    d = e["detect"]
    if not os.path.isdir(EB):
        return []  # no Everything bottle on this machine (tests, other Macs)
    h = d["handler"]
    if h == "bottle-env":
        cur = _conf_env(f"{EB}/cxbottle.conf").get(d["key"])
        if cur is None:
            return [f"{e['id']}: {d['key']} missing in Everything cxbottle.conf"]
        if cur != d["value"]:
            print(f"NOTE: {e['id']}: user value {d['key']}={cur!r} kept (lab wants {d['value']!r})")
        return []
    if h == "bottle-reg":
        cur = _reg_value(f"{EB}/user.reg", d["section"], d.get("name", "@"))
        if cur is None or any(t not in cur for t in d["contains"]):
            return [f"{e['id']}: Everything user.reg [{d['section']}] lacks {d['contains']}"]
        return []
    if h == "bottle-plist":
        app = os.environ.get("EVERYTHING_VORTEX_APP") or os.path.expanduser(d["app"])
        if not os.path.isdir(app):
            return []
        return [] if _plist_has_scheme(app, d["scheme"]) else [f"{e['id']}: {app} has no {d['scheme']}:// URL type"]
    return []


def bottle_apply(e):
    a, d = e["apply"], e["detect"]
    if not os.path.isdir(EB) or bottle_check(e) == []:
        return []
    h = a["handler"]
    stamp = subprocess.run(["date", "+%Y%m%d-%H%M%S"], capture_output=True, text=True).stdout.strip()
    if h == "bottle-env":
        conf = f"{EB}/cxbottle.conf"
        shutil.copy2(conf, f"{conf}.lab-bak-{stamp}")
        lines, out, sec, done = open(conf).read().split("\n"), [], None, False
        for i, l in enumerate(lines):
            m = re.match(r"\[(\w+)\]", l)
            if m:
                if sec == "EnvironmentVariables" and not done:
                    out.append(f'"{a["key"]}" = "{a["value"]}"'); done = True
                sec = m.group(1)
            out.append(l)
        if not done:  # [EnvironmentVariables] is the last section: insert after its last key line
            idx = max(i for i, l in enumerate(out) if re.match(r'"[^"]+"\s*=', l))
            out.insert(idx + 1, f'"{a["key"]}" = "{a["value"]}"')
        open(conf, "w").write("\n".join(out))
        return [f"apply: {e['id']}: set {a['key']} in Everything cxbottle.conf (backup cxbottle.conf.lab-bak-{stamp})"]
    if h == "bottle-reg":
        # registry through Preview's own wine, never by text-editing user.reg
        shutil.copy2(f"{EB}/user.reg", f"{EB}/user.reg.lab-bak-{stamp}")
        r = subprocess.run([CXP_WINE, "--bottle", os.path.basename(EB), "reg", "add", "HKCU\\" + d["section"],
                            "/ve" if d.get("name", "@") == "@" else "/v", *( [] if d.get("name", "@") == "@" else [d["name"]]),
                            "/d", a["data"], "/f"], capture_output=True, text=True, timeout=180)
        return [f"apply: {e['id']}: reg add rc={r.returncode} {r.stderr.strip()[:200]}"]
    if h == "bottle-plist":
        app = os.environ.get("EVERYTHING_VORTEX_APP") or os.path.expanduser(d["app"])
        pl = f"{app}/Contents/Info.plist"
        shutil.copy2(pl, f"{pl}.lab-bak-{stamp}")
        with open(pl, "rb") as f:
            p = plistlib.load(f)
        p.setdefault("CFBundleURLTypes", []).append({"CFBundleURLName": d["scheme"], "CFBundleURLSchemes": [d["scheme"]]})
        with open(pl, "wb") as f:
            plistlib.dump(p, f)
        if not os.environ.get("EVERYTHING_VORTEX_APP"):  # tests use a scratch app: do not register it
            subprocess.run(["/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister", "-f", app])
        return [f"apply: {e['id']}: added {d['scheme']}:// URL type to {app} (backup Info.plist.lab-bak-{stamp})"]
    return []


def coverage_problems(entries):
    """Every lab entry needs an Everything decision (own cxp-everything scope, or a cxp_everything status + reason)."""
    out = []
    for e in entries:
        if e["owner"] != "lab" or "cxp-everything" in e.get("scope", []):
            continue
        c = e.get("cxp_everything")
        if not (isinstance(c, dict) and c.get("status") and c.get("reason")):
            out.append(f"{e['id']}: no Everything-bottle decision (add scope cxp-everything entries or a cxp_everything status+reason)")
    return out


def state_changes(old, new):
    return [f"{k} changed {old[k]} -> {new[k]}" for k in new if old.get(k) not in (None, new[k])]


def load_recipe():
    return json.load(open(RECIPE))["entries"]


def check():
    probs = []
    for e in load_recipe():
        if e["owner"] == "lab":
            probs += handle_check(e)
    probs += coverage_problems(load_recipe())
    snap = snapshot()
    old = json.load(open(STATE)) if os.path.exists(STATE) else {}
    changes = state_changes(old, snap) if old else []
    return probs, changes, snap


def apply():
    if wine_running():
        return ["refused: Wine is running (apply later)"]
    log, done = [], set()
    for e in load_recipe():
        if os.environ.get("OVERLAY_ASSUME_IDLE") and e.get("scope") != ["notproton"]:
            continue
        key = (e["apply"]["handler"], e["id"]) if e.get("apply") and e["apply"]["handler"].startswith("bottle-") else (e.get("apply") or {}).get("handler")
        if e["owner"] == "lab" and e.get("apply") and key not in done:
            done.add(key)  # several entries share one handler: run it once
            log += handle_apply(e)
    return log


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--apply" in a:
        for l in apply():
            print(l)
    probs, changes, snap = check()
    if "--apply" in a and not probs:
        os.makedirs(os.path.dirname(STATE), exist_ok=True)
        json.dump(snap, open(STATE, "w"))
        changes = []
    for c in changes:
        print(f"PROBLEM: {c} (update seen; --apply re-applies)")
    for p in probs:
        print(f"PROBLEM: {p}")
    if not probs and not changes:
        print("ok", json.dumps(snap))
    sys.exit(1 if probs or changes else 0)
