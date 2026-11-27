#!/usr/bin/env python3
"""Add Picture "Stretch" to NX2Apple-ipad.ipa without rebuilding the games (run after nx2apple-ipad-ipa.py).
- Frameworks/DmStretch.framework (tools/dmstretch/DmStretch.m): scales each game's picture view to cover the landscape screen when DM_PICTURE_FIT=stretch
- DmShell gets an LC_LOAD_DYLIB for it (the on-device signer re-signs everything)
- each game's dm/launcher.json gets the option, so the launcher and the in-game menu offer Fit / Fill / Stretch"""
import json, os, plistlib, struct, subprocess, sys, tempfile, zipfile

E = os.path.expanduser("~/Library/Application Support/NX2Apple/shell/export")
IPA = E + "/NX2Apple-ipad.ipa"
LIB = os.path.expanduser("~/claude-queue/tools/dmstretch/DmStretch")
APP = "Payload/DmShell.app/"
DYLIB = b"@rpath/DmStretch.framework/DmStretch"


def add_load(macho):
    magic, cpu, sub, ft, ncmds, size, flags, res = struct.unpack_from("<IiiIIIII", macho, 0)
    assert magic == 0xFEEDFACF, "not a thin arm64 Mach-O"
    if DYLIB in macho[32:32 + size]:
        return macho
    first = None
    o = 32
    for _ in range(ncmds):
        cmd, cs = struct.unpack_from("<II", macho, o)
        if cmd == 0x19:  # LC_SEGMENT_64: lowest section file offset
            nsect = struct.unpack_from("<I", macho, o + 64)[0]
            for i in range(nsect):
                off = struct.unpack_from("<I", macho, o + 72 + i * 80 + 48)[0]
                if off and (first is None or off < first):
                    first = off
        o += cs
    name = DYLIB + b"\0"
    name += b"\0" * (-(24 + len(name)) % 8)
    lc = struct.pack("<IIIIII", 0xC, 24 + len(name), 24, 2, 0x10000, 0x10000) + name
    end = 32 + size
    assert first and end + len(lc) <= first and macho[end:end + len(lc)].strip(b"\0") == b"", "no room for the load command"
    out = bytearray(macho)
    out[end:end + len(lc)] = lc
    struct.pack_into("<II", out, 16, ncmds + 1, size + len(lc))
    return bytes(out)


def add_option(text):
    d = json.loads(text)
    hit = [0]

    def walk(o):
        if isinstance(o, dict):
            if o.get("env") == "DM_PICTURE_FIT" and isinstance(o.get("options"), list):
                if not any(x[0] == "stretch" for x in o["options"]):
                    o["options"].append(["stretch", "Stretch"])
                o["note"] = "Fill crops the game's 16:9 picture to cover the screen. Stretch fills the screen without cropping; the picture is stretched to the screen's shape."
                hit[0] += 1
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(d)
    return json.dumps(d, ensure_ascii=False, indent=2) + "\n", hit[0]


def main():
    z = zipfile.ZipFile(IPA)
    names = z.namelist()
    shell = add_load(z.read(APP + "DmShell"))
    jsons = {}
    for n in names:
        if n.endswith("/dm/launcher.json"):
            jsons[n], k = add_option(z.read(n).decode())
            print(("stretch option added: " if k else "NO Picture row in ") + n.split("Frameworks/")[1].split("/")[0])
    z.close()
    tmp = IPA + ".tmp"
    drop = [APP + "DmShell"] + list(jsons) + [n for n in names if "DmStretch.framework" in n]
    subprocess.run([sys.executable, os.path.expanduser("~/claude-queue/tools/ipa-drop-entries.py"), IPA, tmp] + [d.split("Payload/", 1)[1] for d in drop],
                   check=True, stdout=subprocess.DEVNULL)
    lib = open(LIB, "rb").read()
    info = plistlib.dumps({"CFBundleExecutable": "DmStretch", "CFBundleIdentifier": "org.nxnative.shell.dmstretch", "CFBundleName": "DmStretch",
                           "CFBundlePackageType": "FMWK", "CFBundleShortVersionString": "1.0", "CFBundleVersion": "1", "CFBundleInfoDictionaryVersion": "6.0",
                           "CFBundleSupportedPlatforms": ["iPhoneOS"], "MinimumOSVersion": "26.0"})
    o = zipfile.ZipFile(tmp, "a", zipfile.ZIP_DEFLATED, allowZip64=True)

    def put(n, data, mode=0o100644):
        zi = zipfile.ZipInfo(n, (2026, 11, 18, 12, 0, 0)); zi.external_attr = mode << 16; zi.create_system = 3; zi.compress_type = zipfile.ZIP_DEFLATED
        o.writestr(zi, data)
    put(APP + "DmShell", shell, 0o100755)
    put(APP + "Frameworks/DmStretch.framework/DmStretch", lib, 0o100755)
    put(APP + "Frameworks/DmStretch.framework/Info.plist", info)
    for n, t in jsons.items():
        put(n, t.encode())
    o.close()
    os.replace(tmp, IPA)
    print("done:", IPA)


main()
