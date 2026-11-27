#!/usr/bin/env python3
"""Set Steam's per-game overlay flag (localconfig.vdf apps/<id> "OverlayAppEnable") for LAB games only.
Usage: steam-overlay.py off|on <appid> [--dry]. Refuses while Steam runs; keeps a .bak-overlay copy.
2026-11-11: Steam's overlay dylib is injected into every Wine process and leaks POSIX semaphores."""
import re, subprocess, sys, shutil, glob, os
FOCUS_OK = None
def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("on", "off"):
        sys.exit(__doc__)
    val = "0" if sys.argv[1] == "off" else "1"
    appid = sys.argv[2]; dry = "--dry" in sys.argv
    if not dry and subprocess.run(["pgrep", "-x", "steam_osx"], capture_output=True).returncode == 0:
        sys.exit("Steam is running; quit it first")
    n = 0
    for f in glob.glob(os.path.expanduser("~/Library/Application Support/Steam/userdata/*/config/localconfig.vdf")):
        s = open(f, encoding="utf-8").read()
        m = re.search(r'(\n(\t+)"%s"\s*\n\t+\{\n)' % appid, s)
        if not m:
            continue
        end = s.index("\n" + m.group(2) + "}", m.end())
        blk = s[m.end():end]
        ind = m.group(2) + "\t"
        if re.search(r'"OverlayAppEnable"', blk):
            blk2 = re.sub(r'("OverlayAppEnable"\s+)"\d"', r'\g<1>"%s"' % val, blk)
        else:
            blk2 = blk + '\n%s"OverlayAppEnable"\t\t"%s"' % (ind, val)
        if blk2 == blk:
            continue
        print(("would set " if dry else "set ") + f"{appid} OverlayAppEnable={val} in {f}")
        if not dry:
            shutil.copy2(f, f + ".bak-overlay")
            open(f, "w", encoding="utf-8").write(s[:m.end()] + blk2 + s[end:])
        n += 1
    print("changed", n)
main()
