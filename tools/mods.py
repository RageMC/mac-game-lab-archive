#!/usr/bin/env python3
"""Mods on Mac, phase 2: REFramework loader, Vortex flags, nxm handler plan, backup/restore.

Usage:
  mods.py status   [--game-dir DIR]
  mods.py reframework-install --game-dir DIR --dll FILE   (or --zip FILE: extracts dinput8.dll)
  mods.py restore  --game-dir DIR
  mods.py vortex-plan [--wine BIN --prefix DIR [--apply]]
  mods.py launch-env                                       (Steam launch option for dinput8 loaders)

Rules: never write game files or a bottle while a Wine process runs; every write
first backs up the original file (never overwritten) and records sha256 in
<state>/manifest.json. Vortex registry writes need --apply and only touch the lab's own prefix.
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, zipfile

STATE = os.environ.get("MODS_STATE") or os.path.expanduser("~/Library/Application Support/notproton/mods")
MANIFEST = os.path.join(STATE, "manifest.json")
LOADER_NAME = "dinput8.dll"
# Flags from knowledge/mods-on-mac.md (CrossOver/NotProton Vortex blank-window fix)
VORTEX_FLAGS = ["--no-sandbox", "--disable-gpu", "--disable-gpu-compositing", "--in-process-gpu", "--use-angle=swiftshader", "--disable-software-rasterizer"]
NXM_KEY = r"HKLM\Software\Classes\nxm\shell\open\command"


def wine_running():
    """True if any Wine server/preloader process is alive (no game files or bottles may change then)."""
    # match the executable's basename, not the full command line (a prompt or log line can mention "wineserver")
    names = subprocess.run(["ps", "-axo", "comm="], capture_output=True, text=True).stdout.splitlines()
    wine = {"wineserver", "wineserver-x86", "wineserver-arm64", "wine64-preloader", "wine-preloader",
            "wine64", "wine"}
    return any(os.path.basename(n.strip()) in wine for n in names)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest():
    if os.path.exists(MANIFEST):
        with open(MANIFEST) as f:
            return json.load(f)
    return {"entries": []}


def save_manifest(m):
    os.makedirs(STATE, exist_ok=True)
    tmp = MANIFEST + ".tmp"
    with open(tmp, "w") as f:
        json.dump(m, f, indent=2)
    os.replace(tmp, MANIFEST)


def backup_path(game_dir, name):
    return os.path.join(STATE, "backup", os.path.basename(os.path.normpath(game_dir)), name)


def cmd_status(a):
    out = {"wine_running": wine_running(), "manifest_entries": len(load_manifest()["entries"])}
    if a.game_dir:
        dll = os.path.join(a.game_dir, LOADER_NAME)
        out["loader_present"] = os.path.exists(dll)
        out["loader_sha256"] = sha256(dll) if out["loader_present"] else None
        out["backup_exists"] = os.path.exists(backup_path(a.game_dir, LOADER_NAME))
    print(json.dumps(out, indent=2))


def cmd_reframework_install(a):
    if wine_running():
        sys.exit("refused: Wine is running; wait until no game is running")
    if not os.path.isdir(a.game_dir):
        sys.exit(f"no such game dir: {a.game_dir}")
    src = a.dll
    if a.zip:
        # extract only the loader; nothing else from the archive is written
        staging = os.path.join(STATE, "staging")
        os.makedirs(staging, exist_ok=True)
        with zipfile.ZipFile(a.zip) as z:
            names = [n for n in z.namelist() if os.path.basename(n).lower() == LOADER_NAME]
            if len(names) != 1:
                sys.exit(f"expected one {LOADER_NAME} in {a.zip}, found {names}")
            src = os.path.join(staging, LOADER_NAME)
            with z.open(names[0]) as s, open(src, "wb") as d:
                shutil.copyfileobj(s, d)
    if not src or not os.path.isfile(src):
        sys.exit("need --dll FILE or --zip FILE")
    dst = os.path.join(a.game_dir, LOADER_NAME)
    m = load_manifest()
    bak = backup_path(a.game_dir, LOADER_NAME)
    existed = os.path.exists(dst)
    if existed and not os.path.exists(bak):  # keep the first original, never overwrite it
        os.makedirs(os.path.dirname(bak), exist_ok=True)
        shutil.copy2(dst, bak)
    shutil.copy2(src, dst)
    m["entries"] = [e for e in m["entries"] if e["game_dir"] != a.game_dir or e["file"] != LOADER_NAME]
    m["entries"].append({"game_dir": a.game_dir, "file": LOADER_NAME, "existed": existed,
                         "installed_sha256": sha256(dst), "backup": bak if existed else None})
    save_manifest(m)
    print(f"installed {LOADER_NAME} sha256={sha256(dst)} existed_before={existed}")
    print(f'steam launch option: WINEDLLOVERRIDES="{LOADER_NAME}=n,b" %command%')


def cmd_restore(a):
    if wine_running():
        sys.exit("refused: Wine is running; wait until no game is running")
    m = load_manifest()
    mine = [e for e in m["entries"] if e["game_dir"] == a.game_dir]
    if not mine:
        print("nothing recorded for this game dir")
        return
    for e in mine:
        dst = os.path.join(e["game_dir"], e["file"])
        if e["existed"]:
            shutil.copy2(e["backup"], dst)
            print(f"restored original {e['file']}")
        elif os.path.exists(dst):
            os.remove(dst)
            print(f"removed added {e['file']}")
    m["entries"] = [e for e in m["entries"] if e not in mine]
    save_manifest(m)


def vortex_commands(exe):
    cmd = f'"{exe}" {" ".join(VORTEX_FLAGS)} -d "%1"'
    return [
        ["reg", "add", NXM_KEY, "/ve", "/d", cmd, "/f"],
    ]


def cmd_vortex_plan(a):
    exe = a.vortex_exe or r"C:\Program Files\Vortex\Vortex.exe"
    print("flags:", " ".join(VORTEX_FLAGS))
    cmds = vortex_commands(exe)
    for c in cmds:
        print("plan:", " ".join(c))
    if not a.apply:
        print("dry run (add --wine BIN --prefix DIR --apply to write the lab prefix)")
        return
    if not (a.wine and a.prefix):
        sys.exit("--apply needs --wine and --prefix")
    if wine_running():
        sys.exit("refused: Wine is running")
    env = dict(os.environ, WINEPREFIX=a.prefix)
    for c in cmds:
        r = subprocess.run([a.wine] + c, env=env)
        if r.returncode != 0:
            sys.exit(f"reg add failed: {r.returncode}")
    print("nxm registry entry written to", a.prefix)


def cmd_launch_env(_a):
    print(f'WINEDLLOVERRIDES="{LOADER_NAME}=n,b" %command%')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("status"); s.add_argument("--game-dir"); s.set_defaults(f=cmd_status)
    r = sub.add_parser("reframework-install"); r.add_argument("--game-dir", required=True)
    r.add_argument("--dll"); r.add_argument("--zip"); r.set_defaults(f=cmd_reframework_install)
    rs = sub.add_parser("restore"); rs.add_argument("--game-dir", required=True); rs.set_defaults(f=cmd_restore)
    v = sub.add_parser("vortex-plan"); v.add_argument("--vortex-exe"); v.add_argument("--wine")
    v.add_argument("--prefix"); v.add_argument("--apply", action="store_true"); v.set_defaults(f=cmd_vortex_plan)
    le = sub.add_parser("launch-env"); le.set_defaults(f=cmd_launch_env)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
