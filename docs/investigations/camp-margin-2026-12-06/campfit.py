#!/usr/bin/env python3
"""Backtest for routecheck's CAMP margin: how close did the party come to a pack that was not yet engaged, and did that
pack join the fight?

For every fight (segments.fights) and every route pack not engaged before the fight started, take the closest any
member came to one of its spawn points (same floor, |dz| <= 5; positions are 1 Hz samples joined by straight lines)
between the fight's start and the moment the pack was engaged (or the fight's end). The pack the fight opened with is
left out: that one was meant. A pack engaged inside the fight is "chained".

Pack positions are spawn points: a patrolling pack is measured where it spawned.

usage (repo root): campfit.py --route <file.route> --defaults <ro defaults> <batch dir>...
"""
import argparse
import collections
import gzip
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/runlab"))
import routecheck  # noqa: E402
import segments  # noqa: E402

SAME_FLOOR = 5.0
BINS = (10, 15, 20, 25, 30, 35, 45)


def seg_dist(p, a, b):
    """Distance in x, y from p to the segment a-b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = dx * dx + dy * dy
    u = 0.0 if n == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / n))
    return math.dist(p[:2], (a[0] + u * dx, a[1] + u * dy))


assert seg_dist((0, 1), (-1, 0, 0), (1, 0, 0)) == 1 and seg_dist((3, 0), (0, 0, 0), (1, 0, 0)) == 2


def closest(tracks, spots, t0, t1):
    best = math.inf
    for track in tracks.values():
        for (ta, a), (tb, b) in zip(track, track[1:]):
            if tb < t0 or ta > t1:
                continue
            for s in spots:
                if abs(a[2] - s[2]) <= SAME_FLOOR or abs(b[2] - s[2]) <= SAME_FLOOR:
                    best = min(best, seg_dist(s, a, b))
    return best


def run(events, by_spawn, spawn_xyz, pack_spawns):
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events, "rt")]
    members = {r[2] for r in rows if r[1] == "state" and r[7].startswith("resource:")}
    tracks, engaged = collections.defaultdict(list), {}
    for r in rows:
        if r[1] != "state":
            continue
        if r[7].startswith("pos:") and r[2] in members:
            tracks[r[2]].append((int(r[0]), tuple(map(float, r[7][4:].split(",")))))
        elif r[7].startswith("creature_engage"):
            m = segments.SPAWN.search(r[7])
            item = by_spawn.get(m[1]) if m else None
            if item:
                engaged.setdefault(item, int(r[0]))
    out = []
    for start, end, items, _ in segments.fights(events, by_spawn, {}):
        inside = sorted((engaged[i], i) for i in items if i in engaged)
        if not inside:
            continue
        opener = inside[0][1]
        for key, spawns in pack_spawns.items():
            if key == opener or engaged.get(key, math.inf) < start:
                continue
            t1 = engaged[key] if key in items else end
            d = closest(tracks, [spawn_xyz[g] for g in spawns if g in spawn_xyz], start, t1)
            if d <= BINS[-1]:
                out.append((opener, key, d, key in items))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--route", required=True)
    ap.add_argument("--defaults", required=True)
    ap.add_argument("batches", nargs="+")
    args = ap.parse_args()
    by_spawn, _, _ = segments.load_route(args.route)
    pack_spawns = collections.defaultdict(list)
    for g, key in by_spawn.items():
        pack_spawns[key].append(g)
    spawn_xyz = {g: tuple(map(float, (x, y, z))) for g, x, y, z in routecheck.query(
        args.defaults, f"SELECT guid,position_x,position_y,position_z FROM creature WHERE guid IN ({','.join(by_spawn)})")}

    for batch in args.batches:
        rows = [r for ev in sorted(Path(batch).glob("realm*/events.tsv.gz"))
                for r in run(ev, by_spawn, spawn_xyz, pack_spawns)]
        print(f"\n## {batch} ({len(list(Path(batch).glob('realm*/events.tsv.gz')))} runs)\n")
        print("| closest member, yd | pack-fights | chained | share |\n|---|---:|---:|---:|")
        lo = 0
        for hi in BINS:
            b = [c for _, _, d, c in rows if lo <= d < hi]
            print(f"| {lo}–{hi} | {len(b)} | {sum(b)} | {100 * sum(b) / max(1, len(b)):.0f}% |")
            lo = hi
        pairs = collections.defaultdict(list)
        for opener, key, d, c in rows:
            pairs[(opener, key)].append((d, c))
        print("\nChained pairs (opener → pack): fights, chained, median closest yd\n")
        print("| opener | pack | fights | chained | median yd |\n|---|---|---:|---:|---:|")
        for (o, k), v in sorted(pairs.items(), key=lambda kv: -sum(c for _, c in kv[1])):
            if any(c for _, c in v):
                ds = sorted(d for d, _ in v)
                print(f"| {o} | {k} | {len(v)} | {sum(c for _, c in v)} | {ds[len(ds) // 2]:.1f} |")


if __name__ == "__main__":
    main()
