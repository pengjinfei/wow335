#!/usr/bin/env python3
"""Offline check of the rule "a healer in combat with no fighting group member within heal range walks to the tank":
the seconds it would have been true in the archives (distance only: sight is not in the event stream).

A second counts when the healer is alive with in_combat=true, at least one other living member has in_combat=true, and
the nearest such member is more than RANGE (40) yd away. Stretches of at least 3 s (gaps of 1 s allowed), with the
tank's lowest health during it and whether the healer moved (path over 0.5 yd/s).

usage: wouldfire.py <data dir> [--batches ...] [--list]
"""
import argparse, collections, gzip, json, math
from pathlib import Path
import scan

RANGE = 40.0
ap = argparse.ArgumentParser()
ap.add_argument("data"); ap.add_argument("--batches", nargs="*"); ap.add_argument("--list", action="store_true")
args = ap.parse_args()
rows, runs = [], collections.Counter()
for group, batches in scan.GROUPS:
    for batch in batches:
        if args.batches and batch not in args.batches:
            continue
        for rd in sorted((Path(args.data) / batch).glob("realm*")):
            term = rd / "terminal.json"
            if not term.exists():
                continue
            scen = json.loads(term.read_text()).get("scenario", "?").replace("heroic-", "").split("-run")[0]
            spec = scan.roster(rd)
            tank = next((g for g, s in spec.items() if s == "paladin_prot"), None)
            healer = next((g for g, s in spec.items() if s == "priest_disc"), None)
            if not tank or not healer:
                continue
            runs[(group, scen)] += 1
            pos, res, last, map_id = collections.defaultdict(dict), collections.defaultdict(dict), 0, None
            for line in gzip.open(rd / "events.tsv.gz", "rt"):
                r = line.rstrip("\n").split("\t", 7)
                if len(r) < 8 or r[1] != "state" or r[2] not in spec:
                    continue
                s = int(r[0]) // 1000
                last = max(last, s)
                if r[7].startswith("pos:"):
                    pos[s][r[2]] = tuple(float(v) for v in r[7][4:].split(","))
                elif r[7].startswith("resource:"):
                    m = scan.RES.search(r[7])
                    if m:
                        mx = int(m.group(2))
                        res[s][r[2]] = (100.0 * int(m.group(1)) / mx if mx else 0, m.group(3) == "true", m.group(4) == "true")
                        map_id = map_id or r[6]
            items = scan.route_items(map_id) if map_id else []

            def fire(s):
                h = res[s].get(healer)
                if not h or not h[1] or not h[2] or healer not in pos[s]:
                    return False
                d = [math.dist(pos[s][healer], pos[s][g]) for g, v in res[s].items() if g != healer and v[1] and v[2] and g in pos[s]]
                return bool(d) and min(d) > RANGE

            start = prev = None
            for s in range(last + 2):
                if s <= last and fire(s):
                    start = s if start is None else start
                    prev = s
                elif start is not None and s - prev > 1:
                    if prev - start + 1 >= 3:
                        path = sum(math.dist(pos[x][healer], pos[x + 1][healer]) for x in range(start, prev) if healer in pos[x] and healer in pos[x + 1])
                        lo = min((res[x][tank][0] for x in range(start, prev + 1) if tank in res[x] and res[x][tank][2]), default=100.0)
                        rows.append(dict(group=group, run=f"{batch}/{rd.name}", scen=scen, start=start, end=prev, lo=lo,
                                         still=path < 0.5 * (prev - start + 1),
                                         item=scan.nearest_item(items, pos[start][tank]) if tank in pos[start] else "?"))
                    start = None
if args.list:
    for e in sorted(rows, key=lambda e: (e["scen"], e["item"], e["run"])):
        print(f"{e['group']:8s} {e['run']:10s} {e['scen']:6s} {e['start']:5d}-{e['end']:<5d} {e['end'] - e['start'] + 1:3d}s {e['item']:14s} "
              f"tank_lo={e['lo']:.0f}% healer {'still' if e['still'] else 'moving'}")
print("\nper dungeon: runs | stretches / seconds / of them healer standing / of those 10 s or longer")
for scen in sorted({s for _, s in runs}) + ["total"]:
    line = f"{scen:7s}"
    for group, _ in scan.GROUPS:
        sel = [e for e in rows if e["group"] == group and (scen == "total" or e["scen"] == scen)]
        n = sum(v for (g, s), v in runs.items() if g == group and (scen == "total" or s == scen))
        line += (f" | {group[:4]} n={n:2d} {len(sel):3d} {sum(e['end'] - e['start'] + 1 for e in sel):4d}s {sum(1 for e in sel if e['still']):3d} "
                 f"{sum(1 for e in sel if e['still'] and e['end'] - e['start'] + 1 >= 10):3d}")
    print(line)
