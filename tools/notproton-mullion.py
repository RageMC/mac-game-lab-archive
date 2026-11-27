#!/usr/bin/env python3
"""Keep the Mullion runner + compat tool alive across NotProton / CrossOver Preview updates.
  --check   report drift / broken symlinks (exit 1 if a problem), writes lab/notproton-state.json
  --apply   build crossover-<newver>-mullion (symlink farm of the new fex runner, lib/dxmt copied from the
            newest existing mullion runner) + notproton-mullion-rosetta-<newnum> (copy of the new fex-rosetta
            tool). Broken older runners whose FEX base disappeared are archived after the replacement
            is ready. Steam's DD2 mapping is NOT switched (promote only
            after a DD2 run passes on the new tool: lab game-lab.py / human).
Env NP_SUPPORT / NP_STEAM_TOOLS / CX_PREVIEW override paths (used by tests)."""
import json, os, re, shutil, subprocess, sys, time, plistlib
H = os.path.expanduser("~")
NP = os.environ.get("NP_SUPPORT", f"{H}/Library/Application Support/notproton")
TOOLS = os.environ.get("NP_STEAM_TOOLS", f"{H}/Library/Application Support/Steam/compatibilitytools.d")
PREV = os.environ.get("CX_PREVIEW", "/Applications/CrossOver Preview.app")
STATE = os.environ.get("NP_STATE", f"{H}/claude-queue/lab/notproton-state.json")
RUN = f"{NP}/runners"

def ver(name):  # crossover-27.0.0.41073-fex -> (27,0,0,41073)
    m = re.match(r"crossover-([\d.]+)-(fex|mullion)$", name)
    return tuple(int(x) for x in m.group(1).split(".")) if m else None

def runners(kind):
    out = [(ver(n), n) for n in os.listdir(RUN) if n.endswith("-" + kind) and ver(n)] if os.path.isdir(RUN) else []
    return sorted(out)

def dxmt_source(exclude):
    candidates = []
    for name in os.listdir(RUN):
        active, _, _ = name.partition(".old-")
        version = ver(active)
        if (active.endswith("-mullion") and version and name != exclude
                and os.path.isdir(f"{RUN}/{name}/CrossOver/lib/dxmt")):
            candidates.append((version, name == active, name))
    return max(candidates)[2] if candidates else None

def broken_links(root):
    bad = []
    for d, dirs, files in os.walk(root):
        for n in dirs + files:
            p = os.path.join(d, n)
            if os.path.islink(p) and not os.path.exists(p):
                bad.append(p)
        dirs[:] = [x for x in dirs if not os.path.islink(os.path.join(d, x))]  # don't descend symlinked dirs
    return bad

def plist_ver(app):
    try:
        with open(f"{app}/Contents/Info.plist", "rb") as f:
            p = plistlib.load(f)
        return f'{p.get("CFBundleShortVersionString")}/{p.get("CFBundleVersion")}'
    except Exception:
        return None

def snapshot():
    ib = f"{NP}/install-build.json"
    try:
        npv = json.load(open(ib)).get("version")
    except Exception:
        npv = None
    return {"notproton": npv, "crossover_preview": plist_ver(PREV)}

def check():
    probs = []
    fex, mul = runners("fex"), runners("mullion")
    for v, n in mul:
        b = broken_links(f"{RUN}/{n}")
        if b:
            probs.append(f"broken symlinks in runner {n}: {len(b)} (e.g. {b[0]})")
    if os.path.isdir(TOOLS):
        for t in os.listdir(TOOLS):
            if t.startswith("notproton-mullion"):
                b = broken_links(f"{TOOLS}/{t}")
                if b:
                    probs.append(f"broken symlinks in compat tool {t}: {len(b)}")
    if fex and mul and fex[-1][0] > mul[-1][0]:
        probs.append(f"mullion runner {mul[-1][1]} older than {fex[-1][1]} (needs --apply)")
    if fex and not mul:
        probs.append("no mullion runner at all")
    snap = snapshot()
    old = json.load(open(STATE)) if os.path.exists(STATE) else {}
    for k, v in snap.items():
        if old.get(k) not in (None, v):
            probs.append(f"{k} changed {old[k]} -> {v}")
    return probs, snap

def apply():
    fex, mul = runners("fex"), runners("mullion")
    if not fex:
        return ["no fex runner"]
    nv, nn = fex[-1]
    new = f"crossover-{'.'.join(map(str, nv))}-mullion"
    num = nv[-1]
    log = []
    if os.path.isdir(f"{RUN}/{new}"):
        # same version: only repair broken symlinks by re-pointing to the same-version fex runner
        for p in broken_links(f"{RUN}/{new}"):
            rel = os.path.relpath(p, f"{RUN}/{new}")
            tgt = f"{RUN}/{nn}/{rel}"
            if os.path.exists(tgt):
                os.unlink(p); os.symlink(tgt, p); log.append(f"relinked {rel}")
    else:
        src = dxmt_source(new)
        os.makedirs(f"{RUN}/{new}/CrossOver/lib")
        base = f"{RUN}/{nn}/CrossOver"
        for n in os.listdir(base):
            if n != "lib":
                os.symlink(f"{base}/{n}", f"{RUN}/{new}/CrossOver/{n}")
        for n in os.listdir(f"{base}/lib"):
            if n != "dxmt":
                os.symlink(f"{base}/lib/{n}", f"{RUN}/{new}/CrossOver/lib/{n}")
        dx_src = f"{RUN}/{src}/CrossOver/lib/dxmt" if src else f"{base}/lib/dxmt"
        shutil.copytree(dx_src, f"{RUN}/{new}/CrossOver/lib/dxmt", symlinks=True)
        open(f"{RUN}/{new}/MULLION-RUNNER.txt", "w").write(
            f"auto-built {time.strftime('%F %T')} by tools/notproton-mullion.py: symlink farm of {nn}; lib/dxmt copied from {src or nn}. "
            "UNVALIDATED until a DD2 run passes.\n")
        log.append(f"built runner {new} (dxmt from {src})")
    tool_src = f"{TOOLS}/notproton-fex-rosetta-{num}"
    tool = f"{TOOLS}/notproton-mullion-rosetta-{num}"
    if os.path.isdir(tool_src) and not os.path.isdir(tool):
        shutil.copytree(tool_src, tool, symlinks=True)
        open(f"{tool}/build", "w").write(f"{'.'.join(map(str, nv))}-mullion")
        v = open(f"{tool}/compatibilitytool.vdf").read()
        v = v.replace(f"notproton-fex-rosetta-{num}", f"notproton-mullion-rosetta-{num}")
        v = re.sub(r'("display_name"\s+")[^"]*', rf'\1Mullion (CrossOver {num}, Rosetta)', v)
        open(f"{tool}/compatibilitytool.vdf", "w").write(v)
        log.append(f"created compat tool notproton-mullion-rosetta-{num}")
    elif not os.path.isdir(tool_src):
        log.append(f"fex-rosetta tool {num} missing; NotProton has not created it yet")
    if (os.path.isfile(f"{tool}/compatibilitytool.vdf") and not broken_links(tool)
            and os.path.isdir(f"{RUN}/{new}/CrossOver/lib/dxmt") and not broken_links(f"{RUN}/{new}")):
        for version, name in mul:
            old = f"{RUN}/{name}"
            base = f"{RUN}/{name.removesuffix('-mullion')}-fex"
            if version >= nv or os.path.isdir(base) or not broken_links(old):
                continue
            dated = f"{old}.old-{time.strftime('%Y%m%d')}"
            archive = dated
            suffix = 1
            while os.path.lexists(archive):
                archive = f"{dated}.{suffix}"
                suffix += 1
            os.rename(old, archive)
            log.append(f"archived orphaned runner {name} as {os.path.basename(archive)}")
    return log

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--apply" in a:
        for l in apply(): print("apply:", l)
    probs, snap = check()
    hard = [p for p in probs if " changed " not in p]
    if not os.path.exists(STATE) or ("--apply" in a and not hard):
        os.makedirs(os.path.dirname(STATE), exist_ok=True)
        json.dump(snap, open(STATE, "w"))
        if "--apply" in a: probs = hard
    for p in probs: print("PROBLEM:", p)
    if not probs: print("ok", snap)
    sys.exit(1 if probs else 0)
