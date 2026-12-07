#!/usr/bin/env python3
"""Doc 09 section 9 item 3 (avoid other packs' aggro on the way to a pull): how often is a fight opened by a pack the
leader was not walking at, and was that pack standing at home (the party walked into it) or had it come to the party?

The pack the leader walks at is taken the way DungeonRunAdvanceAction::NextItem picks it: the lowest-along route item
with spawns that is not side=1, none of whose spawns engaged before, and that engages later in the run (an item
never engaged was skipped). A fight whose first engaged route item is
another one is a "walk-in" when that member stood within HOME yd of its spawn at engage (it did not move: the party
came to it), else "came" (patrol, a pack sent by a script, called for help). When the pack taken as walked at does not
engage within NEXT_MS of the fight's start, the leader was not walking at it (it was left for later): "unknown".

usage (repo root): walkin.py --route <file.route> --defaults <ro defaults> <batch dir>...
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

HOME = 8.0
NEXT_MS = 180000  # the pack walked at engages within this of the fight's start, else it is not known
ENG = re.compile(r"victim_dist=([-\d.]+) pos=([-\d.]+),([-\d.]+),([-\d.]+)")


def route_items(path):
    """[(along, key, side)] of items with spawns, in route order."""
    out = []
    for line in Path(path).read_text().splitlines():
        f = line.split("#", 1)[0].split()
        if f and f[0] in ("pack", "boss") and any(x.startswith("spawns=") for x in f):
            out.append((float(f[1]), f"{f[0]} {f[1]}", "side=1" in f))
    return sorted(out)


def run(events, by_spawn, spawn_xyz, items):
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events, "rt")]
    engages = []  # (t, item, drift, victim_dist), every engage of a route item's member
    for r in rows:
        if r[1] == "state" and r[7].startswith("creature_engage"):
            m, e = segments.SPAWN.search(r[7]), ENG.search(r[7])
            item = by_spawn.get(m[1]) if m else None
            if item and e and m[1] in spawn_xyz:
                vd, *pos = map(float, e.groups())
                engages.append((int(r[0]), item, math.dist(pos[:2], spawn_xyz[m[1]][:2]), vd))
    first = {}
    for t, item, _, _ in engages:
        first.setdefault(item, t)
    out = []
    for start, end, fitems, deaths in segments.fights(events, by_spawn, {}):
        inside = [e for e in engages if start - segments.FIGHT_TAIL_MS <= e[0] <= end and e[1] in fitems]
        if not inside:
            continue
        t0, opener, drift, vd = inside[0]
        # items never engaged in the run were skipped (or never there): not walked at
        intended = next((k for _, k, side in items if not side and first.get(k, -1) >= t0), None)
        if opener == intended:
            kind = "planned"
        elif intended is None or first[intended] - t0 > NEXT_MS:
            kind = "unknown"
        else:
            kind = "walk-in" if drift <= HOME else "came"
        out.append((kind, opener, intended, intended in fitems, len(fitems), len(deaths), vd))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--route", required=True)
    ap.add_argument("--defaults", required=True)
    ap.add_argument("batches", nargs="+")
    args = ap.parse_args()
    by_spawn, _, _ = segments.load_route(args.route)
    items = route_items(args.route)
    spawn_xyz = {g: tuple(map(float, (x, y, z))) for g, x, y, z in routecheck.query(
        args.defaults, f"SELECT guid,position_x,position_y,position_z FROM creature WHERE guid IN ({','.join(by_spawn)})")}
    for batch in args.batches:
        files = sorted(Path(batch).glob("realm*/events.tsv.gz"))
        rows = [x for ev in files for x in run(ev, by_spawn, spawn_xyz, items)]
        print(f"\n## {batch} ({len(files)} runs)\n")
        print("| fight opened by | fights | with the intended pack too | more than one item | deaths |\n|---|---:|---:|---:|---:|")
        for kind in ("planned", "walk-in", "came", "unknown"):
            k = [x for x in rows if x[0] == kind]
            print(f"| {kind} | {len(k)} | {sum(x[3] for x in k)} | {sum(x[4] > 1 for x in k)} | {sum(x[5] for x in k)} |")
        w = collections.defaultdict(list)
        for x in rows:
            if x[0] == "walk-in":
                w[(x[1], x[2])].append(x)
        if w:
            print("\nWalk-ins (opener <- while walking at): fights, deaths, victim distance\n")
            for (o, i), v in sorted(w.items(), key=lambda kv: -len(kv[1])):
                print(f"- {o} <- {i}: {len(v)}, deaths {sum(x[5] for x in v)}, "
                      f"victim {min(x[6] for x in v):.0f}-{max(x[6] for x in v):.0f} yd")


if __name__ == "__main__":
    main()
