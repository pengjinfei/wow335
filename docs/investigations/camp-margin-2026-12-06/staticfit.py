#!/usr/bin/env python3
"""Does routecheck's static CAMP flag predict the chain pulls seen in archives? Pairs (opener -> later pack) over all
given batches. usage (repo root): staticfit.py --route R --map M --defaults D <batch dir>..."""
import argparse
import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/runlab"))
import campfit  # noqa: E402
import routecheck  # noqa: E402
import segments  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--route", required=True)
ap.add_argument("--map", required=True)
ap.add_argument("--defaults", required=True)
ap.add_argument("batches", nargs="+")
args = ap.parse_args()

packs = routecheck.parse_route(args.route)
fp = routecheck.footprints(args.defaults, sorted({g for p in packs for g in p["spawns"]}))
static = {}
for p, _, _, flags in routecheck.check(packs, fp, camp_margin=1e9):
    for f in flags:
        if f.startswith("CAMP "):
            key, d = f[5:].rsplit(" (", 1)
            static[(p["key"], key)] = min(static.get((p["key"], key), 1e9), float(d[:-1]))
along = {p["key"]: p["along"] for p in packs}

by_spawn, _, _ = segments.load_route(args.route)
pack_spawns = collections.defaultdict(list)
for g, key in by_spawn.items():
    pack_spawns[key].append(g)
spawn_xyz = {g: tuple(map(float, r)) for g, *r in routecheck.query(
    args.defaults, f"SELECT guid,position_x,position_y,position_z FROM creature WHERE guid IN ({','.join(by_spawn)})")}
seen = collections.defaultdict(lambda: [0, 0])
for b in args.batches:
    for ev in sorted(Path(b).glob("realm*/events.tsv.gz")):
        for opener, key, d, chained in campfit.run(ev, by_spawn, spawn_xyz, pack_spawns):
            if along.get(key, 0) > along.get(opener, 1e9):
                seen[(opener, key)][0] += 1
                seen[(opener, key)][1] += chained

print("| static CAMP yd | pairs | pairs chained >= 1/3 of fights | pack-fights | chained |\n|---|---:|---:|---:|---:|")
lo = 0
for hi in (15, 20, 25, 30, 35, 45, 1e9):
    ps = [k for k in seen if lo <= static.get(k, 1e9) < hi]
    print(f"| {lo}–{hi if hi < 1e9 else '∞'} | {len(ps)} | {sum(3 * seen[k][1] >= seen[k][0] for k in ps)} | "
          f"{sum(seen[k][0] for k in ps)} | {sum(seen[k][1] for k in ps)} |")
    lo = hi
print("\nPairs chained in >= 1/3 of fights (>= 3 fights), with their static CAMP distance\n")
print("| opener | pack | fights | chained | static CAMP yd |\n|---|---|---:|---:|---:|")
for k, (n, c) in sorted(seen.items(), key=lambda kv: along[kv[0][0]]):
    if n >= 3 and 3 * c >= n:
        s = static.get(k)
        print(f"| {k[0]} | {k[1]} | {n} | {c} | {f'{s:.1f}' if s is not None else '—'} |")
