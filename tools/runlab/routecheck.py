#!/usr/bin/env python3
"""Static route check: flag packs the tank cannot pull from its spot, and pulls that bring other packs along.

Reads the route file and the world DB (spawns, waypoint paths, wander radius, formations, aggro radius). No server.
For each pack it reports:
  reach     closest a member comes to the pull spot (center distance, over spawn, path and wander circle);
  trigger   the center distance at which the route starts the pull (pull= is an edge distance: GetDistance);
  checks    PULL_OUT_OF_RANGE  the pack never comes within the pull spell range of the spot: the tank walks in;
            PULL_CHASE         a moving pack is pulled from beyond spell range: the tank chases it ("reach pull");
            ASSIST <pack>      a member comes within the assistance radius of a pack still alive at that time;
            AGGRO_SPOT/HOLD <pack>  the spot or hold point lies within another live pack's aggro radius (+ margin).
"Alive" = later on the route, or skipped (side=1). Static only: no line of sight, no gameobjects.

usage: routecheck.py --route <file.route> --map <id> --defaults <mysql ro defaults file> [--all]
"""
import argparse
import math
import subprocess

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
PULL_SPELL_RANGE = 29.5     # paladin Avenger's Shield / Hand of Reckoning 30 yd - CONTACT_DISTANCE (PullStrategy)
REACH_SUM = 3.0             # shortcut: bot + creature combat reach, model data not read; read it if a check sits on the edge
ASSIST_RADIUS = 10.0        # worldserver.conf CreatureFamilyAssistanceRadius
AGGRO_MARGIN = 5.0          # aggro radius grows with level difference; HoS heroic mobs are 80-82 vs 80


def query(defaults, sql):
    text = subprocess.check_output([MYSQL, f"--defaults-extra-file={defaults}", "-N", "acore_world", "-e", sql],
                                   text=True)
    return [line.split("\t") for line in text.splitlines()]


def parse_route(path):
    packs = []
    for line in open(path):
        body, _, comment = line.partition("#")
        f = body.split()
        if not f or f[0] not in ("pack", "boss"):
            continue
        kv = dict(x.split("=", 1) for x in f[5:] if "=" in x)
        if "spawns" not in kv:
            continue
        xyz = lambda s: tuple(map(float, s.split(","))) if s else None  # noqa: E731
        packs.append(dict(key=f"{f[0]} {f[1]}", along=float(f[1]), spawns=kv["spawns"].split(","),
                          side=kv.get("side", "0"), pull=float(kv["pull"]) if "pull" in kv else None,
                          spot=xyz(kv.get("from")), hold=xyz(kv.get("hold")), name=comment.strip()))
    return packs


def footprints(defaults, guids):
    """guid -> (entry, aggro radius, list of points it can stand on, wander radius)."""
    ids = ",".join(guids)
    rows = query(defaults, f"SELECT c.guid,c.id,c.position_x,c.position_y,c.wander_distance,c.MovementType,"
                           f"t.detection_range FROM creature c JOIN creature_template t ON t.entry=c.id "
                           f"WHERE c.guid IN ({ids})")
    leader = {m: (lead, float(d)) for lead, m, d in query(defaults, f"SELECT leaderGUID,memberGUID,dist FROM "
                                                                    f"creature_formations WHERE memberGUID IN ({ids})")}
    walkers = ",".join(sorted(set(guids) | {lead for lead, _ in leader.values()}))
    paths = {}
    for g, x, y in query(defaults, f"SELECT a.guid,w.position_x,w.position_y FROM creature_addon a JOIN waypoint_data w "
                                   f"ON w.id=a.path_id WHERE a.guid IN ({walkers}) ORDER BY a.guid,w.point"):
        paths.setdefault(g, []).append((float(x), float(y)))
    out = {}
    for g, entry, x, y, wander, mtype, aggro in rows:
        points = [(float(x), float(y))]
        spread = float(wander) if mtype == "1" else 0.0
        if mtype == "2":
            points += paths.get(g, [])
        if g in leader and leader[g][0] != g:  # a formation member walks its leader's path at its offset
            points += paths.get(leader[g][0], [])
            spread = max(spread, leader[g][1])
        out[g] = (entry, float(aggro), points, spread)
    return out


def closest(points_a, spread_a, points_b, spread_b=0.0):
    return max(0.0, min(math.dist(p, q) for p in points_a for q in points_b) - spread_a - spread_b)


def check(packs, fp):
    report = []
    for p in packs:
        if p["side"] == "1":
            continue
        members = [fp[g] for g in p["spawns"] if g in fp]
        alive = [o for o in packs if o is not p and (o["along"] > p["along"] or o["side"] == "1")]
        flags, reach, trigger = [], None, None
        if p["spot"]:
            spot = [p["spot"][:2]]
            reach = min(closest(m[2], m[3], spot) for m in members)
            if reach > PULL_SPELL_RANGE:
                flags.append("PULL_OUT_OF_RANGE")
            if p["pull"] is not None:
                trigger = p["pull"] + REACH_SUM
                moving = any(len(m[2]) > 1 or m[3] > 0 for m in members)  # a still pack is just walked up to
                if moving and trigger > PULL_SPELL_RANGE and reach < trigger:
                    flags.append("PULL_CHASE")
        for o in alive:
            others = [fp[g] for g in o["spawns"] if g in fp]
            if not others:
                continue
            gap = min(closest(m[2], m[3], x[2], x[3]) for m in members for x in others)
            if gap <= ASSIST_RADIUS:
                flags.append(f"ASSIST {o['key']} ({gap:.1f})")
            for label, point in (("SPOT", p["spot"]), ("HOLD", p["hold"])):
                if point:
                    d = min(closest(x[2], x[3], [point[:2]]) - x[1] for x in others)
                    if d <= AGGRO_MARGIN:
                        flags.append(f"AGGRO_{label} {o['key']} ({d + AGGRO_MARGIN:.1f}<{AGGRO_MARGIN:.0f}+aggro)")
        report.append((p, reach, trigger, flags))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--route", required=True)
    parser.add_argument("--map", required=True)
    parser.add_argument("--defaults", required=True)
    parser.add_argument("--all", action="store_true", help="list packs without findings too")
    args = parser.parse_args()
    packs = parse_route(args.route)
    fp = footprints(args.defaults, sorted({g for p in packs for g in p["spawns"]}))
    print("| along | pack | pull spot reach | pull trigger | findings |\n|---:|---|---:|---:|---|")
    for p, reach, trigger, flags in check(packs, fp):
        if flags or args.all:
            r = f"{reach:.1f}" if reach is not None else ""
            t = f"{trigger:.1f}" if trigger is not None else ""
            print(f"| {p['along']:.0f} | {p['key']} {p['name']} | {r} | {t} | {'; '.join(flags)} |")


if __name__ == "__main__":
    main()
