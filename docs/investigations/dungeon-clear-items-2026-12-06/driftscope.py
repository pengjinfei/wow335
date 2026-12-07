#!/usr/bin/env python3
"""How often does a pack engage away from where it spawned, and does that fight chain?

The dungeon-run leader walks at a pack member's live position, so a patrol walking off draws the leader after it; a
chase leash (doc 09 P3) would stop that walk once the member is more than LEASH yd from where the leader picked it.
Proxy here: the member's distance from its spawn point when it engaged ("drift at engage"). A fight is "chained" when
it has more than one route item. "hot": at engage the member stood within HOT yd (2D, |dz| <= 8) of a spawn of a route
pack not yet engaged - the leash's "inside a bystander's aggro" case.

usage (repo root): driftscope.py --route <file.route> --defaults <ro defaults> <batch dir>...
"""
import argparse
import collections
import gzip
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/runlab"))
import routecheck  # noqa: E402
import segments  # noqa: E402

LEASH, HOT, FLOOR = 15.0, 20.0, 8.0
POS = re.compile(r" pos=([-\d.]+),([-\d.]+),([-\d.]+)")


def run(events, by_spawn, spawn_xyz):
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events, "rt")]
    first = {}  # item -> (t, drift, pos) of its first engaged member
    for r in rows:
        if r[1] == "state" and r[7].startswith("creature_engage"):
            m, p = segments.SPAWN.search(r[7]), POS.search(r[7])
            item = by_spawn.get(m[1]) if m else None
            if item and p and item not in first and m[1] in spawn_xyz:
                pos = tuple(map(float, p.groups()))
                first[item] = (int(r[0]), math.dist(pos[:2], spawn_xyz[m[1]][:2]), pos)
    out = []
    for _, _, items, deaths in segments.fights(events, by_spawn, {}):
        engaged = sorted((first[i][0], i) for i in items if i in first)
        if not engaged:
            continue
        t0 = engaged[0][0]
        for t, item in engaged:
            if t - t0 > 3000:  # only what engaged as the fight opened: later drift is the fight's own
                break
            _, drift, pos = first[item]
            hot = any(math.dist(pos[:2], spawn_xyz[g][:2]) <= HOT and abs(pos[2] - spawn_xyz[g][2]) <= FLOOR
                      for g, k in by_spawn.items() if k != item and g in spawn_xyz and first.get(k, (math.inf,))[0] >= t)
            out.append((item, drift, hot, len(engaged) > 1, len(deaths)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--route", required=True)
    ap.add_argument("--defaults", required=True)
    ap.add_argument("batches", nargs="+")
    args = ap.parse_args()
    by_spawn, _, _ = segments.load_route(args.route)
    spawn_xyz = {g: tuple(map(float, (x, y, z))) for g, x, y, z in routecheck.query(
        args.defaults, f"SELECT guid,position_x,position_y,position_z FROM creature WHERE guid IN ({','.join(by_spawn)})")}
    for batch in args.batches:
        rows = [x for ev in sorted(Path(batch).glob("realm*/events.tsv.gz")) for x in run(ev, by_spawn, spawn_xyz)]
        far = [x for x in rows if x[1] > LEASH]
        print(f"\n## {batch}: items engaged as a fight opened {len(rows)}, chained {sum(x[3] for x in rows)}; "
              f"drift > {LEASH:.0f} yd {len(far)} (chained {sum(x[3] for x in far)}, hot {sum(x[2] for x in far)})")
        hc = [x for x in far if x[2] and x[3]]
        print(f"  drifted, hot and chained: {len(hc)} fights, {sum(x[4] for x in hc)} deaths; "
              f"all fights opened by an item: {sum(x[4] for x in rows)} deaths")
        c = collections.Counter((x[0], x[2], x[3]) for x in far)
        for (item, hot, chained), n in sorted(c.items(), key=lambda kv: -kv[1]):
            ds = sorted(x[1] for x in far if x[0] == item)
            print(f"  {item}: {n}x hot={hot} chained={chained} drift {ds[0]:.0f}-{ds[-1]:.0f} yd")


if __name__ == "__main__":
    main()
