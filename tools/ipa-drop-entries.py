#!/usr/bin/env python3
"""Copy a zip/IPA without some entries, raw (no recompression), writing ZIP64 records. Usage: in.ipa out.ipa SUFFIX..."""
import struct, sys, zipfile
src, dst, drops = sys.argv[1], sys.argv[2], sys.argv[3:]
zi = zipfile.ZipFile(src); f = open(src, 'rb'); o = open(dst, 'wb'); cd = []
for e in zi.infolist():
    if any(e.filename.endswith(d) for d in drops): print('dropped', e.filename); continue
    f.seek(e.header_offset); h = f.read(30)
    nl, xl = struct.unpack('<HH', h[26:30]); name = f.read(nl); f.read(xl)
    fl = struct.unpack('<H', h[6:8])[0] & ~0x8   # sizes known: no data descriptor
    off = o.tell(); z = e.compress_size >= 0xFFFFFFFF or e.file_size >= 0xFFFFFFFF
    lext = struct.pack('<HHQQ', 1, 16, e.file_size, e.compress_size) if z else b''
    o.write(struct.pack('<IHHHHHIIIHH', 0x04034B50, 45 if z else 20, fl, e.compress_type, *struct.unpack('<HH', h[10:14]), e.CRC,
                        0xFFFFFFFF if z else e.compress_size, 0xFFFFFFFF if z else e.file_size, nl, len(lext)) + name + lext)
    left = e.compress_size
    while left: b = f.read(min(left, 1 << 24)); o.write(b); left -= len(b)
    cd.append((e, name, fl, h, off))
cs = o.tell(); blob = b''
for e, name, fl, h, off in cd:
    vals = [v for v in (e.file_size, e.compress_size, off) if v >= 0xFFFFFFFF]
    ext = struct.pack('<HH%dQ' % len(vals), 1, 8 * len(vals), *vals) if vals else b''
    blob += struct.pack('<IHHHHHHIIIHHHHHII', 0x02014B50, 0x031E, 45 if vals else 20, fl, e.compress_type, *struct.unpack('<HH', h[10:14]), e.CRC,
                        min(e.compress_size, 0xFFFFFFFF), min(e.file_size, 0xFFFFFFFF), len(name), len(ext), 0, 0, 0, e.external_attr, min(off, 0xFFFFFFFF)) + name + ext
o.write(blob); z64 = o.tell(); n = len(cd)
o.write(struct.pack('<IQHHIIQQQQ', 0x06064B50, 44, 0x031E, 45, 0, 0, n, n, len(blob), cs))
o.write(struct.pack('<IIQI', 0x07064B50, 0, z64, 1))
o.write(struct.pack('<IHHHHIIH', 0x06054B50, 0, 0, min(n, 0xFFFF), min(n, 0xFFFF), len(blob), min(cs, 0xFFFFFFFF), 0)); o.close()
