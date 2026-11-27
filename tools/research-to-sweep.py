#!/usr/bin/env python3
"""Turn the active game's research into experiments automatically (user, 2026-11-08: "when a game is being tested it
fully focuses on the game"). Reads new text in lab/<id>/GAME-RESEARCH.md, has a free model pull out env-var settings
the pages say help this kind of problem, keeps only those whose KEY=VALUE text really appears in the research, drops
ones already tried, and queues an unattended sweep (tools/sweep.py via local-worker) with up to 4 variants + base.
Env vars only: no file patches, no installs, no graphics-setting changes, nothing DRM/anti-cheat related.

usage: research-to-sweep.py [--dry]
"""
import json, os, re, subprocess, sys, time
from pathlib import Path

Q = Path.home() / "claude-queue"
sys.path.insert(0, str(Q / "tools"))
KEY_OK = re.compile(r"^(MULLION_|DXMT_|D3DM_|DXVK_|MTL_|CX_GRAPHICS|WINE[A-Z_]*|FEX_|ROSETTA_|MVK_|MOLTENVK_)[A-Z0-9_]*$")
RUNNERS = Path.home() / "Library/Application Support/notproton/runners"


TOOLS = Path.home() / "Library/Application Support/Steam/compatibilitytools.d"


def game_runner(d):
    """The runner dir the game's lab TOOL actually uses (compatibilitytools.d/<tool>/build = '<ver>-<lane>').
    2026-11-10 oversee: key_in_runner searched ALL runners, so MVK_* (only in the FEX runner's MoltenVK) and FEX_* passed
    for DD2 on the Mullion+Rosetta tool and 4 auto-sweeps that day tested no-ops. None = unknown -> all runners."""
    try:
        tool = (d / "TOOL").read_text().strip()
        r = RUNNERS / ("crossover-" + (TOOLS / tool / "build").read_text().strip())
        return r if r.is_dir() else None
    except OSError:
        return None


def _compat(r):
    """compat_source of a result: a dict, or (game-lab writes some as a Python repr string) parsed from the string."""
    c = r.get("compat_source") or {}
    if isinstance(c, str):
        import ast
        try:
            c = ast.literal_eval(c)
        except Exception:
            m = re.search(r"'backend': '([^']+)'.*?'tool': '([^']*)'", c)
            c = {"backend": m.group(1), "tool": m.group(2)} if m else {}
    return c if isinstance(c, dict) else {}


def game_compat(d):
    """(backend, tool) of the game's newest lab run with a compat_source, e.g. ('d3dmetal', 'notproton-fex-rosetta-41073').
    2026-11-12: GoW's compat_source was a repr string, .get() raised, backend came back None and MVK_/DXVK_/DXMT_
    sweeps were queued for a D3DMetal game."""
    for f in sorted(d.glob("result-*.json"), reverse=True)[:5]:
        try:
            c = _compat(json.loads(f.read_text()))
        except Exception:
            continue
        if c.get("backend"):
            return str(c["backend"]).lower(), str(c.get("tool") or "")
    return None, ""


def game_backend(d):
    """Graphics backend of the game's newest lab run (result-*.json compat_source.backend: d3dmetal / dxmt / ...), or None."""
    return game_compat(d)[0]


def ever_launched(d):
    """True once any lab run of the game started Wine and presented frames or reached a stage past no-launch."""
    for f in d.glob("result-*.json"):
        try:
            r = json.loads(f.read_text())
        except Exception:
            continue
        if r.get("fps_samples") or (r.get("wine_started") and r.get("stage") not in (None, "no-launch")):
            return True
    return False


# 2026-11-12 oversee: the FEX runner ships MoltenVK, so key_in_runner passed MVK_* for KCD2 (D3D12 via D3DMetal) and two
# auto-sweeps queued 4 MoltenVK switches nothing in that path reads. A backend that is not Vulkan never loads MoltenVK/DXVK.
BACKEND_SKIP = {"d3dmetal": ("MVK_", "MOLTENVK_", "DXVK_", "DXMT_"), "dxmt": ("MVK_", "MOLTENVK_", "DXVK_", "D3DM_")}


def backend_ok(k, backend):
    return not any(k.startswith(p) for p in BACKEND_SKIP.get(backend or "", ()))


def key_in_runner(k, cache, root=None):
    """True if the variable name occurs in an installed runner's files (symlinks followed). 2026-11-08: free models
    queued DXVK_ASYNC, DXVK_HUD, WINEWFUSYNC and MVK_* for DD2 (D3D12 via Mullion): no runner reads them, so the
    sweep spent its game time on no-ops. A name nothing reads is not an experiment."""
    root = root or RUNNERS
    ck = k if root == RUNNERS else f"{root.name}|{k}"
    if ck in cache:
        return cache[ck]
    try:
        r = subprocess.run(["grep", "-RlaFm1", k, str(root)], capture_output=True, text=True, timeout=180,
                           env={**os.environ, "LC_ALL": "C"})
        cache[ck] = bool(r.stdout.strip())
    except subprocess.TimeoutExpired:
        return False   # unknown: not cached, retried next run
    return cache[ck]


                 r"CACHE_PATH|/dev/shm|WINEDLLOVERRIDES|SHADER_CACHE=0|CAPTURE|VALIDATION|_RAY_TRACING", re.I)
# 2026-11-08: debug/dump/capture switches and blind DLL overrides only break or slow a stacked run


def env_from_line(line, source, cache, root=None, backend=None):
    """KEY=VALUE pairs in `line` that are grounded in `source`, pass the key/bad filters and are read by an installed runner."""
    pairs = re.findall(r"\b([A-Z][A-Z0-9_]{2,})=([^\s`'\",;|()\[\]{}]+)", line)
    env = {}
    for k, v in pairs:
        if KEY_OK.match(k) and not BAD.search(k + v) and f"{k}={v}" in source.replace("= ", "=").replace(" =", "="):
            env[k] = v  # grounded: the exact KEY=VALUE is in the research text
        elif KEY_OK.match(k) and not BAD.search(k + v) and k in source and v in source:
            env[k] = v
    return {k: v for k, v in env.items() if backend_ok(k, backend) and key_in_runner(k, cache, root)}


def stack(vs):
    """One env that applies every variant (first value wins on a key clash)."""
    e = {}
    for v in vs:
        for k, val in v["env"].items():
            e.setdefault(k, val)
    return e


def queue_sweep(d, variants, source, note_tail=""):
    """Write lab/<id>/sweeps/auto-<stamp>.json (base, stack-all, half A, half B) and queue it for the unattended sweep.
    Shared by research-to-sweep.py and findings-to-tasks.py (env-var-only game findings skip the Claude task)."""
    # 2026-11-12 oversee: findings-to-tasks passed no backend, and sweeps were queued for GoW, which never launched.
    # Every caller now goes through the same filter: game must have launched once, keys must fit its backend/tool,
    # values must be clean, and one key gets one value per matrix (ROSETTA_ADVERTISE_AVX=1 and =0 were stacked).
    if not ever_launched(d):
        print("game has not launched in any lab run yet; no env sweep (fix the launch first)")
        return None, {}
    backend, tool = game_compat(d)
    keyval, clean = {}, []
    for v in variants:
        env = {k: val for k, val in v["env"].items() if backend_ok(k, backend) and re.fullmatch(r"[\w.:/+-]+", val)
               and not (k.startswith("FEX_") and "rosetta" in tool)}
        if not env or any(keyval.get(k, val) != val for k, val in env.items()):
            continue
        keyval.update(env)
        clean.append({**v, "env": env})
    variants = clean
    if not variants:
        print("no variant left after backend/value filter")
        return None, {}
    base = json.loads((d / "sweeps/dd2-env-ab.json").read_text()) if (d / "sweeps/dd2-env-ab.json").exists() else {}
    m = {k: base[k] for k in ("window_s", "run_s", "scene_timeout_s", "rank_stage", "base_launch", "flow") if k in base}
    allv = stack(variants)
    h = (len(variants) + 1) // 2
    m["variants"] = [{"name": "base", "env": {}}, {"name": f"stack-all-{len(variants)}", "env": allv}]
    if len(variants) >= 2:
        m["variants"] += [{"name": "stack-half-a", "env": stack(variants[:h])}, {"name": "stack-half-b", "env": stack(variants[h:])}]
    m["items"] = variants  # for the bisect follow-up
    m["source"] = source
    f = d / "sweeps" / f"auto-{time.strftime('%Y%m%d-%H%M%S')}.json"
    f.parent.mkdir(exist_ok=True)
    f.write_text(json.dumps(m, indent=1))
    Path(str(f) + ".queue").touch()
    with open(d / "APPROACHES.md", "a") as a:
        a.write(f"\n- {time.strftime('%Y-%m-%d %H:%M')} auto-sweep queued: STACKED test of "
                + "; ".join(" ".join(f"{k}={v}" for k, v in x["env"].items()) for x in variants)
                + f" ({f.name}; results in SWEEP-*.md){note_tail}\n")
    return f, m


def main(dry=False):
    import swarm, llm
    fg = swarm.focus_game()
    if not fg:
        print("no game in focus")
        return
    appid, name = fg
    d = Q / "lab" / appid
    res = d / "GAME-RESEARCH.md"
    stf = d / "research-to-sweep.json"
    st = json.loads(stf.read_text()) if stf.exists() else {"pos": 0, "tried": []}
    if not res.exists():
        print("no research yet")
        return
    try:  # 2026-11-12: a game stuck on a start screen (KCD2 EULA) got 17 auto-sweeps that could only measure that screen
        lr = sorted(d.glob("result-*.json"))
        if lr and json.loads(lr[-1].read_text()).get("ingame_deferred"):
            print("start screen not passed yet (newest run deferred in-game presses); no sweep")
            return
    except Exception:
        pass
    txt = res.read_text(errors="ignore")
    if st["pos"] > len(txt):   # file was rotated (swarm.rotate_findings) between runs: re-read only the recent tail
        st["pos"] = max(0, len(txt) - 12000)
    new = txt[st["pos"]:]
    if len(new) < 500:
        print("not enough new research")
        return
    out = llm.ask(f"Research notes for {name} (Windows DX12 game) on a Mac via Wine/CrossOver + D3DMetal/Mullion/DXMT:\n"
                  + new[-12000:] + "\n\nList environment variable settings these notes say could improve fps, "
                  "stutter or stability for this setup. One per line as KEY=VALUE (several vars for one experiment "
                  "joined by spaces). Copy names and values exactly as written in the notes. Only env vars, nothing else. "
                  "Write NONE if there are none.", route="spread")
    out = out[0] if isinstance(out, (tuple, list)) else out
    tried = set(st.get("tried", []))
    ap = (d / "APPROACHES.md").read_text(errors="ignore") if (d / "APPROACHES.md").exists() else ""
    variants = []
    for line in (out or "").splitlines():
        env = env_from_line(line, new, st.setdefault("key_in_runner", {}), game_runner(d), game_backend(d))
        if not env:
            continue
        sig = " ".join(f"{k}={v}" for k, v in sorted(env.items()))
        if sig in tried or all(f"{k}={v}" in ap for k, v in env.items()):
            continue
        tried.add(sig)
        variants.append({"name": re.sub(r"[^a-z0-9]+", "-", sig.lower())[:40], "env": env})
        if len(variants) >= 12:
            break
    st["pos"] = len(txt)
    st["tried"] = sorted(tried)
    if not variants:
        if not dry:
            stf.write_text(json.dumps(st))
        print("no new env experiments in the research")
        return
    if dry:
        print(json.dumps([v["env"] for v in variants], indent=1))
        return
    f, m = queue_sweep(d, variants, "auto from GAME-RESEARCH.md (tools/research-to-sweep.py)", "")
    if not f:
        return  # not marked tried, so it is offered again once the game launches
    print(json.dumps(m, indent=1))
    stf.write_text(json.dumps(st))


if __name__ == "__main__":
    main("--dry" in sys.argv)
