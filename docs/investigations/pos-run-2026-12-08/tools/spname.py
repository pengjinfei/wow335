import struct, sys
f = open(sys.argv[1], 'rb').read()
_, n, fc, rs, ss = struct.unpack('<4s4I', f[:20])
strs = 20 + n * rs
want = set(int(x) for x in sys.argv[2:])
for i in range(n):
    off = 20 + i * rs
    sid = struct.unpack_from('<I', f, off)[0]
    if sid in want:
        for col in (136, 137, 138, 139, 140, 141, 142, 143, 144):
            p = struct.unpack_from('<I', f, off + col * 4)[0]
            if p and p < ss:
                s = f[strs + p: f.index(b'\0', strs + p)].decode('utf8', 'replace')
                if s: print(sid, col, s); break
        attr = struct.unpack_from('<I', f, off + 4 * 4)[0]
        print(sid, 'Attributes=0x%x' % attr, 'AttrEx=0x%x' % struct.unpack_from('<I', f, off + 5 * 4)[0])
