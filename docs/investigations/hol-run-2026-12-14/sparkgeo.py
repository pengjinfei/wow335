"""Per second around a spark death: victim pos, healer dist (leash 35), nearest spark, sparks within 5 yd, nearest
idle hostile (not in combat) within 40 yd. usage: sparkgeo.py <realmdir> <victim guid> <healer guid> <t0> <t1>"""
import gzip, sys, math
d, vg, hg, a, b = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
pos, cpos = {}, {}
rows = {}
for line in gzip.open(d + "/events.tsv.gz", "rt"):
    c = line.rstrip("\n").split("\t")
    if len(c) < 8 or c[1] != "state":
        continue
    t = int(c[0]) / 1000
    if t > b + 1:
        break
    x = c[7]
    if x.startswith("pos:"):
        pos[c[2]] = tuple(map(float, x[4:].split(",")))
    elif x.startswith("unit:pos="):
        p = tuple(map(float, x[9:].split()[0].split(",")))
        cpos[c[2]] = (p, c[5], "alive=true" in x, "combat=true" in x)
    if a <= t <= b and int(t) not in rows and vg in pos:
        v = pos[vg]
        sparks = [math.dist(v[:2], p[:2]) for p, e, al, cb in cpos.values() if e in ("28926", "31867") and al]
        idle = [math.dist(v[:2], p[:2]) for p, e, al, cb in cpos.values() if al and not cb and e not in ("28926", "31867")]
        rows[int(t)] = (f"{int(t)} v=({v[0]:.0f},{v[1]:.0f}) heal={math.dist(v[:2], pos[hg][:2]) if hg in pos else -1:.0f} "
                        f"spark_min={min(sparks) if sparks else -1:.1f} n<5={sum(s < 5 for s in sparks)} n={len(sparks)} "
                        f"idle_min={min(idle) if idle else -1:.0f}")
for k in sorted(rows):
    print(rows[k])
