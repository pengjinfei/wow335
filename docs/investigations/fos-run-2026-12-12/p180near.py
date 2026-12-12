"""Pack 180 (first fight, entries 36499 reaper / 36564 bonecaster etc.): at the first hostile damage, distance of each
non-tank member to the tank, and damage TARGETED at non-tanks in the first 15 s."""
import gzip, sys, math, collections
tot = collections.Counter()
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    rows = [r for r in rows if len(r) >= 8]
    tank = next((r[2] for r in rows if r[7].startswith("tank_actions")), None)
    ent = {}
    for r in rows:
        if r[7].startswith("unit:pos") and r[5]: ent[r[2]] = r[5]
    t0 = next((int(r[0]) for r in rows if r[1] == "damage" and ent.get(r[2]) in ("36499", "36564", "36516", "36620", "36478") and int(r[0]) < 300000), None)
    if t0 is None: continue
    pos = {}
    for r in rows:
        if int(r[0]) > t0: break
        if r[1] == "state" and r[7].startswith("pos:"): pos[r[2]] = tuple(map(float, r[7][4:].split(",")[:2]))
    near = sorted(f"{m}:{math.dist(p, pos[tank]):.0f}" for m, p in pos.items() if m != tank and tank in pos)
    hit = collections.Counter(r[3] for r in rows if r[1] == "damage" and t0 <= int(r[0]) <= t0 + 15000 and ent.get(r[2]) in ("36499", "36564", "36516", "36620", "36478") and r[3] != tank and r[6] not in ("", "0"))
    dead = [r[2] for r in rows if r[1] == "death" and t0 <= int(r[0]) <= t0 + 30000 and r[2].isdigit() and len(r[2]) == 4]
    close = sum(1 for x in near if float(x.split(":")[1]) < 5)
    tot["runs"] += 1; tot["close"] += close; tot["deaths"] += len(dead)
    print(d[-24:], "dist_to_tank", near, "nontank_hits15s", dict(hit), "dead", dead)
print("TOTAL", dict(tot))
