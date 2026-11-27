#!/usr/bin/env python3
"""Builds a tiny i386 Windows console program that reads GetTickCount,
QueryPerformanceCounter and QueryPerformanceFrequency around a Sleep(3000),
writes the raw values to stdout, and runs it with the given wine.

    python3 qpc_repro.py /path/to/wine        (WINEPREFIX as usual)
"""
import os, struct, subprocess, sys, tempfile

BASE, SEC, RAW = 0x400000, 0x1000, 0x400
FUNCS = ["GetTickCount", "Sleep", "ExitProcess", "QueryPerformanceCounter",
         "QueryPerformanceFrequency", "GetStdHandle", "WriteFile"]
O_IMP, O_ILT, O_IAT, O_DLL, O_HN, O_BUF, O_WRITTEN = 0x100, 0x130, 0x160, 0x1A0, 0x1B0, 0x380, 0x3F0

def va(off): return BASE + SEC + off
def call(f): return b"\xff\x15" + struct.pack("<I", va(O_IAT + 4 * FUNCS.index(f)))
def push(v): return b"\x68" + struct.pack("<I", v)
def buf(o): return struct.pack("<I", va(O_BUF + o))

# buffer: +0 tick1, +4 tick2, +8 qpc1, +16 qpc2, +24 qpf
code = (push(va(O_BUF + 24)) + call("QueryPerformanceFrequency")
        + call("GetTickCount") + b"\xa3" + buf(0) + push(va(O_BUF + 8)) + call("QueryPerformanceCounter")
        + push(3000) + call("Sleep")
        + call("GetTickCount") + b"\xa3" + buf(4) + push(va(O_BUF + 16)) + call("QueryPerformanceCounter")
        + b"\x6a\xf5" + call("GetStdHandle")                       # STD_OUTPUT_HANDLE
        + b"\x6a\x00" + push(va(O_WRITTEN)) + b"\x6a\x20" + push(va(O_BUF)) + b"\x50" + call("WriteFile")
        + b"\x6a\x00" + call("ExitProcess"))

def build():
    sec = bytearray(RAW)
    sec[:len(code)] = code
    hn, rvas = O_HN, []
    for f in FUNCS:
        rvas.append(SEC + hn)
        e = b"\0\0" + f.encode() + b"\0"
        e += b"\0" * (len(e) % 2)
        sec[hn:hn + len(e)] = e
        hn += len(e)
    for off in (O_ILT, O_IAT):
        sec[off:off + 4 * (len(FUNCS) + 1)] = struct.pack("<%dI" % (len(FUNCS) + 1), *rvas, 0)
    sec[O_DLL:O_DLL + 13] = b"KERNEL32.dll\0"
    sec[O_IMP:O_IMP + 20] = struct.pack("<IIIII", SEC + O_ILT, 0, 0, SEC + O_DLL, SEC + O_IAT)
    dos = bytearray(0x40); dos[:2] = b"MZ"; struct.pack_into("<I", dos, 0x3C, 0x40)
    coff = struct.pack("<HHIIIHH", 0x14C, 1, 0, 0, 0, 0xE0, 0x0103)
    dirs = [(0, 0)] * 16
    dirs[1] = (SEC + O_IMP, 40)
    dirs[12] = (SEC + O_IAT, 4 * (len(FUNCS) + 1))
    opt = struct.pack("<HBBIIIIIIIIIHHHHHHIIIIHHIIIIII", 0x10B, 0, 0, RAW, 0, 0, SEC, SEC, SEC, BASE, 0x1000, 0x200,
                      4, 0, 0, 0, 4, 0, 0, 0x2000, 0x200, 0, 3, 0, 0x100000, 0x1000, 0x100000, 0x1000, 0, 16)
    opt += b"".join(struct.pack("<II", *d) for d in dirs)
    sh = struct.pack("<8sIIIIIIHHI", b".text", RAW, SEC, RAW, 0x200, 0, 0, 0, 0, 0xE0000060)
    hdr = bytes(dos) + b"PE\0\0" + coff + opt + sh
    return hdr + b"\0" * (0x200 - len(hdr)) + bytes(sec)

exe = os.path.join(tempfile.mkdtemp(), "qpc_repro.exe")
open(exe, "wb").write(build())
out = subprocess.run([sys.argv[1], exe], capture_output=True).stdout[-32:]
t1, t2, q1, q2, f = struct.unpack("<IIqqq", out)
print(f"GetTickCount delta:            {t2 - t1} ms")
print(f"QueryPerformanceFrequency:     {f}")
print(f"QueryPerformanceCounter:       {q1} -> {q2}  ({(q2 - q1) * 1000 // f if f else 0} ms)")
