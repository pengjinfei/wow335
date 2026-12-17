"""Check 59141 on all five packs and the first contact of Tactician 126929."""
import csv, gzip, math, re, sys
from collections import Counter
from pathlib import Path


def scan(path):
    counts, roles, last, hits = Counter(), {}, {}, []
    mob = first = None
    streak = 0
    for row in gzip.open(path, "rt"):
        t, kind, s, d, spell, entry, v, x = row.rstrip("\n").split("\t", 7)
        t = int(t)
        if x.startswith("tank_state:"):
            roles[s] = "tank"
        elif x.startswith("heal_actions:"):
            roles[s] = "healer"
        elif x.startswith("resource:"):
            roles.setdefault(s, "ranged")
            if "power_type=3 " in x:
                roles[s] = "rogue"
            if d == "0" and s in last and t-last[s][0] <= 1100:
                hp, full = map(int, x.split()[0].split("=")[1].split("/"))
                counts["low_pct"] = min(counts.get("low_pct", 100), round(hp*100/full, 2))
        elif x.startswith("creature_engage:") and "spawn_id=126929 " in x:
            first = first or t
            mob = s
            counts["engages"] += 1
        if mob and s == mob and x.startswith("unit:pos="):
            xyz = tuple(map(float, x.split()[0].split("=")[1].split(",")))
            stuck = "alive=true" in x and math.dist(xyz, (1084.77,-173.08,56.67)) <= 0.1
            streak = streak + 1 if stuck else 0
            counts["streak"] = max(counts["streak"], streak)
            if "alive=false" in x:
                counts["dead_ms"] = t-first
        if d == mob and "miss=6 " in x:
            counts["evade"] += 1
        if kind != "damage" or int(v) <= 0:
            continue
        if d == mob:
            counts.setdefault("first_ms", t-first)
        if spell != "59141" or d not in roles or roles[d] == "tank":
            continue
        src = int(re.search(r"spawn_id=(\d+)",x)[1])
        counts[roles[d]] += 1
        if src in (126945,126946):
            counts["pack579"] += 1
        if d in last and t-last[d][0] <= 3000 and src != last[d][1]:
            counts["pairs"] += 1
            counts["peak_pair"] = max(counts["peak_pair"], last[d][2]+int(v))
        hits.append(f"{t}/{src}/{roles[d]}/{v}")
        last[d] = t,src,int(v)
    counts["hits"] = " ".join(hits)
    return counts


if __name__ == "__main__":
    keys = "pack579 healer ranged rogue pairs peak_pair low_pct streak engages first_ms dead_ms evade hits".split()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["batch","realm",*keys])
    for batch in map(Path, sys.argv[1:]):
        for f in sorted(batch.glob("realm*/events.tsv.gz")):
            c = scan(f)
            out.writerow([batch.name,f.parent.name,*(c[k] for k in keys)])
