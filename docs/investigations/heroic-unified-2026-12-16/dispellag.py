"""Dispel lag: harmful Magic auras (Spell.dbc Dispel = 1) creatures put on members, and how long each stayed before the
priest's Dispel Magic 988 / Mass Dispel 32375 on that member or the aura's own end. Only applications that dealt
damage are listed: those are the ones a dispel would have saved health on.

usage: dispellag.py <batch or realm dir>... [--min-lag S]
"""
import collections
import gzip
import json
from pathlib import Path
import struct
import sys

DBC = Path(__file__).resolve().parents[3] / "data/world/dbc/Spell.dbc"


def magic_spells():
    raw = DBC.read_bytes()
    _, n, fields, size, _ = struct.unpack_from("<4s4i", raw)
    return {str(struct.unpack_from("<i", raw, 20 + i * size)[0]) for i in range(n)
            if struct.unpack_from("<i", raw, 20 + i * size + 8)[0] == 1}


def scan(lane, magic):
    members, open_, out = set(), {}, []
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
        t = int(t) / 1000
        if text.startswith("resource:"):
            members.add(src)
        elif text.startswith("aura:on") and "harmful=true" in text and spell in magic and src in members and dst not in members:
            open_.setdefault((src, spell), dict(who=src, spell=spell, start=t, dmg=0, end=None, by=""))
        elif kind == "damage" and (dst, spell) in open_:
            open_[(dst, spell)]["dmg"] += int(amount)
        elif kind == "spell" and spell in ("988", "32375", "527") and src in members:
            for key in [k for k in open_ if k[0] == dst or spell == "32375"]:
                ep = open_.pop(key)
                ep.update(end=t, by="dispel")
                out.append(ep)
        elif text.startswith("aura:off") and (src, spell) in open_:
            ep = open_.pop((src, spell))
            ep.update(end=t, by="expired")
            out.append(ep)
        elif kind == "death" and src in members:
            for key in [k for k in open_ if k[0] == src]:
                ep = open_.pop(key)
                ep.update(end=t, by="DIED")
                out.append(ep)
    return out


def main():
    floor = float(sys.argv[sys.argv.index("--min-lag") + 1]) if "--min-lag" in sys.argv else 3.0
    magic = magic_spells()
    per = collections.defaultdict(lambda: [0, 0, 0, 0])
    for arg in (Path(a) for a in sys.argv[1:] if Path(a).is_dir()):
        for lane in sorted(arg.glob("realm*")) or [arg]:
            if not (lane / "events.tsv.gz").exists():
                continue
            name = json.loads((lane / "terminal.json").read_text())["scenario"]
            per[name][0] += 1
            for ep in scan(lane, magic):
                if not ep["dmg"]:
                    continue
                per[name][1] += 1
                lag = ep["end"] - ep["start"]
                if lag >= floor:
                    per[name][2] += 1
                    per[name][3] += ep["dmg"]
                    print(name, f"{lane.parent.name}/{lane.name}", f"{ep['start']:.1f}", f"who={ep['who']}",
                          f"spell={ep['spell']}", f"lag={lag:.1f}", f"dmg={ep['dmg']}", ep["by"], sep="\t")
    print()
    for name, (runs, n, slow, dmg) in sorted(per.items()):
        print(f"{name}\truns={runs}\tdamaging_magic_debuffs={n}\tleft_{floor:g}s_or_more={slow}\ttheir_damage={dmg}")


if __name__ == "__main__":
    main()
