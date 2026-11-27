#!/usr/bin/env python3
"""Sync Eden's saves with NX2Apple / nxnative cloud saves (<cloud folder>/<TITLE ID>/save.dmsync).

Works on Windows, macOS and Linux with plain Python 3.8+ (no packages).
  python nxsave-eden.py status            what would happen, changes nothing
  python nxsave-eden.py sync              bring each game in step (the side that changed wins)
  python nxsave-eden.py play "C:\\Eden\\eden.exe"   sync, run Eden, sync again when it closes (use this as your shortcut)
Options: --cloud DIR (the folder chosen in NX2Apple's Cloud saves; default iCloud Drive/nxnative Saves)
         --eden DIR  (Eden's ...\\nand\\user\\save\\0000000000000000\\<profile ID> folder; found automatically when there is one profile)
         --title ID  (only this game; repeatable)   --pull / --push (settle a game where both sides changed)
Same rules as NX2Apple (dm/host/save_sync.c): a state file remembers the save last in step; only the cloud changed -> it comes in;
only Eden's changed -> it goes out; both changed -> nothing happens until you pass --pull or --push. Everything replaced is backed up first
(<eden folder>/nxsync-backups). The cloud's save_device part (NX2Apple's device data) is kept as it is when Eden's save goes out.
"""
import hashlib, json, os, shutil, struct, subprocess, sys, tempfile, time

MAGIC, END = b"DMSYNC1\n", b"DMSYNCE\n"
HDR = 8 + 4 + 4 + 32 + 8 + 24 + 64
SKIP = {".DS_Store", "desktop.ini", "Thumbs.db"}
DEVICE = "Eden-" + (sys.platform if sys.platform != "win32" else "Windows")


class Entry:
    __slots__ = ("kind", "path", "guest", "data", "mtime")

    def __init__(self, kind, path, guest=b"", data=b"", mtime=0):
        self.kind, self.path, self.guest, self.data, self.mtime = kind, path, guest, data, mtime

    def head(self):  # the 24-byte entry header; the hash takes its first 16 (not the date)
        p = self.path.encode()
        return struct.pack("<BBHHHQq", self.kind, 0, len(p), len(self.guest), 0, len(self.data) if self.kind == 2 else 0, self.mtime)


def digest(entries):
    h = hashlib.sha256()
    for e in entries:
        h.update(e.head()[:16]); h.update(e.path.encode()); h.update(e.guest)
        if e.kind == 2:
            h.update(e.data)
    return h.hexdigest()[:32] if any(e.kind == 2 for e in entries) else ""


def saved_of(entries):
    return max([e.mtime for e in entries if e.kind == 2] or [0])


def read_dmsync(path):
    """(entries, meta) of a packed save, all of it checked as NX2Apple's ss_read does; ValueError when damaged."""
    b = open(path, "rb").read()
    if len(b) < HDR + 8 or b[:8] != MAGIC:
        raise ValueError("not a save.dmsync")
    ver, n = struct.unpack_from("<II", b, 8)
    if ver != 1:
        raise ValueError("version %d" % ver)
    want = b[16:48].decode()
    meta = {"saved": struct.unpack_from("<q", b, 48)[0], "title": b[56:80].split(b"\0")[0].decode(),
            "device": b[80:144].split(b"\0")[0].decode(errors="replace")}
    o, out = HDR, []
    for _ in range(n):
        kind, _z, pl, gl, _z2, size, mt = struct.unpack_from("<BBHHHQq", b, o); o += 24
        if kind not in (1, 2) or not pl or (kind == 1 and size):
            raise ValueError("bad entry")
        p = b[o:o + pl].decode(); o += pl
        g = b[o:o + gl]; o += gl
        parts = p.split("/")
        if parts[0] not in ("save", "save_device") or len(parts) < 2 or any(x in ("", ".", "..") for x in parts[1:]):
            raise ValueError("bad path " + p)
        d = b[o:o + size]; o += size
        if len(d) != size:
            raise ValueError("cut off")
        out.append(Entry(kind, p, g, d, mt))
    if b[o:] != END:
        raise ValueError("no end marker")
    if digest(out) != (want if want.strip("\0") else ""):
        raise ValueError("hash does not match")
    meta["hash"] = digest(out)
    return out, meta


def write_dmsync(path, entries, title):
    h = digest(entries)
    hdr = MAGIC + struct.pack("<II", 1, len(entries)) + h.encode().ljust(32, b"\0") + struct.pack("<q", saved_of(entries))
    hdr += title.upper().encode()[:23].ljust(24, b"\0") + DEVICE.encode()[:63].ljust(64, b"\0")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".save.dmsync-", dir=os.path.dirname(path))
    with os.fdopen(fd, "wb") as f:
        f.write(hdr)
        for e in entries:
            f.write(e.head()); f.write(e.path.encode()); f.write(e.guest)
            if e.kind == 2:
                f.write(e.data)
        f.write(END); f.flush(); os.fsync(f.fileno())
    read_dmsync(tmp)  # check what was written before it replaces anything
    os.replace(tmp, path)
    return h


def scan(folder, rel="save"):
    """Eden's game folder as packed entries: depth first, a folder before its contents, names in byte order (NX2Apple's walk)."""
    out = []
    if not os.path.isdir(folder):
        return out
    for n in sorted(os.listdir(folder), key=lambda s: s.encode("utf-8")):
        if n in SKIP:
            continue
        a, p = os.path.join(folder, n), rel + "/" + n
        if os.path.islink(a):
            continue
        st = os.stat(a)
        if os.path.isdir(a):
            out.append(Entry(1, p, mtime=int(st.st_mtime)))
            out += scan(a, p)
        elif os.path.isfile(a):
            out.append(Entry(2, p, data=open(a, "rb").read(), mtime=int(st.st_mtime)))
    return out


def unpack_to(entries, folder):
    """The cloud's save/ part becomes Eden's game folder (old one moved to backups by the caller)."""
    parent = os.path.dirname(folder)
    tmp = tempfile.mkdtemp(prefix=".nxsync-", dir=parent)
    for e in entries:
        if not e.path.startswith("save/"):
            continue
        dst = os.path.join(tmp, *e.path.split("/")[1:])
        if e.kind == 1:
            os.makedirs(dst, exist_ok=True)
        else:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb") as f:
                f.write(e.data)
            os.utime(dst, (e.mtime, e.mtime))
    if os.path.exists(folder):
        shutil.rmtree(folder)
    os.replace(tmp, folder)


def default_cloud():
    h = os.path.expanduser("~")
    for c in (os.path.join(h, "iCloudDrive", "nxnative Saves"),
              os.path.join(h, "Library", "Mobile Documents", "com~apple~CloudDocs", "nxnative Saves")):
        if os.path.isdir(c):
            return c
    return None


def default_eden():
    h = os.path.expanduser("~")
    roots = [os.path.join(os.environ.get("APPDATA", h), "eden"), os.path.join(h, "Library", "Application Support", "eden"),
             os.path.join(h, ".local", "share", "eden")]
    for r in roots:
        base = os.path.join(r, "nand", "user", "save", "0000000000000000")
        if os.path.isdir(base):
            profs = [p for p in os.listdir(base) if os.path.isdir(os.path.join(base, p)) and p.strip("0")]
            if len(profs) == 1:
                return os.path.join(base, profs[0])
            if profs:
                sys.exit("Several Eden profiles in %s: pass --eden with the one you play on (%s)" % (base, ", ".join(profs)))
    return None


def is_title(n):
    return len(n) == 16 and all(c in "0123456789abcdefABCDEF" for c in n)


def backup(eden, title, what, src):
    d = os.path.join(eden, "nxsync-backups", title.upper(), time.strftime("%Y-%m-%d %H%M%S ") + what)
    k, d0 = 2, d
    while os.path.exists(d):
        d, k = "%s %d" % (d0, k), k + 1
    if os.path.isdir(src):
        shutil.copytree(src, d)
    elif os.path.isfile(src):
        os.makedirs(d, exist_ok=True); shutil.copy2(src, d)
    return d


def sync_one(title, cloud, eden, state, mode, force):
    T = title.upper()
    cfile = os.path.join(cloud, T, "save.dmsync")
    efolder = next((os.path.join(eden, n) for n in os.listdir(eden) if n.upper() == T and os.path.isdir(os.path.join(eden, n))),
                   os.path.join(eden, T))
    centries, cmeta = [], None
    if os.path.isfile(cfile):
        try:
            centries, cmeta = read_dmsync(cfile)
        except (ValueError, struct.error) as e:
            return "%s: the cloud's save.dmsync can't be read (%s); left alone" % (T, e)
    dev = [e for e in centries if e.path.startswith("save_device/")]
    mine = scan(efolder)
    local = mine + dev
    has_mine = any(e.kind == 2 for e in mine)
    L, C, base = (digest(local) if has_mine else ""), (cmeta or {}).get("hash", ""), state.get(T, "")
    if not L and not C:
        return None
    if L == C:
        state[T] = C
        return "%s: in step" % T
    if force:
        way = force
    elif not C:
        way = "push"
    elif not L or L == base:
        way = "pull"
    elif C == base:
        way = "push"
    else:
        lt, ct = time.ctime(saved_of(local)), time.ctime(cmeta["saved"])
        return "%s: BOTH changed (Eden %s, cloud from %s %s): run again with --title %s and --pull (keep the cloud's) or --push (keep Eden's)" % (
            T, lt, cmeta["device"], ct, T)
    if way == "push" and not has_mine:
        return "%s: Eden has no save for this game; nothing sent" % T
    if mode == "status":
        return "%s: would %s" % (T, "bring the cloud's save into Eden" if way == "pull" else "send Eden's save to the cloud")
    if way == "pull":
        if os.path.isdir(efolder):
            backup(eden, T, "eden", efolder)
        unpack_to(centries, efolder)
        state[T] = C
        g = sum(1 for e in centries if e.guest)
        return "%s: brought in the cloud's save (from %s)%s" % (T, cmeta["device"], " - note: %d names had case collisions" % g if g else "")
    if os.path.isfile(cfile):
        backup(eden, T, "cloud", cfile)
    state[T] = write_dmsync(cfile, local, T)
    return "%s: sent Eden's save to the cloud" % T


def main():
    a = sys.argv[1:]
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    titles = [a[i + 1] for i, x in enumerate(a) if x == "--title"]
    force = "pull" if "--pull" in a else "push" if "--push" in a else None
    if force and len(titles) != 1:
        sys.exit("--pull/--push need exactly one --title")
    mode = next((x for x in a if x in ("status", "sync", "play")), "status")
    cloud, eden = opt("--cloud") or default_cloud(), opt("--eden") or default_eden()
    if not cloud or not os.path.isdir(cloud):
        sys.exit("Cloud folder not found: pass --cloud with the folder you chose in NX2Apple's Cloud saves")
    if not eden or not os.path.isdir(eden):
        sys.exit("Eden save folder not found: start a game in Eden once, or pass --eden ...\\nand\\user\\save\\0000000000000000\\<profile ID>")
    sf = os.path.join(eden, "nxsync-state.json")
    state = json.load(open(sf)) if os.path.isfile(sf) else {}

    def run_all(m):
        ids = titles or sorted({n.upper() for n in os.listdir(cloud) if is_title(n)} | {n.upper() for n in os.listdir(eden) if is_title(n)})
        for t in ids:
            r = sync_one(t, cloud, eden, state, m, force)
            if r:
                print(r)
        if m != "status":
            json.dump(state, open(sf, "w"), indent=1)

    run_all("status" if mode == "status" else "sync")
    if mode == "play":
        exe = next((x for x in a if x not in ("play",) and os.path.isfile(x)), None)
        if not exe:
            sys.exit("play needs the path to eden.exe")
        subprocess.call([exe])
        run_all("sync")


if __name__ == "__main__":
    main()
