#!/usr/bin/env python3
"""Research a standalone question explicitly marked Public research: via the free model pool.
Conversation history stays local. Off switch: ~/.config/freellm/assist.off.
"""
import json, pathlib, re, subprocess, sys, time

HOME = str(pathlib.Path.home())
CAP = 25   # hard cap per message
GRACE = 5  # after the first answer, wait at most this long for more
ASK = ("You are a fast research helper working in parallel with a stronger AI coding agent (Claude) on a Mac (M1 Max, "
       "macOS). The user just sent the agent the message below. In at most 200 words give the agent what helps it answer "
       "faster: key facts, likely approach, exact commands/APIs/settings, pitfalls. No preamble. Say 'unsure' where unsure.\n\n"
       "Answer this standalone public question.\n\n")
GENERIC = re.compile(r"more context|lacks? (the )?context|without (knowing|more|specific|any)|need more (information|details)|"
                     r"cannot (assess|recommend|determine)|no (code|context) (was )?provided|message is (vague|high-level)", re.I)
# fake tool calls: some free models answer a supervisor prompt with "tool: read_file" lines or <invoke> markup and no
# content (2026-11-04 22:31: 2 of 3 injected notes were that), which wastes the injected context
TOOLCALL = re.compile(r"<(dots_function_call|invoke|function_calls?|tool_call)\b|^\s*(tool|path|limit):\s", re.M)
KEEP, CHARS = 3, 600  # notes handed to Claude per message; injected text stays in the chat history and is re-read on
# every later turn (prompt-caching docs), so it must stay small
STOP = set("the a an and or of to in for on with is are be this that it as by at from use using your you can will should "
           "not if then than more most also into its their they we i our may might".split())


def words(t):
    return {w for w in re.findall(r"[a-z0-9_.+-]{3,}", t.lower()) if w not in STOP}


def consensus(notes):
    """Council-mode idea (arXiv 2604.02923): points several independent models make are more reliable than one
    model's. Score each note by its average word overlap with the others; most-agreed first."""
    ws = [words(r["text"]) for r in notes]
    for i, r in enumerate(notes):
        others = [len(ws[i] & ws[j]) / max(1, len(ws[i] | ws[j])) for j in range(len(notes)) if j != i]
        r["agree"] = sum(others) / len(others) if others else 0
    return sorted(notes, key=lambda r: -r["agree"])


def public_question(prompt):
    prefix = "Public research:"
    if not prompt.startswith(prefix):
        return ""
    question = prompt[len(prefix):].strip()
    if len(question) < 12:
        return ""
    if re.search(r"(?:/Users/|~/|/home/|/Volumes/|"
                 r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|"
                 r"\b(?:password|secret|api[_ -]?key|bearer|access[_ -]?token)\s*[:=]|"
                 r"\b(?:sk-[\w-]{12,}|gh[pousr]_[\w]+|AKIA[A-Z0-9]{16})\b)", question, re.I):
        return ""
    return question[:6000]


def main():
    if pathlib.Path(HOME, ".config/freellm/assist.off").exists():
        return
    inp = json.load(sys.stdin)
    prompt = public_question((inp.get("prompt") or "").strip())
    if not prompt:
        return
    out = pathlib.Path(HOME, ".config/freellm/assist", time.strftime("%Y%m%d-%H%M%S"))
    subprocess.Popen([sys.executable, str(pathlib.Path(__file__).with_name("fanout.py")), "ask",
                      ASK + prompt, "--out", str(out), "--timeout", "300"],
                     start_new_session=True, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    t0 = time.time(); deadline = t0 + CAP; seen = {}
    while time.time() < deadline and not (out / "DONE").exists():
        time.sleep(0.5)
        for f in out.glob("*.json") if out.exists() else []:
            if f.name not in seen:
                r = json.loads(f.read_text() or "{}")
                seen[f.name] = r
                if r.get("ok"):
                    deadline = min(deadline, time.time() + GRACE)
    notes = consensus([r for r in seen.values() if r.get("ok") and not GENERIC.search(r["text"][:400])
                       and len(TOOLCALL.findall(r["text"][:600])) < 2
                       and r["text"].strip().upper().rstrip(".") != "NONE"])
    if notes:
        ctx = (f"Free-model helper notes (most-agreed first): {len(notes)} free models answered within {time.time() - t0:.0f}s (all keyless "
               f"cloud models + local Ollama were asked at once; later answers keep arriving in {out}/ALL.md). Unverified "
               "and weaker than you: use what checks out. For bulk work: tools/fanout.py map \"instruction\" FILE... "
               "splits files across every free model in parallel.\n\n"
               + "\n\n".join(f"### {r['model']} ({r['secs']}s, agreement {r['agree']:.2f})\n{r['text'][:CHARS]}" for r in notes[:KEEP]))
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": ctx}}), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
