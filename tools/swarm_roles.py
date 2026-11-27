#!/usr/bin/env python3
"""Fixed output document per swarm role (MetaGPT idea) + score-based variant selection (AFlow idea), user 2026-11-07.

Each role declares the exact fields of one output row. contract(role) is the prompt text that demands it, normalize()
re-reads the model's file and keeps only rows that have every required field (a URL where the schema says url), and
returns a score = valid rows / non-empty rows. Rendered rows stay '- a | b | c | d' / '- fact (source URL, ...)' so the
supervisor and verify-findings.py parse them unchanged.
Variants: a few prompt-style hints per role; pick() is epsilon-greedy on the mean score kept in
lab/swarm-self/variants.json; record() updates it. Selection by score, not by model judgment. Python 3.9 safe."""
import json, random, re, time
from pathlib import Path

Q = Path.home() / "claude-queue"
REG = Q / "lab/swarm-self/variants.json"
URL = re.compile(r"https?://[^\s|)]+")

# role -> (separator style, fields). 'url' fields must hold a URL; 'enum:a/b/c' fields must be one of those.
ROLES = {
    "speedhunt": ("pipe", [("idea", "what to adopt"), ("why", "why it speeds THIS system"), ("url", "source URL"),
                           ("effort", "enum:small/medium/large")]),
    "self_research": ("pipe", [("idea", "what to adopt/change"), ("why", "why it helps this system"), ("url", "source URL"),
                               ("effort", "enum:small/medium/large")]),
    "game_research": ("fact", [("fact", "one fact: exact setting, env var, launch option or version"),
                               ("url", "source URL"), ("worked", "enum:yes/no/unknown")]),
}
VARIANTS = {
    "speedhunt": ["", "Prefer GitHub repos with recent commits and a README showing a benchmark.",
                  "Prefer forum threads and issues where someone reports a measured result."],
    "self_research": ["", "Prefer concrete code or config changes over general advice.",
                      "Prefer ideas with a measured result in the source."],
    "game_research": ["", "Prefer reports from M-series Macs with the exact macOS and wrapper version.",
                      "Prefer GitHub issues and commits over forum chatter."],
}


def contract(role, variant=0):
    style, fields = ROLES[role]
    names = [f for f, _ in fields]
    if style == "pipe":
        row = "- " + " | ".join("<%s>" % d.replace("enum:", "") for _, d in fields)
    else:
        row = "- <%s> (source <URL>, worked <yes/no/unknown>)" % fields[0][1]
    return ("OUTPUT DOCUMENT (fixed schema, rows missing a field are discarded): one row per finding, exactly `%s`. Fields: %s. "
            "%s" % (row, ", ".join(names), VARIANTS[role][variant]))


def _ok(role, line):
    style, fields = ROLES[role]
    if not line.startswith("- "):
        return False
    if style == "pipe":
        parts = [x.strip() for x in line[2:].split("|")]
        # 2026-11-17 oversee: models often merge the two leading free-text fields ("idea - why | url | effort");
        # the 11:58 self_research round (6 good rows) was dropped for that, though URL and enum were fine.
        if (len(parts) == len(fields) - 1 and len(fields) >= 3 and len(parts[0]) >= 40
                and not any(n == "url" or d.startswith("enum:") for n, d in fields[:2])):
            parts = [parts[0]] + parts
        if len(parts) != len(fields) or not all(parts):
            return False
        for (n, d), v in zip(fields, parts):
            if n == "url" and not URL.search(v):
                return False
            if d.startswith("enum:") and v.lower().strip(".") not in d[5:].split("/"):
                return False
        return True
    return bool(URL.search(line)) and len(line) > 30


def normalize(role, text):
    """-> (kept text, score in 0..1). 'nothing useful' passes through with score 0.5 (honest empty round)."""
    lines = [l.strip() for l in text.splitlines() if l.strip().startswith("- ")]
    if not lines:
        return text, 0.5 if "nothing useful" in text.lower()[:200] else 0.0
    good = [l for l in lines if _ok(role, l)]
    return "\n".join(good), len(good) / float(len(lines))


def _load():
    try:
        return json.loads(REG.read_text())
    except Exception:
        return {}


def pick(role, eps=0.2):
    reg = _load().get(role, {})
    n = len(VARIANTS[role])
    if random.random() < eps or not reg:
        return random.randrange(n)
    return max(range(n), key=lambda i: (reg.get(str(i), {}).get("sum", 0.5) + 0.5) / (reg.get(str(i), {}).get("n", 0) + 1))


def record(role, variant, score):
    reg = _load()
    r = reg.setdefault(role, {}).setdefault(str(variant), {"n": 0, "sum": 0.0})
    r["n"] += 1
    r["sum"] = round(r["sum"] + score, 3)
    r["last"] = time.strftime("%Y-%m-%d %H:%M")
    REG.parent.mkdir(parents=True, exist_ok=True)
    REG.write_text(json.dumps(reg, indent=1))


if __name__ == "__main__":
    for r in ROLES:
        print(r, "->", contract(r, 1))
    t = "- a | b | https://x.org | small\n- bad row\n- c | d | no url | large"
    print(normalize("speedhunt", t))
