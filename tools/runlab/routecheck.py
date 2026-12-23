#!/usr/bin/env python3
"""Static route check: flag packs the tank cannot pull from its spot, and pulls that bring other packs along.

Reads the route file and the world DB (spawns, waypoint paths, wander radius, formations, aggro radius). No server.
For each pack it reports:
  reach     closest a member comes to the pull spot (center distance, over spawn, path and wander circle);
  trigger   the center distance at which the route starts the pull (pull= is an edge distance: GetDistance);
  checks    PULL_OUT_OF_RANGE  the pack never comes within the pull spell range of the spot: the tank walks in;
            PULL_CHASE         a moving pack is pulled from beyond spell range: the tank chases it ("reach pull");
            PULL_MARGIN        a moving pack comes less than 7 yd inside the trigger, or never: the tank waits out
                               spotwait= (Nexus 1967: computed 24.4, measured 30.7 from the tank at the spot; fix18);
            NO_HOLD            a moving pack is waited for at from= without hold=: the group stands on the tank there and
                               the pack opens on whoever is nearest (26% of contacts, H5-78; Gundrak 260);
            ASSIST <pack>      a member comes within the assistance radius of a pack still alive at that time;
            AGGRO_SPOT/HOLD <pack>  the spot or hold point lies within another live pack's aggro radius (+ margin);
            CAMP <pack>        another live pack on the same floor (|dz| <= 8) stands closer than --camp-margin to where
                               the fight can be: the pull spot and the hold (a patrol that aggroes the tank at the spot
                               is fought there), or the pack's own spawns when it has neither. Idea from
                               mod-dungeon-clear's ComputeSafeCamp (25 yd normal, 35 heroic); rule only, our own code.
                               Default 30: in HoL archives (51 runs) 46% of pack-fights flagged within 30 yd chained,
                               6% at 30-35 (docs/investigations/camp-margin-2026-12-06).
"Alive" = later on the route, or skipped (side=1). Static only: no line of sight, no gameobjects.

--estimate adds how many creatures a pull of each pack brings (idea from mod-dungeon-clear's EstimateAggroCount, AGPL;
rules only, our own code): the pack, plus every live hostile creature on the same floor (|dz| <= 5) whose aggro radius
reaches where the pack stands or is held; then one hop of assistance (10 yd) from those; each time a counted creature
brings its whole formation. Weight: elite 3, normal 1. Patrols are listed apart, not counted. Not checked: line of sight, doors, path length, linked respawns
(no creature_linked_respawn table here); creatures not on the route count as alive.

usage: routecheck.py --route <file.route> --map <id> --defaults <mysql ro defaults file> [--all] [--estimate]
                     [--camp-margin YD]
"""
import argparse
import math
import struct
import subprocess
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
PULL_SPELL_RANGE = 29.5     # paladin Avenger's Shield / Hand of Reckoning 30 yd - CONTACT_DISTANCE (PullStrategy)
PULL_MARGIN = 7.0
REACH_SUM = 3.0             # shortcut: bot + creature combat reach, model data not read; read it if a check sits on the edge
ASSIST_RADIUS = 10.0        # worldserver.conf CreatureFamilyAssistanceRadius
AGGRO_MARGIN = 5.0          # aggro radius grows with level difference; HoS heroic mobs are 80-82 vs 80
SAME_FLOOR = 5.0
CAMP_FLOOR = 8.0  # HoL 1160's pull spot is 5.4 yd above pack 1165 on a ramp; the tank walks straight down to it
PLAYER_LEVEL = 80
FACTION_DBC = Path(__file__).resolve().parents[2] / "data/world/dbc/FactionTemplate.dbc"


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
    """guid -> (entry, aggro radius, list of points it can stand on, wander radius, spawn z)."""
    if not guids:  # a route of gossips and waves only (Culling of Stratholme)
        return {}
    ids = ",".join(guids)
    rows = query(defaults, f"SELECT c.guid,c.id,c.position_x,c.position_y,c.wander_distance,c.MovementType,"
                           f"t.detection_range,c.position_z FROM creature c JOIN creature_template t ON t.entry=c.id "
                           f"WHERE c.guid IN ({ids})")
    leader = {m: (lead, float(d)) for lead, m, d in query(defaults, f"SELECT leaderGUID,memberGUID,dist FROM "
                                                                    f"creature_formations WHERE memberGUID IN ({ids})")}
    walkers = ",".join(sorted(set(guids) | {lead for lead, _ in leader.values()}))
    paths = {}
    for g, x, y in query(defaults, f"SELECT a.guid,w.position_x,w.position_y FROM creature_addon a JOIN waypoint_data w "
                                   f"ON w.id=a.path_id WHERE a.guid IN ({walkers}) ORDER BY a.guid,w.point"):
        paths.setdefault(g, []).append((float(x), float(y)))
    out = {}
    for g, entry, x, y, wander, mtype, aggro, z in rows:
        points = [(float(x), float(y))]
        spread = float(wander) if mtype == "1" else 0.0
        if mtype == "2":
            points += paths.get(g, [])
        if g in leader and leader[g][0] != g:  # a formation member walks its leader's path at its offset
            points += paths.get(leader[g][0], [])
            spread = max(spread, leader[g][1])
        out[g] = (entry, float(aggro), points, spread, float(z))
    return out


def closest(points_a, spread_a, points_b, spread_b=0.0):
    return max(0.0, min(math.dist(p, q) for p in points_a for q in points_b) - spread_a - spread_b)


def fight_spots(p, members):
    """[(x, y, z)] where the pack can be fought: the pull spot and the hold, else where its members stand."""
    return [x for x in (p["spot"], p["hold"]) if x] or [(*m[2][0], m[4]) for m in members]


def check(packs, fp, camp_margin=30.0):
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
                if moving and reach > trigger - PULL_MARGIN:
                    flags.append(f"PULL_MARGIN ({trigger - reach:.1f})")
            if not p["hold"] and any(len(m[2]) > 1 or m[3] > 0 for m in members):
                flags.append("NO_HOLD")
        for o in alive:
            others = [fp[g] for g in o["spawns"] if g in fp]
            if not others:
                continue
            gap = min(closest(m[2], m[3], x[2], x[3]) for m in members for x in others)
            if gap <= ASSIST_RADIUS:
                flags.append(f"ASSIST {o['key']} ({gap:.1f})")
            camp = [c for c in fight_spots(p, members) if any(abs(c[2] - x[4]) <= CAMP_FLOOR for x in others)]
            if camp:
                d = min(closest(x[2], x[3], [c[:2]]) for x in others for c in camp)
                if d < camp_margin:
                    flags.append(f"CAMP {o['key']} ({d:.1f})")
            for label, point in (("SPOT", p["spot"]), ("HOLD", p["hold"])):
                if point:
                    d = min(closest(x[2], x[3], [point[:2]]) - x[1] for x in others)
                    if d <= AGGRO_MARGIN:
                        flags.append(f"AGGRO_{label} {o['key']} ({d + AGGRO_MARGIN:.1f}<{AGGRO_MARGIN:.0f}+aggro)")
        report.append((p, reach, trigger, flags))
    return report


def hostile_factions(path=FACTION_DBC):
    """FactionTemplate ids whose enemy mask has players (FACTION_MASK_PLAYER = 1)."""
    b = Path(path).read_bytes()
    _, n, fields, size, _ = struct.unpack_from("<4s4I", b)
    rows = (struct.unpack_from(f"<{fields}I", b, 20 + i * size) for i in range(n))
    return {r[0] for r in rows if r[5] & 1}


def map_creatures(defaults, map_id):
    """guid -> dict(points, spread, z, aggro, weight, leader) for every hostile, visible, non-critter creature."""
    hostile = hostile_factions()
    rows = query(defaults, f"SELECT c.guid,c.position_x,c.position_y,c.position_z,c.wander_distance,c.MovementType,"
                           f"t.detection_range,t.maxlevel,t.`rank`,t.faction,COALESCE(f.leaderGUID,c.guid),"
                           f"COALESCE(f.dist,0),COALESCE(a.path_id,0) FROM creature c "
                           f"JOIN creature_template t ON t.entry=c.id "
                           f"LEFT JOIN creature_formations f ON f.memberGUID=c.guid "
                           f"LEFT JOIN creature_addon a ON a.guid=c.guid "
                           f"WHERE c.map={int(map_id)} AND t.type<>8 AND (t.flags_extra & 128)=0")
    paths = {}
    for pid, x, y in query(defaults, "SELECT w.id,w.position_x,w.position_y FROM waypoint_data w WHERE w.id IN "
                                     f"(SELECT a.path_id FROM creature_addon a JOIN creature c ON c.guid=a.guid "
                                     f"WHERE c.map={int(map_id)} AND a.path_id>0) ORDER BY w.id,w.point"):
        paths.setdefault(pid, []).append((float(x), float(y)))
    out, path_of = {}, {}
    for g, x, y, z, wander, mtype, detect, level, rank, faction, lead, dist, pid in rows:
        if int(faction) not in hostile:
            continue
        path_of[g] = pid
        out[g] = dict(points=[(float(x), float(y))], spread=float(wander) if mtype == "1" else 0.0, z=float(z),
                      aggro=max(5.0, float(detect) - (int(level) - PLAYER_LEVEL)) + REACH_SUM,
                      weight=3 if rank != "0" else 1, leader=lead, moving=mtype != "0", dist=float(dist))
    for g, c in out.items():  # a formation member walks its leader's path at its offset
        pid = path_of.get(c["leader"], "0") if c["leader"] != g else path_of[g]
        if pid != "0":
            c["points"] += paths.get(pid, [])
            c["spread"] = max(c["spread"], c["dist"])
    return out


def estimate(packs, mobs):
    """[(pack, guids counted, weight, patrols)] per pack: creatures a pull brings (see module doc). Patrols (a path, or
    in the formation of a creature with one) are not counted but listed when their path comes within aggro of the
    fight or assistance of a counted creature: whether they come depends on when the pull happens."""
    formation = {}
    for g, c in mobs.items():
        formation.setdefault(c["leader"], set()).add(g)
    patrol = {g for g, c in mobs.items() if len(mobs.get(c["leader"], c)["points"]) > 1}

    def reaches(c, pt, z, radius):
        return abs(c["z"] - z) <= SAME_FLOOR and closest(c["points"], c["spread"], [pt]) <= radius

    out = []
    for p in packs:
        if p["side"] == "1":
            continue
        dead = {g for o in packs if o["side"] != "1" and o["along"] < p["along"] for g in o["spawns"]}
        alive = {g: c for g, c in mobs.items() if g not in dead}

        def close(guids):
            return (set().union(*(formation[mobs[g]["leader"]] for g in guids)) & alive.keys()) | guids

        counted = close({g for g in p["spawns"] if g in alive})
        if not counted:
            continue
        # where the fight is: the pack's spawn points (a patrolling pack is met somewhere on its path) and the hold
        region = [(alive[g]["points"][0], alive[g]["z"]) for g in counted]
        if p["hold"]:
            region.append((p["hold"][:2], p["hold"][2]))
        still = {g: c for g, c in alive.items() if g not in patrol}
        counted |= {g for g, c in still.items() if any(reaches(c, pt, z, c["aggro"]) for pt, z in region)}
        counted = close(counted)
        spots = [(alive[g]["points"][0], alive[g]["z"]) for g in counted]
        counted |= {g for g, c in still.items() if any(reaches(c, pt, z, ASSIST_RADIUS) for pt, z in spots)}
        counted = close(counted)
        near = {g for g in patrol & alive.keys() if g not in counted and any(
            reaches(alive[g], pt, z, max(alive[g]["aggro"], ASSIST_RADIUS)) for pt, z in region + spots)}
        out.append((p, counted, sum(alive[g]["weight"] for g in counted), close(near)))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--route", required=True)
    parser.add_argument("--map", required=True)
    parser.add_argument("--defaults", required=True)
    parser.add_argument("--all", action="store_true", help="list packs without findings too")
    parser.add_argument("--estimate", action="store_true", help="list how many creatures a pull of each pack brings")
    parser.add_argument("--camp-margin", type=float, default=30.0, help="CAMP distance, yd")
    args = parser.parse_args()
    packs = parse_route(args.route)
    if args.estimate:
        owner = {g: p["key"] for p in packs for g in p["spawns"]}
        print("| along | pack | own | creatures | weight | from other packs | not on route | patrols nearby |\n"
              "|---:|---|---:|---:|---:|---|---:|---|")

        def packs_of(guids, me):
            keys = {owner.get(g, "not on route") for g in guids} - {me}
            return ", ".join(sorted(keys, key=lambda k: float(k.split()[1]) if k[0] in "bp" else 1e9))

        for p, counted, weight, patrols in estimate(packs, map_creatures(args.defaults, args.map)):
            print(f"| {p['along']:.0f} | {p['key']} {p['name']} | {len(p['spawns'])} | {len(counted)} | {weight} | "
                  f"{packs_of({g for g in counted if g in owner}, p['key'])} | {sum(g not in owner for g in counted)} | "
                  f"{packs_of(patrols, p['key'])} |")
        return
    fp = footprints(args.defaults, sorted({g for p in packs for g in p["spawns"]}))
    print("| along | pack | pull spot reach | pull trigger | findings |\n|---:|---|---:|---:|---|")
    for p, reach, trigger, flags in check(packs, fp, args.camp_margin):
        if flags or args.all:
            r = f"{reach:.1f}" if reach is not None else ""
            t = f"{trigger:.1f}" if trigger is not None else ""
            print(f"| {p['along']:.0f} | {p['key']} {p['name']} | {r} | {t} | {'; '.join(flags)} |")


if __name__ == "__main__":
    main()
