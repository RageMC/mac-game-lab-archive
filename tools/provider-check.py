#!/usr/bin/env python3
"""Verify keyless LLM endpoints the swarm found and add the working ones to the swarm (user, 2026-11-05: as many free
no-key models as possible). Candidates: lines 'ENDPOINT: <base_url> | MODEL: <id> | SOURCE: <url>' in
lab/swarm-self/candidates.txt. A candidate is added to ~/.config/freellm/extra-providers.json when it answers 3 simple
checks correctly with NO key, NO account and NO payment. Already-pooled hosts are skipped. Rechecks enabled ones daily
and disables any that stop answering. Only masked prompts are ever sent (fanout masks the home path)."""
import json, re, time, urllib.request
from pathlib import Path

HOME = Path.home()
Q = HOME / "claude-queue"
CAND = Q / "lab/swarm-self/candidates.txt"
EXTRA = HOME / ".config/freellm/extra-providers.json"
POOLED = ("127.0.0.1", "localhost")
ANON = {"llm7.io": {"Authorization": "Bearer unused"}}  # documented anonymous key


def pooled_ids():
    """Model ids the freellmpool proxy already serves (same model on the same host is skipped, other models are not)."""
    try:
        return {m["id"].split("/", 1)[-1] for m in json.load(urllib.request.urlopen("http://127.0.0.1:8765/v1/models", timeout=10))["data"]}
    except Exception:
        return set()


def hdrs(url):
    return next((h for k, h in ANON.items() if k in url), {})
CHECKS = [("What is 17*23? Reply with the number only.", "391"),
          ("Reply with only the capital city of France.", "paris"),
          ("Reply with only the word that is the opposite of 'cold'.", "hot")]


def ask(url, model, prompt, timeout=40):
    body = json.dumps({"model": model, "max_tokens": 600, "temperature": 0,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(url.rstrip("/") + "/chat/completions", body,
                                 {"Content-Type": "application/json", "User-Agent": "game-lab-provider-check", **hdrs(url)})
    r = json.load(urllib.request.urlopen(req, timeout=timeout))
    out = (r["choices"][0]["message"].get("content") or "").strip()
    return re.sub(r"(?s)<think>.*?</think>", "", out)  # reasoning models think first; only the answer counts


def test(url, model):
    """Correct answers out of 3. A 429 (free-tier rate limit, e.g. OVH 2/min per model) counts as correct-unknown and is
    retried once after 35 s; wrong answers and other errors count against it."""
    import urllib.error
    ok, t0 = 0, time.time()
    for p, want in CHECKS:
        for attempt in range(2):
            try:
                if want in ask(url, model, p).lower():
                    ok += 1
                break
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt == 0:
                    time.sleep(35)
                    continue
                break
            except Exception:
                break
    return ok, round(time.time() - t0, 1)


def load():
    try:
        return json.loads(EXTRA.read_text())
    except Exception:
        return {}


TOML = HOME / ".local/share/uv/tools/freellmpool/lib/python3.12/site-packages/freellmpool/providers.toml"
OVH = "https://oai.endpoints.kepler.ai.cloud.ovh.net/v1"
NOT_CHAT = re.compile(r"tts|whisper|bge|embed|stable-diffusion|guard|clef|solaria", re.I)


def ovh_sync():
    """2026-11-17 oversee: OVH's keyless endpoint had added 6 chat models (DeepSeek-V4.1-Flash, gemma-4-26b, ...) and retired
    4 that providers.toml still listed (model_not_found); nobody noticed until a swarm self-research row pointed at it.
    Diff GET /v1/models against the [ovh] block: add new chat models that pass all CHECKS, disable ones OVH no longer
    lists, restart the proxy only if something changed. Backup providers.toml.bak-ovhsync-<date> first."""
    out = []
    try:
        live = {m["id"] for m in json.load(urllib.request.urlopen(OVH + "/models", timeout=20))["data"]}
    except Exception as e:
        return ["ovh_sync: /models failed: %s" % str(e)[:80]]
    if len(live) < 5 or not TOML.exists():
        return out
    s = TOML.read_text()
    i = s.find('id = "ovh"')
    j = s.find("models = [", i)
    k = s.find("]", j)
    if i < 0 or j < 0 or k < 0:
        return ["ovh_sync: [ovh] block not found"]
    block = s[j:k]
    have = dict(re.findall(r'name = "([^"]+)"[^}\n]*?(enabled = false)?\s*}', block))
    new_lines, changed = [], False
    for m in sorted(live - set(have)):
        if NOT_CHAT.search(m):
            continue
        ok, secs = test(OVH, m)
        out.append("ovh_sync: %s %d/%d in %ss -> %s" % (m, ok, len(CHECKS), secs, "ADDED" if ok == len(CHECKS) else "skipped"))
        if ok == len(CHECKS):
            new_lines.append('    { name = "%s", rpd = 0 },  # %s ovh_sync: served keyless, passed checks\n' % (m, time.strftime("%Y-%m-%d")))
    for m, off in have.items():
        if not off and m not in live:
            block = block.replace('{ name = "%s", rpd = 0 },' % m, '{ name = "%s", rpd = 0, enabled = false },  # %s ovh_sync: no longer listed' % (m, time.strftime("%Y-%m-%d")), 1)
            out.append("ovh_sync: %s no longer listed -> disabled" % m)
            changed = True
    if new_lines:
        block = block.rstrip(" ") + "".join(new_lines)
        changed = True
    if changed:
        TOML.with_name("providers.toml.bak-ovhsync-" + time.strftime("%m%d")).write_text(s)
        TOML.write_text(s[:j] + block + s[k:])
        import os, subprocess
        subprocess.run(["launchctl", "kickstart", "-k", "gui/%d/local.claude-freellm" % os.getuid()], timeout=30)
    return out


def main():
    reg = load()
    out = []
    lines = CAND.read_text(errors="ignore").splitlines() if CAND.exists() else []
    seen = {(v.get("url"), v.get("model")) for v in reg.values() if v.get("enabled") or time.time() - v.get("checked", 0) < 7 * 86400}  # rejected ones get another try after a week
    pool = pooled_ids()
    for l in lines:
        m = re.search(r"ENDPOINT:\s*(https://\S+?)\s*\|\s*MODEL:\s*(\S+)\s*\|\s*SOURCE:\s*(\S+)", l)
        if not m:
            continue
        url, model, src = m.group(1).rstrip("/"), m.group(2), m.group(3)
        if any(h in url for h in POOLED) or (url, model) in seen or model in pool:
            continue
        seen.add((url, model))
        ok, secs = test(url, model)
        key = "x/" + re.sub(r"\W+", "-", url.split("//")[1].split("/")[0]) + "/" + model
        reg[key] = {"url": url, "model": model, "headers": hdrs(url), "source": src, "enabled": ok == len(CHECKS), "score": ok,
                    "secs": secs, "checked": time.time(), "added": time.time()}
        out.append(f"{key}: {ok}/{len(CHECKS)} in {secs}s -> {'ADDED' if ok == len(CHECKS) else 'rejected'}")
    for k, v in reg.items():  # daily recheck of enabled ones
        if v.get("enabled") and time.time() - v.get("checked", 0) > 86400:
            ok, secs = test(v["url"], v["model"])
            v.update(enabled=ok >= 2, score=ok, secs=secs, checked=time.time())
            out.append(f"{k}: recheck {ok}/{len(CHECKS)} -> {'kept' if ok >= 2 else 'disabled'}")
    EXTRA.parent.mkdir(parents=True, exist_ok=True)
    EXTRA.write_text(json.dumps(reg, indent=1))
    st = Q / "lab/swarm-self/ovh-sync.json"  # daily; kept out of EXTRA (fanout reads every EXTRA value as a dict)
    if not st.exists() or time.time() - st.stat().st_mtime > 86400:
        out += ovh_sync()
        st.write_text(json.dumps({"t": time.time()}))
    if CAND.exists():
        CAND.write_text("")  # consumed; the registry remembers what was tried
    with open(Q / "lab/swarm-self/provider-check.log", "a") as f:
        for o in out:
            f.write(time.strftime("%Y-%m-%d %H:%M ") + o + "\n")
    return out


if __name__ == "__main__":
    r = main()
    print("\n".join(r) or "no candidates")
    print(f"enabled extra providers: {sum(1 for v in load().values() if v.get('enabled'))}")
