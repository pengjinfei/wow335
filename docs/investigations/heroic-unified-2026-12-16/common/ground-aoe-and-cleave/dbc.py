"""Minimal 3.3.5 Spell.dbc / SpellRadius.dbc reader (0-based field numbers)."""
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5] / "data/world/dbc"


def _load(name):
    raw = (ROOT / name).read_bytes()
    _, n, fields, size, strsize = struct.unpack_from("<4s4i", raw)
    return raw, n, fields, size, 20 + n * size


def radius():
    raw, n, fields, size, _ = _load("SpellRadius.dbc")
    return {struct.unpack_from("<i", raw, 20 + i * size)[0]: struct.unpack_from("<f", raw, 20 + i * size + 4)[0]
            for i in range(n)}


def duration():
    raw, n, fields, size, _ = _load("SpellDuration.dbc")
    return {struct.unpack_from("<i", raw, 20 + i * size)[0]: struct.unpack_from("<i", raw, 20 + i * size + 4)[0]
            for i in range(n)}


def spells():
    raw, n, fields, size, strs = _load("Spell.dbc")
    out = {}
    for i in range(n):
        f = struct.unpack_from("<%di" % fields, raw, 20 + i * size)
        name_off = f[136]
        end = raw.index(b"\0", strs + name_off)
        out[f[0]] = dict(id=f[0], attr=f[4:12], effect=f[71:74], targetA=f[86:89], targetB=f[89:92],
                         radius=f[92:95], aura=f[95:98], amplitude=f[98:101], chain=f[104:107], trigger=f[116:119],
                         duration=f[40], dmgclass=f[213], maxtargets=f[212],
                         name=raw[strs + name_off:end].decode("utf8", "replace"))
    return out


if __name__ == "__main__":
    import sys
    s, r, d = spells(), radius(), duration()
    for a in sys.argv[1:]:
        x = s[int(a)]
        print(x, "radius yd:", [r.get(i) for i in x["radius"]], "duration ms:", d.get(x["duration"]))
