#!/usr/bin/env python3
"""Fact-check speed-up hunt findings before Claude sees them (user, 2026-11-07: make every improvement).
Reads new '- idea | why | URL | effort' lines from inbox/SPEEDUP-FINDINGS.md, fetches each URL's text, asks a free
cloud model for a sentence from the page that supports the idea, and keeps the line only when CODE finds that exact
sentence in the page (no trust in the model). Output: inbox/SPEEDUP-VERIFIED.md (verified, deduped by URL) and a
counts line in lab/swarm-self/verify.log. Zero Claude usage."""
import html, json, re, sys, time, urllib.request
from pathlib import Path

Q = Path.home() / "claude-queue"
sys.path.insert(0, str(Q / "tools"))
import llm  # noqa: E402

SRC, OUT = Q / "inbox/SPEEDUP-FINDINGS.md", Q / "inbox/SPEEDUP-VERIFIED.md"
ST = Q / "lab/swarm-self/verify-state.json"


def page_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (game-lab verifier)"})
    raw = urllib.request.urlopen(req, timeout=25).read(1_500_000).decode("utf-8", "ignore")
    raw = re.sub(r"(?is)<(script|style|nav|footer)[^>]*>.*?</\1>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))).strip()


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def main(limit=40):
    try:
        st = json.loads(ST.read_text())
    except Exception:
        st = {"pos": 0, "urls": []}
    data = SRC.read_text(errors="ignore") if SRC.exists() else ""
    new, st["pos"] = data[st["pos"]:], len(data)
    done = set(st["urls"])
    ok = bad = 0
    out = []
    for line in [l for l in new.splitlines() if l.startswith("- ") and "http" in l][:limit]:
        m = re.search(r"https?://[^\s|)]+", line)
        url = m.group(0).rstrip(".,")
        if url in done:
            continue
        done.add(url)
        try:
            txt = page_text(url)[:60000]
            if len(txt) < 300:
                raise ValueError("empty page")
            a = llm.ask("Claim: " + line[2:].split("|")[0][:300] + "\nPage text below. Copy ONE sentence from the page, "
                        "word for word, that DIRECTLY states the claimed fact, number or benefit (a sentence that only names the topic does not count), or reply NONE. Be strict: answer NONE unless the page says it.\n\n"
                        + txt[:24000], 200, route="spread")
            mdl = a[1] if isinstance(a, (tuple, list)) and len(a) > 1 else "?"
            a = (a[0] if isinstance(a, (tuple, list)) else a or "").strip().strip('"')
            good = bool(a and a.upper() != "NONE" and len(norm(a)) > 25 and norm(a) in norm(txt))
            with open(Q / "lab/swarm-self/model-score.jsonl", "a") as sf:  # tools/model-score.py ranks models from this
                sf.write(json.dumps({"t": int(time.time()), "model": mdl, "job": "verify", "ok": good}) + "\n")
            if good:
                out.append(f"{line}\n  > \"{a[:300]}\" (quote checked against the page)")
                ok += 1
            else:
                bad += 1
        except Exception:
            bad += 1
    if out:
        with open(OUT, "a") as f:
            f.write(f"\n\n## {time.strftime('%Y-%m-%d %H:%M')} verified\n" + "\n".join(out) + "\n")
    st["urls"] = sorted(done)[-20000:]
    ST.write_text(json.dumps(st))
    with open(Q / "lab/swarm-self/verify.log", "a") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M')} verified {ok} rejected {bad}\n")
    return ok, bad


if __name__ == "__main__":
    print(main())
