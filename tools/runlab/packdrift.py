#!/usr/bin/env python3
"""Route vs. reality: where does each route pack really stand when its fight starts?

A route file lists every pack at its DB spawn point; hold=, from= and the item order are chosen around that point.
A creature that is somewhere else when the group meets it (a scripted walk, a patrol, a wander) makes all of them wrong:
Gundrak's rhino (spawn 127207) is listed at its spawn, 68 yd from where a script parks it, on the raised platform.

For every spawn on a route item this reads, from archived runs, the creature's position in its first creature_engage
row of the run (the creature has not chased yet: that is where it stood) and compares it with the DB spawn point.

  drift   median 2-D distance spawn point -> engage point, yd (p90 after the slash)
  dz      median engage z - spawn z
  soft    runs in which the creature's first victim was a member other than the tank (the lowest member guid)
  moves   what the DB says: still / wander <r> / path <farthest waypoint from spawn> / formation (walks a leader's path)
  script  smart_scripts rows for the entry or guid with a movement action (53 wp start, 69 move to pos, 97 jump,
          101 set home, 232/233 waypoint path), and the template's C++ ScriptName
  flags   MOVED    DB says still, yet the median engage point is > --drift yd from the spawn: something moves it
          ROAMS    DB says it moves and p90 drift > --drift: the item's point is one of many places it is met at
          FLOOR    |dz| > 5: met on another level than the route says
          NOSPOT   MOVED/ROAMS and the item has no from= (the leader walks to the listed point, not to the creature)

Not checked: summons (spawn_id 0), creatures never engaged in the archive, timed action lists (source_type 9).
Read-only: SELECT on acore_world.

usage: packdrift.py --routes <dir with *.route> --defaults <mysql ro defaults file> [--drift 8] [--all] <batch dir>...
"""
import argparse
import glob
import gzip
import math
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from routecheck import parse_route, query  # noqa: E402

MOVE_ACTIONS = "53,69,97,101,232,233"
ENGAGE = re.compile(r"pos=([-\d.]+),([-\d.]+),([-\d.]+) .*spawn_id=(\d+)")


def engages(lane):
    """(map id, {spawn guid: (x, y, z, first victim is a non-tank)}) for one archived run: each creature's first engage."""
    first, map_id, members = {}, None, set()
    with gzip.open(lane + "/events.tsv.gz", "rt", errors="replace") as f:
        for line in f:
            if "\tstate\t" not in line:
                continue
            c = line.rstrip("\n").split("\t")
            if len(c) < 8:
                continue
            if c[7].startswith("pos:"):
                members.add(int(c[2]))
            elif map_id is None and c[7].startswith("unit:"):
                map_id = c[6]
            elif c[7].startswith("creature_engage:"):
                m = ENGAGE.search(c[7])
                if m and m.group(4) != "0":
                    first.setdefault(m.group(4), (*map(float, m.group(1, 2, 3)), int(c[3])))
    tank = min(members, default=0)
    return map_id, {g: (*v[:3], v[3] in members and v[3] != tank) for g, v in first.items()}


def db_facts(defaults, guids):
    """guid -> dict(entry, name, xyz, moves, script)."""
    ids = ",".join(guids)
    out = {}
    for g, entry, name, x, y, z, wander, mtype, script in query(
            defaults, f"SELECT c.guid,c.id,t.name,c.position_x,c.position_y,c.position_z,c.wander_distance,"
                      f"c.MovementType,t.ScriptName FROM creature c JOIN creature_template t ON t.entry=c.id "
                      f"WHERE c.guid IN ({ids})"):
        out[g] = dict(entry=entry, name=name, xyz=(float(x), float(y), float(z)), script=script,
                      moves=f"wander {float(wander):.0f}" if mtype == "1" else "still", smart=set())
    for g, x, y in query(defaults, f"SELECT a.guid,w.position_x,w.position_y FROM creature_addon a JOIN waypoint_data w "
                                   f"ON w.id=a.path_id WHERE a.guid IN ({ids})"):
        far = math.dist(out[g]["xyz"][:2], (float(x), float(y)))
        out[g]["moves"] = f"path {max(far, float(out[g]['moves'].split()[1]) if out[g]['moves'][0] == 'p' else 0):.0f}"
    for member, lead in query(defaults, f"SELECT memberGUID,leaderGUID FROM creature_formations WHERE memberGUID "
                                        f"IN ({ids}) AND leaderGUID<>memberGUID AND leaderGUID IN "
                                        f"(SELECT guid FROM creature_addon WHERE path_id>0)"):
        if out[member]["moves"] == "still":
            out[member]["moves"] = f"formation {lead}"
    entries = ",".join(sorted({f["entry"] for f in out.values()}))
    smart = {}
    for owner, action in query(defaults, f"SELECT DISTINCT entryorguid,action_type FROM smart_scripts WHERE "
                                         f"source_type=0 AND action_type IN ({MOVE_ACTIONS}) AND "
                                         f"(entryorguid IN ({entries}) OR entryorguid IN (-{ids.replace(',', ',-')}))"):
        smart.setdefault(owner, set()).add(action)
    for g, f in out.items():
        f["smart"] = smart.get(f["entry"], set()) | smart.get("-" + g, set())
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--routes", required=True)
    parser.add_argument("--defaults", required=True)
    parser.add_argument("--drift", type=float, default=8.0, help="flag distance, yd")
    parser.add_argument("--all", action="store_true", help="list spawns without flags too")
    parser.add_argument("batches", nargs="+")
    args = parser.parse_args()

    seen = {}  # map id -> spawn guid -> [engage xyz per run]
    runs = {}
    for lane in sorted(p for b in args.batches for p in glob.glob(b + "/realm*") if Path(p, "events.tsv.gz").exists()):
        map_id, first = engages(lane)
        runs[map_id] = runs.get(map_id, 0) + 1
        for g, xyz in first.items():
            seen.setdefault(map_id, {}).setdefault(g, []).append(xyz)

    print("| route | item | spawn | creature | runs met/all | soft | moves | script | drift med/p90 | dz | "
          "median engage point | flags |\n|---|---|---|---|---:|---:|---|---|---:|---:|---|---|")
    for route in sorted(glob.glob(args.routes + "/*.route")):
        map_id = Path(route).name.split("-")[0]
        packs = [p for p in parse_route(route) if p["side"] != "1"]
        guids = sorted({g for p in packs for g in p["spawns"]})
        if not guids or map_id not in runs:
            continue
        facts = db_facts(args.defaults, guids)
        for p in packs:
            for g in p["spawns"]:
                pts, f = seen[map_id].get(g, []), facts.get(g)
                if not pts or not f:
                    continue
                d = sorted(math.dist(f["xyz"][:2], q[:2]) for q in pts)
                med, p90 = statistics.median(d), d[min(len(d) - 1, int(len(d) * 0.9))]
                dz = statistics.median(q[2] - f["xyz"][2] for q in pts)
                flags = []
                if f["moves"] == "still" and med > args.drift:
                    flags.append("MOVED")
                if f["moves"] != "still" and p90 > args.drift:
                    flags.append("ROAMS")
                if abs(dz) > 5:
                    flags.append("FLOOR")
                if flags and flags != ["FLOOR"] and not p["spot"]:
                    flags.append("NOSPOT")
                if flags or args.all:
                    at = ",".join(f"{statistics.median(q[i] for q in pts):.1f}" for i in range(3))
                    script = " ".join(filter(None, ["smart " + "/".join(sorted(f["smart"])) if f["smart"] else "",
                                                    f["script"]]))
                    print(f"| {Path(route).stem} | {p['key']} | {g} | {f['name']} | {len(pts)}/{runs[map_id]} | "
                          f"{sum(q[3] for q in pts)} | {f['moves']} | {script} | {med:.1f}/{p90:.1f} | {dz:+.1f} | {at} | {' '.join(flags)} |")


if __name__ == "__main__":
    main()
