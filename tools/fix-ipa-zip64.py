#!/usr/bin/env python3
"""Repair an IPA/zip over 4 GB that was written without ZIP64 records (offsets wrapped at 2^32).
Usage: fix-ipa-zip64.py in.ipa out.ipa  -- clones the data (APFS), rewrites the central directory with ZIP64."""
import struct, sys, subprocess, os
src, dst = sys.argv[1], sys.argv[2]
f = open(src, 'rb'); size = os.fstat(f.fileno()).st_size
f.seek(max(0, size - 65557)); tail = f.read(); i = tail.rfind(b'PK\x05\x06')
_, _, _, n, _, cdsize, cdoff32, _ = struct.unpack('<IHHHHIIH', tail[i:i+22])
cd_end = size - (len(tail) - i)            # EOCD position; real CD start = cd_end - cdsize
cd_start = cd_end - cdsize
f.seek(cd_start); cd = f.read(cdsize)
p, ents, prev = 0, [], 0
while p < len(cd):
    (sig, vm, vn, fl, meth, t, d, crc, cs, us, nl, xl, cl, dn, ia, ea, off32) = struct.unpack('<IHHHHHHIIIHHHHHII', cd[p:p+46])
    assert sig == 0x02014B50, 'bad CD at %d' % p
    name = cd[p+46:p+46+nl]; p += 46 + nl + xl + cl
    off = off32
    while off < prev: off += 1 << 32      # offsets are monotonic: unwrap
    f.seek(off); h = f.read(30 + nl)
    if h[:4] != b'PK\x03\x04' or h[30:30+nl] != name:
        sys.exit('local header mismatch for %r at %d' % (name, off))
    prev = off
    ents.append((vm, fl, meth, t, d, crc, cs, us, name, ea, off))
print('entries', len(ents), 'last offset', prev, 'cd_start', cd_start)
subprocess.run(['cp', '-c', src, dst], check=True)
o = open(dst, 'r+b'); o.truncate(cd_start); o.seek(cd_start)
blob = b''
for vm, fl, meth, t, d, crc, cs, us, name, ea, off in ents:
    z = off >= 0xFFFFFFFF
    ext = struct.pack('<HHQ', 1, 8, off) if z else b''
    blob += struct.pack('<IHHHHHHIIIHHHHHII', 0x02014B50, vm, 45 if z else 20, fl, meth, t, d, crc, cs, us, len(name), len(ext), 0, 0, 0, ea, 0xFFFFFFFF if z else off) + name + ext
o.write(blob); z64 = cd_start + len(blob)
o.write(struct.pack('<IQHHIIQQQQ', 0x06064B50, 44, vm, 45, 0, 0, len(ents), len(ents), len(blob), cd_start))
o.write(struct.pack('<IIQI', 0x07064B50, 0, z64, 1))
o.write(struct.pack('<IHHHHIIH', 0x06054B50, 0, 0, min(len(ents), 0xFFFF), min(len(ents), 0xFFFF), len(blob), 0xFFFFFFFF, 0))
o.close(); print('wrote', dst)
