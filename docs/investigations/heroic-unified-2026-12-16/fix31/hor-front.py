"""Halls of Reflection escape: rogue vs Lumbering Abomination fronts. hor-front.py <realm dir>... -> one line per run + mean."""
import collections, glob, gzip, math, re, sys
from concurrent.futures import ProcessPoolExecutor
AB, FRONT = "37069", ("40505", "70181")


def job(d):
    try:
        if "heroic-hor" not in open(d + "/request.json").read():
            return None
        g = {}
        for r in glob.glob(d + "/rosters/*slot-*.tsv"):
            kv = dict(l.rstrip("\n").split("\t", 1) for l in open(r) if "\t" in l)
            g[re.search(r"Low: (\d+)", kv["guid"])[1]] = kv["spec"]
        tank = next(k for k in g if "prot" in g[k])
        rogue = next(k for k in g if "rogue" in g[k])
    except (OSError, StopIteration):
        return None
    pos, ab, dmg, hits = {}, {}, collections.Counter(), []
    for l in gzip.open(d + "/events.tsv.gz", "rt", errors="replace"):
        c = l.rstrip("\n").split("\t")
        if len(c) < 8 or not c[0].isdigit():
            continue
        s = int(c[0]) // 1000
        if c[1] == "state" and c[2] in (tank, rogue) and c[7].startswith("pos:"):
            pos.setdefault(s, {})[c[2]] = tuple(map(float, c[7][4:].split(",")))
        elif c[5] == AB and c[7].startswith("unit:") and "combat=true" in c[7] and "alive=true" in c[7]:
            m = re.match(r"unit:pos=([-\d.]+),([-\d.]+),([-\d.]+) o=([-\d.]+)", c[7])
            ab.setdefault(s, []).append(tuple(map(float, m.groups())))
        elif c[1] == "damage" and int(float(c[6] or 0)) > 0:
            if c[2] == rogue:
                dmg[s] += int(float(c[6]))
            elif c[5] == AB and c[4] in FRONT and c[3] in g and c[3] != tank:
                hits.append((c[3] == rogue, int(float(c[6]))))
    fight = front = done = 0
    for s, a in ab.items():
        p = pos.get(s, {})
        if tank not in p or rogue not in p:
            continue
        t, r = p[tank], p[rogue]
        near = [x for x in a if math.dist(x[:2], t[:2]) < 6.5]
        if near:
            fight += 1
            done += dmg[s]
            front += math.dist(r[:2], t[:2]) < 11 and any(
                (r[0] - x[0]) * math.cos(x[3]) + (r[1] - x[1]) * math.sin(x[3]) > 0 for x in near)
    mine = [h for h in hits if h[0]]
    log = collections.Counter()
    for l in gzip.open(d + "/Playerbots.txt.gz", "rt", errors="replace"):
        if l.startswith(("hor-melee-back", "melee-back")):
            log["wait" if " waits " in l else l.split("how=")[1].split()[0]] += 1
        elif l.startswith("hor-tank-gather"):
            log["gather" if "moved=true" in l else "nogather"] += 1
    return ["/".join(d.rstrip("/").split("/")[-2:]), len(mine), sum(h[1] for h in mine), len(hits) - len(mine),
            fight, front, round(done / max(1, fight)),
            log["wait"], *(log[k] for k in ("back", "out", "round", "through", "gather", "nogather"))]


if __name__ == "__main__":
    with ProcessPoolExecutor(10) as ex:
        rows = [r for r in ex.map(job, sys.argv[1:]) if r]
    print("run\trogue_hits\trogue_damage\tother_hits\tfight_s\tfront_s\trogue_dps\twait_ticks\tback\tout\tround\tthrough\tgather\tnogather")
    for r in rows:
        print(*r, sep="\t")
    n = len(rows)
    print("mean of %d" % n, *(round(sum(r[i] for r in rows) / n, 1) for i in range(1, 14)), sep="\t")
