"""Spell.dbc (3.3.5a) radius/effects for spell ids. Usage: spellinfo.py <dbcdir> id..."""
import struct, sys
d = sys.argv[1]
def load(name):
    b = open(f"{d}/{name}", "rb").read()
    _, n, f, size, _ = struct.unpack("<4s4i", b[:20])
    return [b[20 + i * size: 20 + (i + 1) * size] for i in range(n)], f
rad, _ = load("SpellRadius.dbc")
radius = {struct.unpack_from("<i", r, 0)[0]: struct.unpack_from("<f", r, 4)[0] for r in rad}
spells, nf = load("Spell.dbc")
want = set(map(int, sys.argv[2:]))
for r in spells:
    v = struct.unpack_from("<%di" % nf, r)
    if v[0] in want:
        eff = v[71:74]; imp = v[86:89]; tgtA = v[86:89]; ri = v[92:95]
        print(v[0], "effects", eff, "implicitA", v[86:89], "implicitB", v[89:92], "radius", [radius.get(i) for i in ri], "range_idx", v[46])
