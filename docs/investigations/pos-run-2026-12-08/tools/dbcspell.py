"""Print effect, targets, radius and trigger spell for spell ids from 3.3.5 Spell.dbc. usage: dbcspell.py <dbc dir> id..."""
import struct, sys
def load(path):
    b = open(path, "rb").read()
    _, n, f, rs, ss = struct.unpack("<4s4I", b[:20])
    return {struct.unpack_from("<I", b, 20 + i * rs)[0]: b[20 + i * rs: 20 + (i + 1) * rs] for i in range(n)}, f
d = sys.argv[1]
spells, nf = load(d + "/Spell.dbc"); radii, _ = load(d + "/SpellRadius.dbc")
for sid in map(int, sys.argv[2:]):
    r = spells.get(sid)
    if not r: print(sid, "missing"); continue
    u = lambda i: struct.unpack_from("<I", r, i * 4)[0]
    i32 = lambda i: struct.unpack_from("<i", r, i * 4)[0]
    rad = [struct.unpack_from("<f", radii[u(92 + k)], 4)[0] if u(92 + k) in radii else 0 for k in range(3)]
    print(sid, "eff", [u(71 + k) for k in range(3)], "bp", [i32(80 + k) + 1 for k in range(3)],
          "tgtA", [u(86 + k) for k in range(3)], "radius", rad, "trigger", [u(113 + k) for k in range(3)],
          "castTimeIdx", u(28), "durIdx", u(40))
