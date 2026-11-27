#!/usr/bin/env python3
"""Make NX2Apple-ipad.ipa from NX2Apple-signable.ipa: drop *.mtl4a, keep each game's dm/env.txt without the old DM_PRESENT_LINK=0 workaround."""
import subprocess, sys, zipfile
E = "~/Library/Application Support/NX2Apple/shell/export"
SRC, DST = E + "/NX2Apple.ipa", E + "/NX2Apple-ipad.ipa"
z = zipfile.ZipFile(SRC)
envs = {n: z.read(n).decode() for n in z.namelist() if n.endswith(".framework/dm/env.txt")}
z.close()
subprocess.run([sys.executable, "~/claude-queue/tools/ipa-drop-entries.py", SRC, DST] + [n.split("Frameworks/")[1] for n in envs] + [".mtl4a"], check=True)
# Per-game defaults put into the game's own dm/env.txt (an env file's value is shown in the launcher but kept)
QOS = ["# iPad: game threads get CPU priority by their Switch priority, so the main and render threads keep the fast cores (from the kid-with-sword-remake Ocarina port)",
       "DM_QOS_MAP=1", "DM_QOS_EDGES=45,59"]
EXTRA = {"": QOS,   # every game
         "0400486024DEC000": ["# iPad: keep aiming at 60 instead of dropping to 30 for a while after 3 late frames", "DM_FPS_HOLD=off"]}
o = zipfile.ZipFile(DST, "a", zipfile.ZIP_STORED, allowZip64=True)
for n, t in envs.items():
    zi = zipfile.ZipInfo(n, (2026, 11, 18, 2, 50, 0)); zi.external_attr = 0o100644 << 16; zi.create_system = 3
    # DM_PRESENT_LINK=0 was the old crash workaround; DmStretch (nx2apple-stretch-ipa.py) now handles the crash, so the display link stays on
    o.writestr(zi, "".join(l for l in t.splitlines(True) if "DM_PRESENT_LINK=0" not in l and "no CAMetalDisplayLink" not in l).rstrip("\n") + "\n" + "".join(l + "\n" for tid, ls in EXTRA.items() if tid in n for l in ls if l.split("=")[0] not in t))
o.close()
print("patched", len(envs))
