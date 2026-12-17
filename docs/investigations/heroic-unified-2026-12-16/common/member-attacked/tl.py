"""Compact per-second timeline around a member being meleed away from the tank.
usage: tl.py <realm dir> <t0> <t1> <victim guid> [mob guid,...] [--acts]
One line per second: victim pos/hp/engine, tank pos, gap, tank selection, then events inside the second.
"""
import gzip, math, sys, re, collections
lane, t0, t1, vic = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
mobs = set(sys.argv[5].split(",")) if len(sys.argv) > 5 and not sys.argv[5].startswith("--") else set()
acts = "--acts" in sys.argv
tank = None
pos = {}
sec = collections.defaultdict(lambda: dict(ev=[], mob={}))
for line in gzip.open(lane + "/events.tsv.gz", "rt"):
    t, kind, src, dst, spell, entry, amount, text = line.rstrip("\n").split("\t", 7)
    t = int(t) / 1000
    if text.startswith("tank_state:") and tank is None:
        tank = src
    if text.startswith("pos:"):
        pos[src] = tuple(map(float, text[4:].split(",")))
    if t < t0:
        continue
    if t > t1:
        break
    r = sec[int(t)]
    if text.startswith("pos:") and src == vic and tank in pos:
        a, b = pos[vic], pos[tank]
        r["pos"] = f"vic=({a[0]:.1f},{a[1]:.1f},{a[2]:.1f}) tank=({b[0]:.1f},{b[1]:.1f},{b[2]:.1f}) gap={math.dist(a[:2], b[:2]):.1f}"
    elif text.startswith("resource:") and src == vic:
        m = re.search(r"hp=(\d+)/(\d+).*in_combat=(\w+).*casting=(\d+)", text)
        r["res"] = f"hp={m[1]} ic={m[3][0]} cast={m[4]}"
    elif text.startswith("unit:") and src in mobs:
        m = re.search(r"pos=([-\d.]+),([-\d.]+),([-\d.]+).*hp=(\d+)/(\d+).*combat=(\w+)", text)
        p = (float(m[1]), float(m[2]))
        dt = math.dist(p, pos[tank][:2]) if tank in pos else -1
        dv = math.dist(p, pos[vic][:2]) if vic in pos else -1
        thr = ",".join(re.findall(r"t\d=(\S+)", text))
        r["mob"][src] = f"#{src}->{dst} dT={dt:.0f} dV={dv:.0f} z={m[3]} thr[{thr}]"
    elif text.startswith("creature_engage:") and (src in mobs or dst == vic):
        r["ev"].append(f"{t:.1f} ENGAGE #{src} e{entry} victim={dst} dist={text.split('victim_dist=')[1].split()[0]}")
    elif text.startswith("tank_state:"):
        m = re.search(r"engine=(\d).*moving=(\w+)", text)
        r["tank"] = f"eng={m[1]} sel={dst} mv={m[2][0]}"
    elif text.startswith("tank_actions:") and acts:
        for a in re.findall(r"A:([^|]+?) - OK", text):
            r["ev"].append(f"tankA:{a}")
    elif kind == "spell" and src == tank and spell in ("62124", "31789", "48827", "31935", "10278", "1038", "6940"):
        r["ev"].append(f"{t:.1f} TSPELL {spell}->{dst} {text[-16:]}")
    elif kind == "damage" and dst == vic and int(entry or 0):
        r["ev"].append(f"{t:.1f} HIT #{src}{'' if spell == '0' else ' s' + spell} {amount}")
    elif kind == "damage" and src == vic and (dst in mobs):
        r["ev"].append(f"VDMG->#{dst} s{spell} {amount}")
    elif text.startswith("route_progress:"):
        r["ev"].append(text[15:25])
    elif kind == "death":
        r["ev"].append(f"{t:.1f} DEATH {src}")
print("tank", tank)
for s in sorted(sec):
    r = sec[s]
    print(s, r.get("pos", ""), r.get("res", ""), "T:" + r.get("tank", ""), "|", " ; ".join(r["mob"].values()), "|", " ; ".join(r["ev"]))
