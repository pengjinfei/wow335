"""M count, Bronjahm storm phase (first Soulstorm tick .. his death): per run, 1 s samples of non-tank members more than
4 yd (2D) from him while not feared, and the healer's cast-time spells (cast_ms>0)."""
import gzip, sys, math, collections
tot = collections.Counter()
for d in sys.argv[1:]:
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(d + "/events.tsv.gz", "rt")]
    rows = [r for r in rows if len(r) >= 8]
    t0 = next((int(r[0]) for r in rows if r[1] == "damage" and r[4] == "69049"), None)
    if t0 is None: continue
    t1 = next((int(r[0]) for r in rows if r[1] == "death" and r[5] == "36497"), None) or \
         max(int(r[0]) for r in rows if r[5] == "36497" and "alive=true" in r[7])
    tank = next((r[2] for r in rows if r[7].startswith("tank_actions")), None)
    heal = next((r[2] for r in rows if r[7].startswith("heal_actions")), None)
    boss = None; feared = {}; out = 0; samples = 0; casts = 0
    for r in rows:
        t = int(r[0])
        if not t0 <= t <= t1: continue
        if r[5] == "36497" and r[7].startswith("unit:pos="):
            p = r[7][9:].split(" ")[0].split(","); boss = (float(p[0]), float(p[1]))
        if r[4] == "68950" and r[7].startswith("aura:on"): feared[r[2]] = t + int(r[7].split("left=")[1].split(" ")[0]) + 1500
        if r[1] == "state" and r[7].startswith("pos:") and boss and r[2] != tank:
            p = r[7][4:].split(","); samples += 1
            if math.hypot(float(p[0]) - boss[0], float(p[1]) - boss[1]) > 4.0 and t > feared.get(r[2], 0): out += 1
        if r[1] == "spell" and r[2] == heal and "cast_ms=" in r[7] and not r[7].startswith("cast:cast_ms=0"): casts += 1
    print(d[-34:], f"storm {(t1-t0)/1000:.0f}s out_of_stack={out}/{samples} healer_cast_time_spells={casts}")
    tot["out"] += out; tot["samples"] += samples; tot["casts"] += casts; tot["storm_s"] += (t1 - t0) // 1000
print("TOTAL", dict(tot))
