import struct, sys
d = open(sys.argv[1], "rb").read()
n, f, rs, ss = struct.unpack("<4xIIII", d[:20])
want = {int(x) for x in sys.argv[2:]}
for i in range(n):
    r = d[20 + i * rs:20 + (i + 1) * rs]
    v = struct.unpack_from(f"<{f}I", r)
    if v[0] in want:
        sv = lambda k: struct.unpack("<i", struct.pack("<I", v[k]))[0]
        print(v[0], "dur", v[40], "effect", v[71:74], "die", v[74:77], "base", [sv(k) for k in (80, 81, 82)],
              "aura", v[95:98], "ampl", v[98:101], "trig", v[113:116], "attr", hex(v[4]), "tgtA", v[86:89])
