#!/usr/bin/env python3
"""LLM-Wiki layer over knowledge/ (Karpathy "LLM Wiki" gist + kepano's vault; user request 2026-11-07).

knowledge/*.md dumps stay IMMUTABLE (raw sources). knowledge/wiki/<slug>.md = one living page per entity/concept:
frontmatter (type, aliases, tools, games, status, updated, sources) + "## Current" (best understanding, every bullet
ends with (src: dump-or-url)) + "## Superseded" (old claims, kept) + "## Sources". Plus wiki/index.md (one line per
page), wiki/log.md (chronological), wiki/LINT.md (daily health check), wiki/REVIEW.md (contradictions for Claude).

  wiki.py reindex                 rebuild index.md from page frontmatter
  wiki.py ingest [FILE...]        update affected pages from new/changed dumps (all changed ones when no FILE).
                                  Free models draft; every new fact needs a verbatim quote that fanout.ground
                                  verifies against the dump; unverifiable supersessions go to REVIEW.md, not the page.
  wiki.py lint [--llm]            deterministic checks (+ free-model contradiction scan) -> LINT.md
  wiki.py seed SLUG ...           (re)compile a page from its dumps with fanout map (SLUG 'all' = every ENTITIES entry)
  wiki.py ctx NAME...             print the Current sections for the given pages/appids/aliases (for prompts); --tokens
  wiki.py fileback TITLE FILE     file a good answer as a wiki page (type concept) with sources from the text
  wiki.py crosslink               fill tools/games frontmatter + Related links from alias mentions
  wiki.py find TERM               pages whose slug/alias matches TERM
Python 3.9 compatible (hooks run /usr/bin/python3).
"""
import json, os, re, subprocess, sys, time
from pathlib import Path

Q = Path.home() / "claude-queue"
KB = Q / "knowledge"
W = KB / "wiki"
STATE = W / ".state.json"
STATUSES = ("working", "partial", "broken", "blocked-user", "unknown")
TYPES = ("tool", "problem", "game", "concept")
sys.path.insert(0, str(Q / "tools"))

# Seed spec: slug -> (type, title, aliases, extra source files, status)
ENTITIES = {
    "dragons-dogma-2": ("game", "Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game", ["dragon's dogma 2", "dragons dogma 2", "dd2", "2054970"],
                        ["lab/2054970/APPROACHES.md", "lab/2054970/RESEARCH.md"], "broken"),
    "mullion": ("tool", "Mullion (DXMT fork with D3D12)", ["mullion"], [], "partial"),
    "d3dmetal": ("tool", "D3DMetal / GPTK", ["d3dmetal", "gptk", "game porting toolkit"], [], "partial"),
    "dxmt": ("tool", "DXMT (D3D10/11 -> Metal)", ["dxmt"], [], "partial"),
    "moltenvk": ("tool", "MoltenVK (Vulkan -> Metal)", ["moltenvk"], [], "partial"),
    "fex": ("tool", "FEX-Emu on macOS", ["fex-emu", "fex ", "fex-"], [], "partial"),
    "rosetta": ("tool", "Rosetta 2 (x86_64 on Apple Silicon)", ["rosetta"], [], "partial"),
    "notproton": ("tool", "NotProton (Steam compat tool for macOS)", ["notproton"], [], "partial"),
    "crossover": ("tool", "CrossOver / CrossOver Preview", ["crossover", "cx 2", "cxpreview"], [], "partial"),
    "i64-atomics-apple7": ("problem", "64-bit atomics on Apple7 (M1) GPUs", ["i64 atomic", "int64 atomic", "64-bit atomic", "atomic_ulong", "apple7"], [], "unknown"),
    "cursor-hiding": ("problem", "Cursor hiding / capture problems under Wine on macOS", ["cursor", "mouse pointer", "showcursor"], ["tasks-held/20261106-1355-cursor-and-update-survival.md", "knowledge/lab-coexistence-mode.md", "knowledge/uncork-cs2-mouse-pacing.md"], "unknown"),
    "shader-compile": ("problem", "Shader compilation stalls and caches (D3DMetal/DXMT/Mullion)", ["compiling shaders", "shader compil", "pipeline cache", "shader cache", "pso"], [], "unknown"),
    "anti-cheat": ("problem", "Anti-cheat on Mac/Wine (EAC, BattlEye, ...)", ["anti-cheat", "anticheat", "easy anti-cheat", "battleye", "eac"], [], "unknown"),
}

_FM = re.compile(r"\A---\n(.*?)\n---\n?", re.S)


# ---------- page I/O ----------
def parse(path):
    text = Path(path).read_text(errors="replace")
    m = _FM.match(text)
    fm, body = {}, text
    if m:
        body = text[m.end():]
        for line in m.group(1).splitlines():
            if ":" not in line:
                continue
            k, v = line.split(":", 1)
            v = v.strip()
            if v.startswith("["):
                try:
                    v = json.loads(v)
                except Exception:
                    v = [x.strip().strip("\"'") for x in v.strip("[]").split(",") if x.strip()]
            fm[k.strip()] = v
    return fm, body


def dump_fm(fm):
    out = ["---"]
    for k in ("type", "title", "aliases", "tools", "games", "status", "origin", "updated", "sources"):
        if k in fm:
            v = fm[k]
            out.append("%s: %s" % (k, json.dumps(v, ensure_ascii=False) if isinstance(v, list) else v))
    out.append("---")
    return "\n".join(out) + "\n"


def sections(body):
    """-> dict name -> text for the ## sections, plus '' for the preamble."""
    parts, cur, buf = {}, "", []
    for line in body.splitlines():
        if line.startswith("## "):
            parts[cur] = "\n".join(buf).strip("\n")
            cur, buf = line[3:].strip(), []
        else:
            buf.append(line)
    parts[cur] = "\n".join(buf).strip("\n")
    return parts


def render(title, secs):
    out = ["# " + title, ""]
    for name in ("Current", "Superseded", "Sources"):
        out += ["## " + name, secs.get(name, "").strip() or "- (none yet)", ""]
    return "\n".join(out)


def write_page(slug, fm, title, secs):
    fm["updated"] = time.strftime("%Y-%m-%d")
    W.mkdir(parents=True, exist_ok=True)
    (W / (slug + ".md")).write_text(dump_fm(fm) + render(title, secs))


def pages():
    return sorted(p for p in W.glob("*.md") if p.name not in ("index.md", "log.md", "LINT.md", "REVIEW.md", "REVIEW-ARCHIVE.md", "REVIEW-done.md"))


def log(kind, msg):
    W.mkdir(parents=True, exist_ok=True)
    lg = W / "log.md"
    if not lg.exists():
        lg.write_text("# Wiki log (append-only; grep '^## \\[' log.md | tail)\n\n")
    with open(lg, "a") as f:
        f.write("## [%s] %s | %s\n" % (time.strftime("%Y-%m-%d %H:%M"), kind, msg))


def load_state():
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {"ingested": {}}


def dumps():
    return sorted(KB.glob("*.md"))


def rel(p):
    try:
        return str(Path(p).resolve().relative_to(Q))
    except Exception:
        return str(p)


# ---------- reindex ----------
def reindex():
    lines = ["# Wiki index (one line per page; read this first, then open only the pages you need)", ""]
    by = {}
    for p in pages():
        fm, body = parse(p)
        by.setdefault(fm.get("type", "?"), []).append((p, fm))
    for t in sorted(by):
        lines += ["## " + t, ""]
        for p, fm in by[t]:
            cur = sections(parse(p)[1]).get("Current", "")
            n = len([l for l in cur.splitlines() if l.strip().startswith("- ")])
            lines.append("- [[%s]] - %s - status: %s - updated %s - %d facts" % (
                p.stem, fm.get("title", p.stem), fm.get("status", "?"), fm.get("updated", "?"), n))
        lines.append("")
    (W / "index.md").write_text("\n".join(lines))
    return len(pages())


# ---------- matching dumps to pages ----------
def page_aliases(fm, slug):
    al = fm.get("aliases") or []
    if isinstance(al, str):
        al = [al]
    return [a.lower() for a in al] + [slug.replace("-", " ")]


def mentions(text, aliases):
    t = text.lower()
    return sum(t.count(a) for a in aliases if a)


def affected_pages(dump_text, dump_name):
    out = []
    for p in pages():
        fm, _ = parse(p)
        al = page_aliases(fm, p.stem)
        n = mentions(dump_text, al) + (5 if any(a in dump_name.lower() for a in al) else 0)
        if n >= 3:
            out.append((n, p))
    return [p for _, p in sorted(out, reverse=True)[:3]]


# ---------- ingest ----------
INGEST_PROMPT = """You maintain one wiki page about "{title}". Below: its current facts, then a NEW SOURCE document.
Output only lines of these two kinds (nothing else; reply exactly NONE if the source adds nothing about "{title}"):
NEW: <one self-contained fact, version/date/numbers kept> "<exact quote copied from the SOURCE>"
SUPERSEDES: <first 40+ characters of the current fact this source contradicts or replaces, copied exactly> => <new fact> "<exact quote copied from the SOURCE>"
Rules: at most 8 lines; only facts that matter for running Windows games on this M1 Max Mac; no fact already in the page;
quotes must be verbatim from the SOURCE and at least 6 characters.

CURRENT FACTS:
{current}

NEW SOURCE ({name}):
{source}
"""


def ask_model(prompt, n=1500):
    import llm
    return llm.ask(prompt, n=n)[0]


def _grounded(fact, quote, src_text):
    """True when fanout.ground keeps '- fact "quote"' (quote verbatim in the source, numbers outside quotes in the source)."""
    import fanout
    if not quote:
        return False
    kept, ok, _ = fanout.ground('- %s "%s"' % (fact, quote), src_text)
    return ok == 1


def apply_lines(slug, text, src_text, src_name):
    """Returns (added, superseded, review). Only the NEW fact + its quote are grounded against the source; the OLD half of a
    SUPERSEDES line is matched against the page (its numbers/hashes are not in the new source). Anything not verifiable is
    sent to REVIEW.md for Claude, never silently dropped."""
    import fanout
    p = W / (slug + ".md")
    fm, body = parse(p)
    secs = sections(body)
    title = fm.get("title", slug)
    cur = secs.get("Current", "")
    added = sup = 0
    review = []
    today = time.strftime("%Y-%m-%d")
    for line in text.splitlines():
        line = line.strip()
        if not (line.startswith("NEW:") or line.startswith("SUPERSEDES:")):
            continue
        m = fanout._QUOTE.search(line)
        quote = m.group(1) if m else ""
        rest = line.replace(m.group(0), "").strip() if m else line
        if line.startswith("NEW:"):
            fact = rest[4:].strip()
            if fact and fact[:40] not in cur and _grounded(fact, quote, src_text):
                cur += "\n- %s (src: %s)" % (fact, src_name)
                added += 1
        else:
            try:
                old, new = rest[len("SUPERSEDES:"):].split("=>", 1)
            except ValueError:
                continue
            old, new = old.strip(), new.strip()
            hit = next((l for l in cur.splitlines() if l.strip().startswith("- ") and old[:40] in l), None)
            if hit and _grounded(new, quote, src_text):
                cur = cur.replace(hit, "- %s (src: %s)" % (new, src_name))
                secs["Superseded"] = (secs.get("Superseded", "").replace("- (none yet)", "").rstrip()
                                      + "\n%s - superseded %s by %s" % (hit, today, src_name)).strip()
                sup += 1
            elif old[:60].lower() not in new.lower():  # 2026-11-15 oversee: restatements (same text + junk) were REVIEW noise
                review.append("[%s] %s: %s may supersede \"%s\" -> %s (%s)" % (
                    today, slug, src_name, old[:80], new[:200], "no matching fact on the page" if not hit else "quote not verified"))
    if added or sup:
        secs["Current"] = cur.replace("- (none yet)", "").strip("\n")
        s_ = secs.get("Sources", "").replace("- (none yet)", "")
        srcs = fm.get("sources") or []
        if src_name not in srcs:
            srcs.append(src_name)
            s_ = (s_ + "\n- %s" % src_name).strip()
        fm["sources"] = srcs
        secs["Sources"] = s_
        write_page(slug, fm, title, secs)
    return added, sup, review


SPLIT_AT, SPLIT_TO = 8000, 7000


def split_overflow(slug):
    """2026-11-17 oversee: the 11-17 hand split of 6 TOO BIG pages grew back within 3 h (ingest only appends). When a
    page body passes SPLIT_AT, move its Superseded bullets, then its oldest Current bullets (top first), verbatim with
    their (src:) links, into <slug>-archive[-N].md until the body is under SPLIT_TO. Pointer lines stay on the page.
    Archive pages are never split themselves; a full archive rolls over to the next number."""
    if re.search(r"-archive(-\d+)?$", slug):
        return 0
    p = W / (slug + ".md")
    if not p.exists():
        return 0
    fm, body = parse(p)
    if len(body) <= SPLIT_AT:
        return 0
    secs = sections(body)
    is_ptr = lambda l: "-archive]]" in l
    sup = [l for l in secs.get("Superseded", "").splitlines() if l.startswith("- ") and not is_ptr(l) and "(none yet)" not in l]
    cur = secs.get("Current", "").splitlines()
    moved_sup, moved_cur = [], []
    def size():
        return len(render(fm.get("title", slug), secs))
    if sup:
        moved_sup = sup
        keep = [l for l in secs.get("Superseded", "").splitlines() if l not in sup]
        secs["Superseded"] = "\n".join(keep).strip()
    while size() > SPLIT_TO:
        i = next((k for k, l in enumerate(cur) if l.startswith("- ") and not is_ptr(l)), None)
        if i is None or sum(1 for l in cur if l.startswith("- ") and not is_ptr(l)) <= 5:
            break  # keep at least 5 live facts on the page
        moved_cur.append(cur.pop(i))
        secs["Current"] = "\n".join(cur).strip()
    if not (moved_sup or moved_cur):
        return 0
    add = sum(len(l) + 1 for l in moved_cur + moved_sup)
    n = 1
    while True:  # first archive with room for this batch (an archive must stay under the TOO BIG line too)
        an = "%s-archive%s" % (slug, "" if n == 1 else "-%d" % n)
        ap = W / (an + ".md")
        if not ap.exists() or len(parse(ap)[1]) + add < SPLIT_AT:
            break
        n += 1
    ptr = "- Older facts and superseded claims moved to [[%s]] (src: knowledge/wiki/%s.md)" % (an, an)
    if "[[%s]]" % an not in secs.get("Current", ""):
        secs["Current"] = (secs.get("Current", "").rstrip() + "\n" + ptr).strip()
    if ap.exists():
        afm, abody = parse(ap)
        asecs = sections(abody)
    else:
        afm = {"type": fm.get("type", "tool"), "title": "\"Archive %d of %s (superseded and overflow)\"" % (n, slug),
               "aliases": [], "tools": fm.get("tools") or [], "games": fm.get("games") or [], "status": fm.get("status", "unknown"),
               "sources": []}
        asecs = {"Current": "", "Superseded": "", "Sources": "- Main page: [[%s]]" % slug}
    for key, lines in (("Current", moved_cur), ("Superseded", moved_sup)):
        if lines:
            asecs[key] = (asecs.get(key, "").replace("- (none yet)", "").rstrip() + "\n" + "\n".join(lines)).strip()
    srcs = afm.get("sources") or []
    for l in moved_cur + moved_sup:
        for s in re.findall(r"\(src: ([^)]+)\)", l):
            for s1 in [x.strip() for x in s.split(",") if x.strip()]:
                if s1 not in srcs:
                    srcs.append(s1)
    afm["sources"] = srcs
    write_page(an, afm, afm.get("title", an), asecs)
    write_page(slug, fm, fm.get("title", slug), secs)
    log("split", "%s -> %s (%d current, %d superseded moved)" % (slug, an, len(moved_cur), len(moved_sup)))
    return len(moved_cur) + len(moved_sup)


APPEND_FILES = ("lab/*/SWARM.md", "lab/*/RESEARCH.md", "lab/*/APPROACHES.md", "inbox/SWARM-SELF.md", "inbox/SPEEDUP-VERIFIED.md")


def pending_chunks(st, limit):
    """[(name, text, key, new_state)]: changed dumps (whole file) and the NEW bytes of append-only run/swarm files."""
    out = []
    for d in dumps():
        if st["ingested"].get(d.name, 0) < d.stat().st_mtime - 1:
            out.append((d.name, d.read_text(errors="replace")[:14000], ("i", d.name), time.time()))
    for pat in APPEND_FILES:
        for f in sorted(Q.glob(pat)):
            size, off = f.stat().st_size, st.setdefault("offsets", {}).get(rel(f), 0)
            if off > size:
                off = 0  # file was rewritten
            if size - off < 400:
                continue
            raw = f.read_bytes()[off:off + 14000]
            out.append((rel(f), raw.decode("utf-8", "replace"), ("o", rel(f)), off + len(raw)))
    return out[:limit]


def ingest(files):
    st = load_state()
    if files:
        todo = [(Path(f).name, Path(f).read_text(errors="replace")[:14000], ("i", Path(f).name), time.time()) for f in files]
    else:
        todo = pending_chunks(st, int(os.environ.get("WIKI_INGEST_MAX", "4")))
    review = []
    tot = [0, 0]
    for name, text, key, newstate in todo:
        for p in affected_pages(text, name):
            fm, body = parse(p)
            cur = sections(body).get("Current", "")[:5000]
            try:
                ans = ask_model(INGEST_PROMPT.format(title=fm.get("title", p.stem), current=cur or "(empty)", name=name, source=text))
            except Exception as e:
                print("ingest: model failed for %s -> %s: %s" % (name, p.stem, str(e)[:100]))
                continue
            a, s_, r = apply_lines(p.stem, ans, text, name)
            tot[0] += a; tot[1] += s_; review += r
            if a or s_:
                log("ingest", "%s -> %s (+%d new, %d superseded)" % (name, p.stem, a, s_))
        if key[0] == "i":
            st["ingested"][key[1]] = newstate
        else:
            st.setdefault("offsets", {})[key[1]] = newstate
        STATE.write_text(json.dumps(st))
    for _p in pages():  # 2026-11-17 oversee: keep pages under the lint TOO BIG line automatically
        split_overflow(_p.stem)
    if review:
        with open(W / "REVIEW.md", "a") as f:
            f.write("\n".join("- " + r for r in review) + "\n")
    crosslink()
    reindex()
    print("ingest: %d chunks, +%d facts, %d superseded, %d for review" % (len(todo), tot[0], tot[1], len(review)))


def crosslink():
    """Fill frontmatter tools/games and a 'Related: [[x]]' line in Sources from alias mentions in each page's Current."""
    ps = [(p, parse(p)) for p in pages()]
    for p, (fm, body) in ps:
        secs = sections(body)
        cur = secs.get("Current", "").lower()
        rel_, tl, gm = [], [], []
        for q, (fm2, _) in ps:
            if q.stem == p.stem:
                continue
            al = [a for a in page_aliases(fm2, q.stem) if len(a) >= 4 and a not in ("fex ", "fex-")]
            if mentions(cur, al) >= 2:
                rel_.append(q.stem)
                (gm if fm2.get("type") == "game" else tl if fm2.get("type") == "tool" else []).append(q.stem)
        if not rel_:
            continue
        keep = [l for l in secs.get("Sources", "").splitlines() if not l.startswith("Related:")]
        secs["Sources"] = "\n".join(keep + ["Related: " + " ".join("[[%s]]" % r for r in rel_)])
        fm["tools"], fm["games"] = tl, gm
        newtxt = dump_fm(fm) + render(fm.get("title", p.stem), secs)
        if newtxt != p.read_text():
            p.write_text(newtxt)  # keeps `updated`: crosslinking is not new knowledge


# ---------- lint ----------
def park_review(days=2):
    """2026-11-10 oversee: REVIEW.md reached 58 items (all free-model supersessions whose quote could not be verified) and
    nothing drained it. Unverified items older than `days` move to REVIEW-ARCHIVE.md (kept, not dropped): the queue drains."""
    f = W / "REVIEW.md"
    if not f.exists():
        return 0
    cut = time.strftime("%Y-%m-%d", time.localtime(time.time() - days * 86400))
    keep, old = [], []
    for l in f.read_text().splitlines():
        m = re.match(r"- \[(\d{4}-\d{2}-\d{2})\]", l)
        unverified = "(quote not verified)" in l or "(no matching fact on the page)" in l
        (old if m and m.group(1) < cut and unverified else keep).append(l)
    if old:
        with open(W / "REVIEW-done.md", "a") as a:  # decision: quote never verified -> claim not applied, old fact kept
            a.write("\n".join("[%s] DROPPED-UNVERIFIED " % time.strftime("%Y-%m-%d") + l for l in old) + "\n")
        f.write_text("\n".join(keep) + ("\n" if keep else ""))
    return len(old)


def backlink(slug):
    """2026-11-17 oversee: fileback pages had no inbound [[link]] (their only alias is the long title, which no page
    mentions), so lint listed them as ORPHAN forever. Add 'See also: [[slug]]' to the Sources of each page whose
    aliases this page's Current mentions >= 2 times (max 3, most mentions first)."""
    me = W / (slug + ".md")
    if not me.exists():
        return 0
    cur = sections(parse(me)[1]).get("Current", "").lower()
    hits = []
    for q in pages():
        if q.stem in (slug, "index", "log"):
            continue
        fm2 = parse(q)[0]
        al = [a for a in page_aliases(fm2, q.stem) if len(a) >= 4 and a not in ("fex ", "fex-")]
        n = mentions(cur, al)
        if n >= 2:
            hits.append((n, q))
    done = 0
    for _, q in sorted(hits, key=lambda h: -h[0])[:3]:
        fm2, body2 = parse(q)
        secs2 = sections(body2)
        if "[[%s]]" % slug in body2:
            continue
        secs2["Sources"] = (secs2.get("Sources", "").rstrip() + "\nSee also: [[%s]]" % slug).strip()
        q.write_text(dump_fm(fm2) + render(fm2.get("title", q.stem), secs2))
        done += 1
    if not hits and parse(me)[0].get("origin") == "fileback":
        done += hub_link(slug)
    return done


HUB = "lab-system-notes"


def hub_link(slug):
    """2026-11-17 18:30 oversee: fileback pages about the lab system itself (pool bugs, pause files) match no
    tool/game page, so backlink() found nothing and lint listed them ORPHAN forever. List them on one hub page that
    links back both ways (hub -> page, page -> hub), so neither is an orphan."""
    hub, me = W / (HUB + ".md"), W / (slug + ".md")
    fm, body = parse(me)
    if hub.exists():
        hfm, hbody = parse(hub)
        hsecs = sections(hbody)
    else:
        hfm = {"type": "concept", "title": "Lab system notes (hub)", "aliases": [], "tools": [], "games": [],
               "status": "working", "updated": time.strftime("%Y-%m-%d"), "sources": []}
        hsecs = {"Current": "", "Superseded": "", "Sources": ""}
    if "[[%s]]" % slug not in hbody if hub.exists() else True:
        hsecs["Current"] = (hsecs.get("Current", "").rstrip() + "\n- [[%s]]: %s (src: knowledge/wiki/%s.md)"
                            % (slug, fm.get("title", slug), slug)).strip()
        hfm["updated"] = time.strftime("%Y-%m-%d")
        hub.write_text(dump_fm(hfm) + render(hfm.get("title", HUB), hsecs))
    secs = sections(body)
    if "[[%s]]" % HUB not in body:
        secs["Sources"] = (secs.get("Sources", "").rstrip() + "\nSee also: [[%s]]" % HUB).strip()
        me.write_text(dump_fm(fm) + render(fm.get("title", slug), secs))
    return 1


def lint(use_llm=False):
    for _p in pages():  # back-link orphans first (deterministic, no model)
        if _p.stem not in ("index", "log") and not any("[[%s]]" % _p.stem in q.read_text(errors="ignore")
                                                        for q in pages() if q.stem not in (_p.stem, "index", "log")):
            backlink(_p.stem)
    # +1 day: free-model ingests and GitHub sources stamp UTC dates, which run ahead of local time after 19:00 EST
    out, today = [], time.strftime("%Y-%m-%d", time.localtime(time.time() + 86400))
    names = {p.stem for p in pages()}
    inbound = {n: 0 for n in names}
    cited = set()
    newest_dump = {}
    for p in pages():
        fm, body = parse(p)
        secs = sections(body)
        for k in ("type", "title", "status", "updated", "sources"):
            if k not in fm:
                out.append("- MISSING FRONTMATTER %s: [[%s]]" % (k, p.stem))
        if fm.get("status") not in STATUSES:
            out.append("- BAD STATUS %r: [[%s]] (allowed: %s)" % (fm.get("status"), p.stem, ", ".join(STATUSES)))
        if fm.get("type") not in TYPES:
            out.append("- BAD TYPE %r: [[%s]]" % (fm.get("type"), p.stem))
        if str(fm.get("updated", "")) > today:
            out.append("- FUTURE DATE updated=%s: [[%s]]" % (fm.get("updated"), p.stem))
        for dt in set(re.findall(r"\b(20\d\d-\d\d-\d\d)\b", body)):
            if dt > today:
                out.append("- FUTURE DATE %s inside [[%s]] (typo or bad source)" % (dt, p.stem))
        for l in re.findall(r"\[\[([^\]|#]+)", body):
            if l in names:
                inbound[l] += 1
            else:
                out.append("- BROKEN LINK [[%s]] in [[%s]] (missing page: create it)" % (l, p.stem))
        for s0 in (fm.get("sources") or []):
          for s in [x.strip() for x in str(s0).split(",") if x.strip()]:  # 2026-11-16: one entry may list several paths
            cited.add(s)
            if s.startswith("http") or s.startswith("query ") or " line ~" in s or s == "new source":
                continue  # not a file path: nothing to check
            if not (Q / s).exists() and not (KB / s).exists():
                out.append("- DEAD SOURCE %s in [[%s]]" % (s, p.stem))
        if "- (none yet)" in secs.get("Current", "(none yet)") and "(none yet)" in secs.get("Current", ""):
            out.append("- EMPTY PAGE [[%s]] -> gap: web search / seed" % p.stem)
        # stale: a dump newer than the page mentions the entity
        al = page_aliases(fm, p.stem)
        for d in dumps():
            if load_state()["ingested"].get(d.name, 0) < d.stat().st_mtime - 1 and mentions(d.read_text(errors="replace")[:20000], al) >= 3:
                newest_dump.setdefault(p.stem, []).append(d.name)
        if len(body) > 8000:
            out.append("- TOO BIG %d bytes: [[%s]] (compact: merge duplicate facts, move stale ones to Superseded)" % (len(body), p.stem))
        # 2026-11-11 oversee: "thread 0284 blocked by 0280" (a quoted Wine log) is not a game status: skip "blocked by"
        if re.search(r"\bblocked\b(?! by\b)", secs.get("Current", "").lower()) and fm.get("status") not in ("blocked-user",) and fm.get("type") == "game":
            out.append("- CHECK 'blocked' wording on game page [[%s]] (status=%s): 'blocked' is only for things outside our control" % (p.stem, fm.get("status")))
    for n, c in inbound.items():
        if c == 0 and n not in ("index",):
            out.append("- ORPHAN (no inbound [[link]]): [[%s]]" % n)
    for slug, ds in sorted(newest_dump.items()):
        out.append("- STALE [[%s]]: %d newer dump(s) mention it, changed since last ingest: %s" % (slug, len(ds), ", ".join(ds[:4])))
    uncovered = [d.name for d in dumps() if d.name not in {Path(c).name for c in cited} and d.name not in ("INDEX.md", "LOCAL-INDEX.md", "NEEDS-USER.md")]
    out.append("- COVERAGE: %d of %d dumps cited by no wiki page (compile candidates)" % (len(uncovered), len(dumps())))
    if use_llm:
        import fanout
        for p in pages():
            fm, body = parse(p)
            cur = sections(body).get("Current", "")
            if len(cur) < 300:
                continue
            try:
                ans = ask_model("Wiki page '%s'. List pairs of facts below that CONTRADICT each other (one line each: "
                                "A \"<exact quote>\" vs B \"<exact quote>\"). Reply exactly NONE if none.\n\n%s" % (p.stem, cur[:7000]))
            except Exception:
                continue
            kept, ok, _ = fanout.ground(ans, cur)
            for l in kept.splitlines():
                if l.strip() and l.strip().upper() != "NONE":
                    out.append("- CONTRADICTION? [[%s]] %s" % (p.stem, l.strip()[:300]))
    parked = park_review()
    if parked:
        out.append("- REVIEW.md: parked %d unverified item(s) older than 3 days in REVIEW-ARCHIVE.md" % parked)
    # fileback pages are filed answers, not open problems: no web-research gap for them
    gaps = [p.stem for p in pages() if parse(p)[0].get("status") == "unknown" and parse(p)[0].get("origin") != "fileback"]
    body = ("# Wiki lint (%s)\nSupervisor: act on these. STALE/CONTRADICTION/REVIEW.md items need a decision; gaps -> web search "
            "or a task in tasks/.\n\n%s\n\n## Gaps to research on the web\n%s\n\n## REVIEW.md open items: %d\n"
            % (time.strftime("%Y-%m-%d %H:%M"), "\n".join(out) or "- clean",
               "\n".join("- status unknown: [[%s]]" % g for g in gaps) or "- none",
               len((W / "REVIEW.md").read_text().splitlines()) if (W / "REVIEW.md").exists() else 0))
    (W / "LINT.md").write_text(body)
    log("lint", "%d findings" % len(out))
    print("lint: %d findings -> %s" % (len(out), W / "LINT.md"))


# ---------- seed ----------
SEED_INSTR = ("Facts about \"{title}\" for running Windows games on an Apple Silicon (M1 Max) Mac. At most 6 bullets, one "
              "self-contained fact each (versions, dates, numbers, env vars, issue/PR numbers kept), newest/current "
              "state first. Say 'does not work'/'fixed in' when the text says so. Skip history that no longer matters.")


def pick_dumps(aliases, extra, limit=9):
    scored = []
    for d in dumps():
        if d.name in ("INDEX.md", "LOCAL-INDEX.md", "NEEDS-USER.md"):
            continue
        t = d.read_text(errors="replace")[:24000]
        n = mentions(t, aliases) + (8 if any(a.strip() in d.name.lower() for a in aliases) else 0)
        if n >= 3:
            scored.append((n / (1 + len(t) / 30000.0), d))
    return [d for _, d in sorted(scored, reverse=True)[:limit]] + [Q / e for e in extra if (Q / e).exists()]


def mark_ingested(srcs):
    """Sources a page was compiled from count as ingested (else ingest re-adds paraphrased duplicates of them)."""
    st = load_state()
    for x in srcs:
        f = Q / x
        if not f.exists():
            continue
        if x.startswith("knowledge/") and "/" not in x[10:]:
            st["ingested"][f.name] = time.time()
        else:
            st.setdefault("offsets", {})[x] = f.stat().st_size
    STATE.write_text(json.dumps(st))


def seed(slug):
    typ, title, aliases, extra, status = ENTITIES[slug]
    files = pick_dumps(aliases, extra)
    if not files:
        print("seed %s: no dumps" % slug)
        return
    outdir = Path("/tmp/wiki-seed-" + slug)
    r = subprocess.run([sys.executable, str(Q / "tools/fanout.py"), "map", SEED_INSTR.format(title=title), "--out", str(outdir)]
                       + [str(f) for f in files], capture_output=True, text=True, timeout=600)
    best = outdir / "BEST.md"
    if not best.exists():
        print("seed %s: fanout failed: %s" % (slug, r.stderr[-200:]))
        return
    cur, srcs, sec = [], [], None
    for line in best.read_text().splitlines():
        m = re.match(r"## (\S+) \(", line)
        if m:
            sec = next((rel(f) for f in files if f.name == m.group(1)), m.group(1))
            continue
        s = line.strip()
        if sec and s.startswith(("- ", "* ")) and len(s) > 20:
            fact = re.sub(r"\s*\([^()]*?\"[^\"]{6,600}\"[^()]*?\)", "", s[2:])
            fact = re.sub(r"\s*\"[^\"]{20,600}\"\s*\)?\s*$", "", fact).strip().rstrip("(").strip()
            cur.append((sec, fact))
            if sec not in srcs:
                srcs.append(sec)
    # newest source first so the current state leads
    order = {rel(f): f.stat().st_mtime for f in files}
    cur.sort(key=lambda x: -order.get(x[0], 0))
    fm = {"type": typ, "title": title, "aliases": aliases, "tools": [], "games": [], "status": status, "sources": srcs}
    secs = {"Current": "\n".join("- %s (src: %s)" % (f, s) for s, f in cur),
            "Sources": "\n".join("- " + s for s in srcs)}
    # preserve an existing Superseded section
    old = W / (slug + ".md")
    if old.exists():
        secs["Superseded"] = sections(parse(old)[1]).get("Superseded", "")
    write_page(slug, fm, title, secs)
    mark_ingested(srcs)
    log("seed", "%s from %d dumps, %d facts" % (slug, len(files), len(cur)))
    print("seed %s: %d facts from %d dumps" % (slug, len(cur), len(files)))


# ---------- ctx / find / fileback ----------
def resolve(name):
    n = name.lower()
    for p in pages():
        fm, _ = parse(p)
        if p.stem == n or n in page_aliases(fm, p.stem):
            return p
    return None


def ctx(names, tokens=False):
    out, seen, todo = [], set(), list(names)
    while todo:
        nm = todo.pop(0)
        p = resolve(nm)
        if not p or p.stem in seen:
            continue
        seen.add(p.stem)
        if len(seen) == 1:  # the first page's linked tools come along (game page -> its tools)
            todo += list(parse(p)[0].get("tools") or [])
        fm, body = parse(p)
        out.append("### wiki/%s (status: %s, updated %s)\n%s\nSources: %s" % (
            p.stem, fm.get("status"), fm.get("updated"), (sections(body).get("Current", "") if len(seen) == 1 or names and nm in names else sections(body).get("Current", "")[:2500]),
            ", ".join((fm.get("sources") or [])[:5])))
    txt = "\n\n".join(out)
    print(txt)
    if tokens:
        sys.stderr.write("~%d tokens (chars/4)\n" % (len(txt) // 4))


def fileback(title, file):
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60]
    text = Path(file).read_text(errors="replace")
    srcs = sorted(set(re.findall(r"https?://[^\s)\]>\"]+", text) + re.findall(r"knowledge/[\w.-]+\.md", text)))
    facts = [l.strip() for l in text.splitlines() if l.strip().startswith(("- ", "* "))][:30] or [l for l in text.splitlines() if l.strip()][:15]
    fm = {"type": "concept", "title": title, "aliases": [title.lower()], "tools": [], "games": [], "status": "unknown", "origin": "fileback", "sources": srcs}
    secs = {"Current": "\n".join("- %s (src: query %s)" % (f.lstrip("-* ").strip(), time.strftime("%Y-%m-%d")) for f in facts),
            "Sources": "\n".join("- " + s for s in srcs)}
    write_page(slug, fm, title, secs)
    log("fileback", slug)
    backlink(slug)
    reindex()
    print("filed wiki/%s.md" % slug)


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    cmd, rest = a[0], a[1:]
    W.mkdir(parents=True, exist_ok=True)
    if cmd == "reindex":
        print("indexed", reindex())
    elif cmd == "split":  # 2026-11-17 oversee: move overflow of TOO BIG pages into <slug>-archive pages
        print("split: %d bullets moved" % sum(split_overflow(_p.stem) for _p in pages()))
    elif cmd == "crosslink":
        crosslink(); reindex()
    elif cmd == "ingest":
        ingest(rest)
    elif cmd == "lint":
        lint("--llm" in rest)
    elif cmd == "seed":
        for s in (ENTITIES if rest == ["all"] else rest):
            seed(s)
        crosslink()
        reindex()
    elif cmd == "ctx":
        ctx([x for x in rest if x != "--tokens"], "--tokens" in rest)
    elif cmd == "fileback":
        fileback(rest[0], rest[1])
    elif cmd == "find":
        for p in pages():
            fm, _ = parse(p)
            if rest[0].lower() in " ".join(page_aliases(fm, p.stem)) + p.stem:
                print(p)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
