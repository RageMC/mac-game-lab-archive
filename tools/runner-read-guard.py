#!/usr/bin/env python3
"""PreToolUse hook for runner runs only (tools/runner-settings.json): RULES.md says bulk reading must go to the free local
model, but 0 of 29 runs on Oct 30-31 used it. Blocks reads of big text files (>5 KB) unless the output is a short window:
Read (without a <=400-line limit), and bash readers (cat, sed, head, tail, less, awk, nl, ...) in any pipeline stage,
including `cat F | head` and `sed -n 1,900p < F`. Narrow windows (head -n 40, sed -n 10,50p, Read limit 400) pass.
Exit 2 = block, stderr goes to the model. runner.py imports bash_reads() to audit each run."""
import json, os, re, shlex, sys, time

BIG = 5_000  # bytes; runner.py counts reads of files this size as "big reads"
NARROW = 200  # lines a bash reader may print and still pass
NARROW_BYTES = 4000  # bytes head -c / tail -c may print and still pass (below BIG = 5 KB, so it cannot be a big read)
SKIP = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".ipynb")
READ_VERBS = {"cat", "less", "more", "head", "tail", "sed", "awk", "nl", "tac", "bat", "xxd", "strings"}
VALUE_OPTS = {"head": {"-n", "-c"}, "tail": {"-n", "-c"}, "sed": {"-e", "-f"}, "awk": {"-f", "-F", "-v"}}
LOG = os.path.expanduser("~/claude-queue/logs/read-guard.log")


def big(path, cwd=None):
    path = os.path.expanduser(os.path.expandvars(str(path).strip("'\"")))
    if cwd and not os.path.isabs(path):
        path = os.path.join(cwd, path)
    if path.lower().endswith(SKIP) or not os.path.isfile(path):
        return None
    size = os.path.getsize(path)
    return (path, size) if size > BIG else None


def narrow(verb, args):
    """True when the reader prints only a short window (head -n 40, sed -n 10,50p)."""
    if verb in ("head", "tail"):
        for i, a in enumerate(args):
            if a == "-n" and i + 1 < len(args) and args[i + 1].isdigit():
                return int(args[i + 1]) <= NARROW
            if a == "-c" and i + 1 < len(args) and args[i + 1].isdigit():
                return int(args[i + 1]) <= NARROW_BYTES
            m = re.fullmatch(r"-n(\d+)|-(\d+)", a)
            if m:
                return int(m.group(1) or m.group(2)) <= NARROW
            m = re.fullmatch(r"-c(\d+)", a)
            if m:
                return int(m.group(1)) <= NARROW_BYTES
        return False
    if verb == "sed":
        scripts = [args[i + 1] for i, a in enumerate(args[:-1]) if a == "-e"]
        pos = [a for a in args if not a.startswith("-")]
        script = scripts[0] if scripts else (pos[0] if pos else "")
        m = re.fullmatch(r"(\d+)(?:,(\d+))?p", script)
        if m:
            a = int(m.group(1))
            return int(m.group(2) or a) - a + 1 <= NARROW
    return False


def stage_files(verb, args):
    """File operands of one reader command (stdin-only commands give none)."""
    files, skip = [], False
    for a in args:
        if skip:
            skip = False
            continue
        if a in VALUE_OPTS.get(verb, ()):
            skip = True
            continue
        if not a.startswith("-"):
            files.append(a)
    if verb in ("sed", "awk") and not any(a in VALUE_OPTS.get(verb, ()) for a in args):
        files = files[1:]  # first operand is the script/program
    return files


def bash_reads(command):
    """[(verb, path, narrow)] for every file a bash command reads through a reader verb."""
    out = []
    for seg in re.split(r"&&|\|\||;|\n", command):
        for stage in seg.split("|"):
            try:
                toks = shlex.split(stage)
            except ValueError:
                toks = stage.split()
            if not toks:
                continue
            verb = os.path.basename(toks[0])
            if verb not in READ_VERBS or any(re.fullmatch(r"-[a-zA-Z]*i\S*", t) for t in toks[1:]):
                continue  # sed -i / awk -i edit in place: a write, not a read
            args, files, i = [], [], 1
            while i < len(toks):  # redirections: `< FILE` reads, `> FILE` writes (ignored)
                t = toks[i]
                if t in (">", ">>") or re.match(r"\d*>", t):
                    i += 2 if t in (">", ">>") else 1
                    continue
                if t == "<" and i + 1 < len(toks):
                    files.append(toks[i + 1])
                    i += 2
                    continue
                if t.startswith("<") and len(t) > 1:
                    files.append(t[1:])
                else:
                    args.append(t)
                i += 1
            ok = narrow(verb, args)
            files += stage_files(verb, args)
            out += [(verb, f, ok) for f in files]
    return out


# Attaching to another process (lldb, sample, vmmap...) makes macOS show a "Developer Tools Access ... Enter your
# password" dialog that only the user can answer; on 2026-11-07 a DD2 deep dive's lldb/sample calls left two such
# dialogs up and the next run marked the pinned game "blocked on the user". Blocked in code; winedbg / Wine +seh
# logs / proxy exception logging work without a password.
# Command position only, no quotes/parens in the path prefix: prose like '"lldb/sample calls' in a heredoc or the
# regex text itself must not match (false positives seen 2026-11-07).
ATTACH = re.compile(r"(?:^|[;&|`\n]|\$\()\s*(?:sudo\s+|timeout\s+\S+\s+|nohup\s+|exec\s+|xcrun\s+|arch\s+-\S+\s+"
                    r"|env\s+(?:\S+=\S*\s+)*)*(?:[\w.~/-]*/)?(lldb|debugserver|sample|vmmap|spindump|leaks|heap|dtruss"
                    r"|dtrace|footprint|xctrace|gdb|malloc_history)(?=\s|$|;)", re.M)


def attach_tool(cmd):
    m = ATTACH.search(cmd or "")
    return m.group(1) if m else None


def block(path, size, how):
    d, name = os.path.dirname(path), os.path.basename(path)
    with open(LOG, "a") as f:
        f.write(f"{time.strftime('%F %T')} blocked {how} {path} {size}\n")
    sys.stderr.write(
        f"Blocked: {path} is {size // 1024} KB. Big reads go to the free models (RULES.md). Run\n"
        f"  python3 ~/claude-queue/tools/fanout.py map \"<what you need from {name}>\" {path}   (then read <out>/BEST.md)\n"
        f"or for a search across files: ~/.local/bin/la-cloud --new --json -C {d} --allow-tool read_file,list_dir,grep,glob "
        f"--deny-tool bash \"<what you need from {name}>\"\n"
        "and use its answer, then check key facts with grep, or a narrow read (head -n 40, sed -n 10,50p, Read offset + limit <= 400).\n")
    sys.exit(2)


def main():
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return
    tool, inp = ev.get("tool_name"), ev.get("tool_input") or {}
    if tool == "Read":
        hit = big(str(inp.get("file_path", "")))
        if hit and not (inp.get("limit") and int(inp.get("limit")) <= 400):
            block(*hit, "Read")
    elif tool == "Bash":
        t = attach_tool(str(inp.get("command", "")))
        if t:
            with open(LOG, "a") as f:
                f.write(f"{time.strftime('%F %T')} blocked attach {t}\n")
            sys.stderr.write(f"Blocked: '{t}' attaches to another process, which makes macOS ask the user for their password "
                             "(Developer Tools Access); nobody can answer it. Use winedbg, WINEDEBUG=+seh,+loaddll logs, the "
                             "proxy exception logging, or static analysis (Ghidra/r2/objdump) instead.\n")
            sys.exit(2)
        for verb, path, ok in bash_reads(str(inp.get("command", ""))):
            hit = None if ok else big(path)
            if hit:
                block(*hit, verb)


if __name__ == "__main__":
    main()
