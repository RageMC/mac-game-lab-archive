"""Free LLM helper for the runner's tools: the free cloud pool first, the local Ollama model as fallback.

Cloud = freellmpool proxy (LaunchAgent local.claude-freellm, http://127.0.0.1:8765/v1): keyless Pollinations, OVHcloud,
Kilo Gateway and LLM7 routes (Qwen3.5-397B, gpt-oss-120b, Nemotron-3-Ultra...), plus any provider whose key is in
~/.config/freellm/keys.env (OpenRouter, Groq, Gemini, Mistral, NVIDIA, Cerebras, Cloudflare, HF...). Cloud calls use no
local GPU/RAM, so they also run while a lab game (Wine) runs; the local model does not (it would steal the game's GPU).
Prompts are logs and notes; the home path is masked before anything leaves the Mac."""
import time
import json, os, pathlib, re, subprocess, urllib.request

POOL = os.environ.get("FREELLM_URL", "http://127.0.0.1:8765/v1")
HOME = str(pathlib.Path.home())


def wine_running():
    return subprocess.run(["pgrep", "-f", r"^[^ ]*wineserver(-x86|-arm64)?( |$)|^[^ ]*notproton/runners/[^ ]*wineserver"],
                          capture_output=True).returncode == 0


# Strongest keyless models first (the pool's own "quality" pick was gpt-oss-20b, weaker than the local 35B);
# then the pool's routing, which fails over across every configured provider.
BEST = ["kilo/nvidia/nemotron-3-ultra-550b-a55b:free", "kilo/openrouter/free", "ovh/gpt-oss-120b", "ovh/Qwen3.5-397B-A17B"]
# (Qwen3.5-397B last: ~60-90 s of reasoning; fanout.call sends ovh/* straight to OVH with a 6k budget)


def ranking():
    """lab/swarm-self/model-ranking.json from tools/model-score.py: prefer = models whose answers keep surviving the
    code check, drop = chronic failures. Missing/old file = no change."""
    try:
        return json.load(open(os.path.expanduser("~/claude-queue/lab/swarm-self/model-ranking.json")))
    except Exception:
        return {}


def _same(a, b):
    a, b = a.lower().split("/")[-1], b.lower().split("/")[-1]
    return a == b or a.startswith(b) or b.startswith(a)


def cloud(prompt, n=1200, route="quality", timeout=240, min_len=20, budget=None):
    """budget = total seconds across all models (2026-11-20 oversee: digest.sh walked 5 models at 50-200 s each, up to
    ~550 s, so every runner digest hit its 240 s cap and runs started 4 min late with stale digests)."""
    end = time.time() + budget if budget else None
    rk = ranking()
    best = [m for m in BEST if not any(_same(m, d) for d in rk.get("drop", []))] or BEST
    best.sort(key=lambda m: 0 if any(_same(m, p) for p in rk.get("prefer", [])) else 1)
    for m in (best if route == "quality" else [m for m in best if any(_same(m, p) for p in rk.get("prefer", []))][:2]) + [route]:
        left = end - time.time() if end else None
        if left is not None and left < 10:
            err = TimeoutError(f"llm.cloud budget {budget}s used up")
            break
        try:
            return _cloud(prompt, n, m, timeout if left is None else min(timeout, left), min_len, cap=left)
        except Exception as e:
            err = e
    raise err


BRIEF_FILE = os.path.expanduser("~/claude-queue/USER-BRIEF.md")


def brief(prompt):
    """The user's priorities and rules, put in front of every free/local model prompt (user, 2026-11-05)."""
    try:
        if os.environ.get("NO_USER_BRIEF") or not os.path.exists(BRIEF_FILE):
            return prompt
        return open(BRIEF_FILE).read().strip() + "\n\n---\n\n" + prompt
    except Exception:
        return prompt


def _cloud(prompt, n, route, timeout, min_len=20, cap=None):
    if route.startswith("ovh/"):
        import fanout
        t = max(timeout, 200) if cap is None else max(5, min(max(timeout, 200), cap))
        return fanout.call(route, prompt.replace(HOME, "~"), n, t)[0], route
    body = json.dumps({"model": route, "max_tokens": n, "temperature": 0.2,
                       "messages": [{"role": "user", "content": brief(prompt).replace(HOME, "~")}]}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request(f"{POOL}/chat/completions", body,
                                         {"Content-Type": "application/json"}), timeout=timeout))
    out = (r["choices"][0]["message"].get("content") or "").strip()
    out = re.sub(r"(?s)^<think>.*?</think>\s*", "", out)
    if len(out) < min_len:  # 2026-11-19: classify calls ("NO", "4") pass min_len=1
        raise RuntimeError(f"cloud reply too short: {out!r}")
    return out, (r.get("x_freellmpool") or {}).get("provider", "?") + "/" + (r.get("x_freellmpool") or {}).get("model", r.get("model", "?"))


def local_paused():
    """User paused only the local model (2026-11-16: 'i only wanted the local model to be paused'): no Ollama, no
    llama-cpu; cloud/free models keep working."""
    return (pathlib.Path.home() / "claude-queue/PAUSE-LOCAL").exists()


def unload_local():
    """PAUSE-LOCAL enforcement (2026-11-17: qwen3:4b was loaded by an unknown client 1 h after the pause; the runner's
    hourly check was the only unloader). Unloads every Ollama model and boots out the llama.cpp CPU server. Returns the
    names it unloaded. Called by the local worker every loop while PAUSE-LOCAL exists."""
    gone = []
    try:
        ps = json.load(urllib.request.urlopen("http://127.0.0.1:11434/api/ps", timeout=5)).get("models", [])
        for m in ps:
            urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", method="POST",
                data=json.dumps({"model": m.get("name"), "keep_alive": 0}).encode()), timeout=30).read()
            gone.append(m.get("name", "?"))
    except Exception:
        pass
    if subprocess.run(["launchctl", "list", "local.claude-llama-cpu"], capture_output=True).returncode == 0:
        subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/local.claude-llama-cpu"], capture_output=True)
        gone.append("llama-cpu")
    return gone


def local(prompt, n=1200, timeout=900):
    if local_paused():
        raise RuntimeError("local model paused by the user (PAUSE-LOCAL)")
    body = json.dumps({"model": "agent-fast", "prompt": brief(prompt), "stream": False, "think": False,
                       "options": {"num_predict": n, "temperature": 0.2}}).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", body),
                                            timeout=timeout))["response"].strip(), "ollama/agent-fast"


def cpu_local(prompt, n=300, timeout=300):
    """CPU-only small model (qwen3:4b, num_gpu 0, 6 threads): cheap jobs while the GPU is busy. Never while a game runs
    (the game needs the CPU cores). Raises if unavailable so callers fall back to the cloud."""
    if wine_running():
        raise RuntimeError("game running: no CPU model")
    if local_paused():
        raise RuntimeError("local model paused by the user (PAUSE-LOCAL)")
    try:  # own llama.cpp CPU server (LaunchAgent local.claude-llama-cpu, port 8791): never waits in Ollama's GPU queue
        b = json.dumps({"messages": [{"role": "user", "content": prompt + "\n\nAnswer in one short line."}], "max_tokens": n + 900,
                        "temperature": 0.1}).encode()  # qwen3:4b here is thinking-only: ~300-800 tokens of reasoning first
        r = json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:8791/v1/chat/completions", b,
                                             {"Content-Type": "application/json"}), timeout=min(timeout, 200)))
        out = (r["choices"][0]["message"].get("content") or "").strip()
        if len(out) >= 2:
            return out, "llamacpp/qwen3:4b-cpu"
    except Exception:
        pass
    body = json.dumps({"model": "qwen3:4b", "prompt": brief(prompt), "stream": False, "think": False, "keep_alive": "10m",
                       "options": {"num_predict": n, "temperature": 0.1, "num_gpu": 0, "num_thread": 6, "num_ctx": 4096}}).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", body),
                                            timeout=timeout))["response"].strip(), "ollama/qwen3:4b-cpu"


def ask(prompt, n=1200, route="quality", min_len=None):
    """Returns (text, model). Cloud first; local only when no game is running. Raises if neither is possible.
    route="cpu": the CPU-side small model first (cheap classify/rate jobs), cloud if it fails."""
    err = None
    short = route == "cpu"  # cpu route = classify/rate jobs whose valid answer can be one word
    if route == "cpu":
        try:
            return cpu_local(prompt, min(n, 400))
        except Exception as e:
            err = e
            route = "spread"
    try:
        return cloud(prompt, n, route, min_len=min_len or (1 if short else 20))
    except Exception as e:
        err = e
    if local_paused():
        raise RuntimeError(f"cloud failed ({err}); local fallback paused by PAUSE-LOCAL") from err
    if wine_running():
        raise RuntimeError(f"cloud failed ({err}) and a game is running, so no local fallback")
    if (pathlib.Path.home() / "claude-queue/lab/.local-ai-paused").exists():  # game-lab.py stopped Ollama for a game run
        raise RuntimeError(f"cloud failed ({err}) and the local AI is paused for a game run")
    return local(prompt, n)
