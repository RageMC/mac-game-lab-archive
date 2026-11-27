#!/usr/bin/env python3
"""Build lab/compat-db.json from the cloned compat sources (data only; nothing from them is executed).

  python3 -I tools/compat-import.py [SOURCES_DIR]     default ~/src/compat-sources

Output: {"sources": {...}, "games": {appid: [{source, backend, env, dll_overrides, args, notes}, ...]}, "_unmapped": {...}}
Entries per appid are ordered by source trust (highball > bridgeplay > metalsharp > macgamefix > whisky).
Hard rules: no entry sets anti-cheat/DRM/licence DLLs; MacGameFix entries are kept only if their quote
appears verbatim in the source file; binary patches and install scripts are never copied.
"""
import glob
import json
import os
import re
import subprocess
import sys
import tomllib
from datetime import date
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "src/compat-sources").expanduser()
OUT = Path.home() / "claude-queue/lab/compat-db.json"
VERIFIED_MGF = Path.home() / "claude-queue/lab/compat/macgamefix-verified.json"
TRUST = ["highball", "bridgeplay", "metalsharp", "metalsharp-fex", "macgamefix", "whisky"]
# never apply these (anti-cheat, DRM, Steam/licence plumbing): a config touching them is dropped, not copied
DENY_DLL = re.compile(r"easyanticheat|eac|battleye|denuvo|steam_api|steamclient|uplay|ubisoft|origin|rockstar|drm|licen", re.I)
BACKENDS = {"dxmt": "dxmt", "d3dmetal": "d3dmetal", "d3dMetal": "d3dmetal", "dxvk": "dxvk", "vkd3d": "vkd3d",
            "wined3d": "wined3d", "d3d9": "dxmt", "dxmt_32": "dxmt", "fna_arm64": None, "fna_x86": None,
            "wine_bare": None, "recommended": None}
MTSP_BACKEND = {"dxmt": "dxmt", "dxmt_32": "dxmt", "d3d9": "dxmt", "d3dmetal": "d3dmetal", "dxvk": "dxvk",
                "vkd3d": "vkd3d", "fna_arm64": None, "fna_x86": None, "wine_bare": None}


def git_sha(repo):
    try:
        return subprocess.run(["git", "-C", str(repo), "rev-parse", "--short", "HEAD"], capture_output=True,
                              text=True, timeout=10).stdout.strip() or None
    except Exception:
        return None


def parse_dlls(s):
    """WINEDLLOVERRIDES-style 'a,b=d;c=n' -> {dll: mode}; returns None if it does not parse."""
    out = {}
    for part in filter(None, (p.strip() for p in s.split(";"))):
        if "=" not in part:
            return None
        names, mode = part.rsplit("=", 1)
        if mode not in ("n", "b", "d", "n,b", "b,n"):
            return None
        for n in filter(None, (x.strip() for x in names.split(","))):
            out[n] = mode
    return out or None


def clean_dlls(d):
    if not d:
        return {}
    return {k: v for k, v in d.items() if not DENY_DLL.search(k)}


def entry(source, backend=None, env=None, dll=None, args=None, notes=""):
    return {"source": source, "backend": backend, "env": env or {}, "dll_overrides": clean_dlls(dll),
            "args": args or "", "notes": notes[:400]}


def norm(t):
    return re.sub(r"[^a-z0-9]+", "", (t or "").lower())


def title_index(derived):
    """title -> appid from highball's derived.json (used for sources keyed by name, not appid)."""
    idx = {}
    for appid, g in derived["games"].items():
        idx.setdefault(norm(g.get("title")), appid)
    return idx


def add(games, appid, e):
    games.setdefault(str(appid), []).append(e)


def load_highball(games, unmapped, tidx):
    root = SRC / "highball-db"
    for f in sorted(glob.glob(str(root / "recipes/games/*.json"))):
        r = json.load(open(f, encoding="utf-8"))
        appid = tidx.get(norm(r.get("title")))
        env, dll, notes, skipped = {}, None, [], {}
        if r.get("renderer") and r["renderer"] not in BACKENDS:
            notes.append(f"renderer {r['renderer']}")
        for s in r.get("steps", []):
            t = s.get("type")
            if t == "environment":
                env[s["name"]] = str(s["value"])
            elif t == "dlloverride":
                dll = parse_dlls(s.get("value", ""))
            elif t == "note":
                notes.append(s.get("text", "").strip())
            else:
                skipped[t] = skipped.get(t, 0) + 1
        if skipped:
            notes.append("unapplied steps: " + ", ".join(f"{k} x{v}" for k, v in sorted(skipped.items())))
        lv = r.get("lastVerified")
        lv = lv.get("date") if isinstance(lv, dict) else lv
        notes.insert(0, f"highball recipe {r['id']} (renderer={r.get('renderer')}, lastVerified={lv})")
        e = entry("highball", BACKENDS.get(r.get("renderer")), env, dll, notes=" | ".join(notes))
        if appid:
            add(games, appid, e)
        else:
            unmapped.setdefault("highball", []).append(r["id"])


def load_bridgeplay(games):
    for g in json.load(open(SRC / "Bridgeplay/compat/games.json", encoding="utf-8")):
        b = g.get("backend")
        e = entry("bridgeplay", BACKENDS.get(b, None), notes=f"{g['name']}: status={g.get('status')}, "
                  f"api={g.get('api')}, engine={g.get('engine')}, tested={g.get('last_tested')}. {g.get('notes') or ''}")
        add(games, g["appid"], e)


def load_metalsharp(games, unmapped):
    for rules, source in (("mtsp-rules.toml", "metalsharp"), ("mtsp-rules-fex.toml", "metalsharp-fex")):
        d = tomllib.load(open(SRC / "MetalSharp/configs" / rules, "rb"))
        for appid, o in d.get("overrides", {}).items():
            p = o.get("pipeline")
            notes = f"{o.get('name', '')}: pipeline={p}"
            if "dependencies" in o:
                notes += f"; deps {o['dependencies'].get('components')}"
            if p not in MTSP_BACKEND:
                unmapped.setdefault(source, []).append(f"{appid}:{p}")
                continue
            add(games, appid, entry(source, MTSP_BACKEND[p], notes=notes))


def load_macgamefix(games, unmapped, tidx):
    # process-features.json: exe-keyed, so titles are matched to appids via highball's derived.json
    pf = json.load(open(SRC / "MacGameFix/process-features.json", encoding="utf-8"))["processes"]
    for exe, v in pf.items():
        appid = tidx.get(norm(v.get("title")))
        b = BACKENDS.get(v.get("backend") or "", None)
        notes = f"MacGameFix process {exe}: {v.get('symptom', '')}"
        if appid:
            add(games, appid, entry("macgamefix", b, v.get("env") or {}, notes=notes))
        else:
            unmapped.setdefault("macgamefix", []).append(v.get("title", exe))
    # hand-extracted launch settings from the README (lab/compat/macgamefix-verified.json); every quote must
    # appear verbatim in the README or the entry is dropped here
    if VERIFIED_MGF.exists():
        text = (SRC / "MacGameFix/README.md").read_text(encoding="utf-8", errors="ignore")
        for row in json.load(open(VERIFIED_MGF, encoding="utf-8")):
            appid = row.get("appid") or tidx.get(norm(row.get("title")))
            if row.get("quote") not in text or not appid:
                unmapped.setdefault("macgamefix-readme-dropped", []).append(row.get("title"))
                continue
            add(games, appid, entry("macgamefix", BACKENDS.get(row.get("backend") or "", None),
                                           row.get("env") or {}, notes=f"README: {row.get('title')}: {row['quote']}"))


def load_whisky(games):
    g = json.load(open(SRC / "Whisky/WhiskyKit/Sources/WhiskyKit/GameDatabase/Resources/GameDB.json", encoding="utf-8"))
    for x in g["entries"]:
        if not x.get("steamAppId"):
            continue
        v = next((v for v in x["variants"] if v.get("isDefault")), x["variants"][0] if x["variants"] else None)
        if not v:
            continue
        s = v.get("settings", {})
        notes = f"Whisky {x['id']} ({x.get('rating')}): {v.get('label')}"
        add(games, x["steamAppId"], entry("whisky", BACKENDS.get(s.get("graphicsBackend")), notes=notes))


def main():
    derived = json.load(open(SRC / "highball-db/db/derived/derived.json", encoding="utf-8"))
    tidx = title_index(derived)
    games, unmapped = {}, {}
    load_highball(games, unmapped, tidx)
    load_bridgeplay(games)
    load_metalsharp(games, unmapped)
    load_macgamefix(games, unmapped, tidx)
    load_whisky(games)
    for appid in games:
        games[appid].sort(key=lambda e: TRUST.index(e["source"]))
    sources = {name: {"repo": repo, "commit": git_sha(SRC / repo)} for name, repo in
               [("highball", "highball-db"), ("bridgeplay", "Bridgeplay"), ("metalsharp", "MetalSharp"),
                ("metalsharp-fex", "MetalSharp"), ("macgamefix", "MacGameFix"), ("whisky", "Whisky")]}
    out = {"generated": date.today().isoformat(), "sources": sources, "games": games, "_unmapped": unmapped}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    os.replace(tmp, OUT)
    per = {}
    for lst in games.values():
        for e in lst:
            per[e["source"]] = per.get(e["source"], 0) + 1
    print(json.dumps({"appids": len(games), "entries_per_source": per,
                      "unmapped": {k: len(v) for k, v in unmapped.items()}}, indent=1))


if __name__ == "__main__":
    main()
