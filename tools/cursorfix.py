#!/usr/bin/env python3
"""Lab-only cursor fix: prepend libnocursorhide.dylib (tools/cursorfix/nocursorhide.m) to DYLD_INSERT_LIBRARIES in the
NotProton launcher scripts of LAB games, so Wine's forced [NSCursor hide] is dropped while the Wine app is not frontmost.
Idempotent, refuses while a Wine process runs, never touches the user's own games. --check | --apply | --remove"""
import os, subprocess, sys, glob, shutil
H = os.path.expanduser("~")
NP = f"{H}/Library/Application Support/notproton"
DYL = f"{NP}/nocursorhide.dylib"
SRC = os.path.dirname(os.path.abspath(__file__)) + "/cursorfix"
MARK = "# LAB-CURSORFIX"
USER_GAMES = {"1203620", "105600", "322170", "1636390", "2440510", "1270580", "1281930"}  # Enshrouded, Terraria, Geometry Dash, ... (user's own; extend)
LINE = f'[ -f "{DYL}" ] && export DYLD_INSERT_LIBRARIES="{DYL}:$DYLD_INSERT_LIBRARIES" {MARK}\n'

def wine_running():
    return subprocess.run(["pgrep", "-f", r"wineserver(-x86|-arm64)?( |$)|wine(64)?-preloader( |$)"], capture_output=True).returncode == 0

def launchers():
    for p in glob.glob(f"{NP}/launchers/*/*.app/Contents/MacOS/launcher"):
        appid = p.split("/launchers/")[1].split("/")[0]
        if appid not in USER_GAMES and os.path.isdir(f"{H}/claude-queue/lab/{appid}"):
            yield appid, p

def build():
    if os.path.exists(DYL) and os.path.getmtime(DYL) >= os.path.getmtime(f"{SRC}/nocursorhide.m"):
        return
    subprocess.check_call(["clang", "-dynamiclib", "-arch", "x86_64", "-arch", "arm64", "-fobjc-arc", "-framework", "AppKit",
                           "-framework", "CoreGraphics", "-o", DYL, f"{SRC}/nocursorhide.m"])

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
    todo = []
    for appid, p in launchers():
        txt = open(p).read()
        has = MARK in txt
        if mode == "--remove" and has or mode == "--apply" and not has:
            todo.append((appid, p, txt))
        if mode == "--check":
            print(f"{appid}: {'patched' if has else 'NOT patched'}")
    if not todo:
        return 0
    if wine_running():
        print("wine running: skipped", [a for a, *_ in todo]); return 2
    if mode == "--apply":
        build()
    for appid, p, txt in todo:
        shutil.copy(p, p + ".bak-cursorfix") if not os.path.exists(p + ".bak-cursorfix") else None
        if mode == "--apply":
            anchor = '[ -n "$NOTPROTON_GAME_CWD" ]'
            if anchor not in txt: print(appid, "anchor missing"); continue
            txt = txt.replace(anchor, LINE + anchor, 1)
        else:
            txt = "".join(l for l in txt.splitlines(True) if MARK not in l)
        open(p, "w").write(txt); print(appid, mode)
    return 0
sys.exit(main())
