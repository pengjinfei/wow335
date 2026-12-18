#!/usr/bin/env python3
"""Utgarde Pinnacle lower hall (packs 1158, 1160 patrol, 1194): who engaged first, where the tank stood, fears, deaths.
usage: lowerhall.py <batch dir>... [--list]"""
import sys, glob, gzip, json, re, math, collections, statistics
P58, P60, P94 = {126109, 126250, 126251}, {126110, 126111}, {126105, 126253}
SPOT, HOLD = (450.0, -455.6), (460.0, -456.5)
def d(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def run(lane):
    tank = None; pos = collections.defaultdict(list); eng = {}; fears = []; deaths = []; ward = []; tremor = 0; live = collections.defaultdict(set); guid94 = set()
    for line in gzip.open(lane + "/events.tsv.gz", "rt", errors="replace"):
        c = line.rstrip("\n").split("\t")
        if len(c) < 8: continue
        t = int(c[0]) / 1000; x = c[7]
        if x.startswith("pos:"):
            if tank is None: tank = int(c[2])
            if tank <= int(c[2]) <= tank + 4:
                pos[int(c[2])].append((t,) + tuple(float(v) for v in x[4:].split(",")[:2]))
        elif "creature_engage" in x:
            m = re.search(r"spawn_id=(\d+)", x); s = int(m.group(1)) if m else 0
            k = 58 if s in P58 else 60 if s in P60 else 94 if s in P94 else 0
            if k == 94: guid94.add(c[2])
            if k and k not in eng:
                p = re.search(r" pos=([0-9.-]+),([0-9.-]+)", x); v = re.search(r"victim_dist=([0-9.]+)", x)
                eng[k] = (t, (float(p.group(1)), float(p.group(2))), float(v.group(1)) if v else -1, int(c[3] or 0))
        elif c[4] == "49106" and x.startswith("aura:on") and tank is not None and int(c[2]) == tank: fears.append(t)
        elif c[4] == "6346" and x.startswith("aura:") and tank is not None and int(c[2]) == tank: ward.append((t, x.startswith("aura:on")))
        elif c[1] == "spell" and c[4] == "8143": tremor += 1
        elif c[1] == "death" and tank is not None and tank <= int(c[2] or 0) <= tank + 4: deaths.append((t, int(c[2]) - tank))
        elif x.startswith("unit:pos") and c[5] in ("26696", "28368", "26694") and "alive=true combat=true" in x: live[int(t)].add(c[2])
    if 58 not in eng or 60 not in eng: return None
    def at(g, t):
        last = None
        for s in pos[g]:
            if s[0] > t: break
            last = s
        return last[1:] if last else (0, 0)
    t0 = min(eng[58][0], eng[60][0]); first = 58 if eng[58][0] <= eng[60][0] else 60
    gap = abs(eng[58][0] - eng[60][0]); tp = at(tank, t0)
    hall = [f for f in fears if t0 - 1 <= f <= t0 + 120]
    flee = max([d(at(tank, f), at(tank, f + 5)) for f in hall] or [0])
    warded = any(on for tt, on in ward if tt <= t0) and [on for tt, on in ward if tt <= t0][-1]
    j94 = 94 in eng and len((live[int(eng[94][0]) - 1] | live[int(eng[94][0]) - 2]) - guid94) >= 2
    r = dict(lane=lane, first=first, gap=gap, tank_from_spot=d(tp, SPOT), tank_from_hold=d(tp, HOLD), vdist=eng[first][2],
             fight=at(tank, t0 + 8), fears=len(hall), flee=flee, warded=bool(warded), tremor=tremor, j94=j94,
             j94_feared=j94 and any(eng[94][0] - 8 <= f <= eng[94][0] for f in hall),
             j94_tank=d(at(tank, eng[94][0]), eng[94][1]) if j94 else -1,
             deaths=[(round(t - t0), g) for t, g in deaths if t0 <= t <= t0 + 150],
             party_from_hold=statistics.median(d(at(tank + i, t0), HOLD) for i in (1, 3, 4)))
    return r
def main():
    dirs = [a for a in sys.argv[1:] if not a.startswith("--")]; rows = []
    for dd in dirs:
        b = dd.rstrip("/").split("/")[-1]
        for lane in sorted(glob.glob(dd + "/realm*")):
            try:
                if json.load(open(lane + "/terminal.json"))["scenario"].split("-")[1] != "up": continue
                r = run(lane)
            except Exception: continue
            if r: r["batch"] = b; rows.append(r)
    def shape(r):
        if r["gap"] > 45: return "apart"
        if r["first"] == 60 and r["tank_from_spot"] < 4: return "together: patrol reached the tank waiting at the spot"
        if r["first"] == 60: return "together: patrol first, tank elsewhere"
        return "together: pack 1158 first, patrol within 45 s"
    for era, sel in (("group held at the spot (older route)", lambda r: r["party_from_hold"] > 6), ("group held 10 yd back (hold=460)", lambda r: r["party_from_hold"] <= 6)):
        rs = [r for r in rows if sel(r)]
        if not rs: continue
        print(f"== {era}: {len(rs)} runs")
        for k, v in sorted(collections.Counter(shape(r) for r in rs).items()):
            g = [r for r in rs if shape(r) == k]
            print(f"  {k:58s} n={v:3d}  fears on the tank/run {sum(r['fears'] for r in g)/v:.2f}  1194 engaged with >=2 of these still fighting {sum(r['j94'] for r in g):2d}"
                  f" (tank feared just before {sum(r['j94_feared'] for r in g)})  runs with a death {sum(bool(r['deaths']) for r in g)}"
                  f"  fight x median {statistics.median(r['fight'][0] for r in g):.0f}")
    fr = [r for r in rows if r["fears"]]
    print(f"all {len(rows)} runs: tank feared in {len(fr)}, fears {sum(r['fears'] for r in rows)}, flee distance in 5 s median "
          f"{statistics.median([r['flee'] for r in fr] or [0]):.0f} max {max([r['flee'] for r in fr] or [0]):.0f}; tremor totem casts {sum(r['tremor'] for r in rows)}")
    print("fears on the tank by berserkers fought at once:", {k: (sum(1 for r in rows if (r['gap'] <= 45) == k), sum(r['fears'] for r in rows if (r['gap'] <= 45) == k)) for k in (True, False)})
    if "--list" in sys.argv:
        for r in rows:
            print(r["batch"], r["lane"].split("/")[-1], shape(r), f"gap={r['gap']:.0f} spot={r['tank_from_spot']:.0f} vd={r['vdist']:.0f} fears={r['fears']} flee={r['flee']:.0f} j94={r['j94']} deaths={r['deaths']}")
main()
