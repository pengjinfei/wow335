#!/usr/bin/env python3
"""Static check: does the group stand inside a live creature's aggro radius while it waits?

For every route item with hold= (where the whole group is stacked on one point: HoldGroupAt sets every member's "stay"
to the hold), from= (the leader alone) or fight= (the tank's fight point), measure the distance from that point to every
hostile creature still alive when the item is reached - its spawn point, its waypoint path (segments, not only the
vertices), its formation leader's path, minus wander / formation spread - against the core's aggro radius

    R = detection_range - (80 - creature level)        Creature::GetAggroRange, centre to centre, 3-D
      = 20 / 21 / 22 yd for heroic level 80 / 81 / 82   (levels of the heroic template, the higher of min/max)

  INSIDE  d < R        whoever stands on the point is seen
  MARGIN  R <= d < R+M whoever stands M yd off the point towards the creature is seen (default M = 5)

"Alive" = not on a route item that comes earlier in the file with side=0; creatures on no item count as alive.
own = the creature belongs to the item itself (it is what the group waits for there).
Also lists, per route, the packs with neither hold= nor from=: there the leader's stop short is 20.0 yd (centres) from
the nearest member by construction (DungeonRunActions.cpp PULL_DISTANCE - PULL_APPROACH_MARGIN), i.e. on the aggro
radius of a level-80 creature and 1-2 yd inside that of a level 81-82 one.

Static only: no line of sight, no doors, no scripted states (frozen, unattackable until an event), route order taken
as file order. Read-only: SELECT on acore_world.

usage: holdcheck.py --routes <dir with *.route> --defaults <mysql ro defaults file> [--margin 5] [--tsv out.tsv]
"""
import argparse
import math
import struct
import subprocess
from pathlib import Path

MYSQL = "/opt/homebrew/opt/mysql@8.4/bin/mysql"
FACTION_DBC = Path("/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/data/world/dbc/FactionTemplate.dbc")
PLAYER_LEVEL, FLOOR = 80, 8.0
UNIT_FLAG_OFF = 0x2 | 0x100 | 0x2000000      # NON_ATTACKABLE, IMMUNE_TO_PC, NOT_SELECTABLE


def query(defaults, sql):
    text = subprocess.check_output([MYSQL, f"--defaults-extra-file={defaults}", "--protocol=TCP", "--host=127.0.0.1",
                                    "--port=3306", "-N", "acore_world", "-e", sql], text=True)
    return [line.split("\t") for line in text.splitlines()]


def hostile_factions(path=FACTION_DBC):
    b = Path(path).read_bytes()
    _, n, fields, size, _ = struct.unpack_from("<4s4I", b)
    rows = (struct.unpack_from(f"<{fields}I", b, 20 + i * size) for i in range(n))
    return {r[0] for r in rows if r[5] & 1}


def creatures(defaults, map_id, hostile):
    rows = query(defaults,
                 "SELECT c.guid,c.id,b.name,c.position_x,c.position_y,c.position_z,c.wander_distance,c.MovementType,"
                 "COALESCE(h.detection_range,b.detection_range),GREATEST(COALESCE(h.minlevel,b.minlevel),"
                 "COALESCE(h.maxlevel,b.maxlevel)),b.faction,COALESCE(f.leaderGUID,c.guid),COALESCE(f.dist,0),"
                 "COALESCE(a.path_id,0),(c.unit_flags|COALESCE(h.unit_flags,b.unit_flags)) "
                 "FROM creature c JOIN creature_template b ON b.entry=c.id "
                 "LEFT JOIN creature_template h ON h.entry=b.difficulty_entry_1 AND b.difficulty_entry_1>0 "
                 "LEFT JOIN creature_formations f ON f.memberGUID=c.guid LEFT JOIN creature_addon a ON a.guid=c.guid "
                 f"WHERE c.map={int(map_id)} AND b.type<>8 AND (b.flags_extra & 130)=0 AND (c.spawnMask & 2)")
    paths = {}
    for pid, x, y, z in query(defaults, "SELECT w.id,w.position_x,w.position_y,w.position_z FROM waypoint_data w WHERE "
                                        "w.id IN (SELECT a.path_id FROM creature_addon a JOIN creature c ON "
                                        f"c.guid=a.guid WHERE c.map={int(map_id)} AND a.path_id>0) ORDER BY w.id,w.point"):
        paths.setdefault(pid, []).append((float(x), float(y), float(z)))
    out, path_of = {}, {}
    for g, entry, name, x, y, z, wander, mtype, detect, level, faction, lead, dist, pid, uflags in rows:
        if int(faction) not in hostile or int(uflags) & UNIT_FLAG_OFF:
            continue
        path_of[g] = pid if mtype == "2" else "0"
        out[g] = dict(entry=entry, name=name, pts=[(float(x), float(y), float(z))],
                      spread=float(wander) if mtype == "1" else 0.0, level=int(level),
                      radius=max(5.0, float(detect) - (PLAYER_LEVEL - int(level))), leader=lead, dist=float(dist),
                      walks=False)
    for g, c in out.items():
        pid = path_of.get(c["leader"], "0") if c["leader"] != g else path_of[g]
        if pid != "0" and pid in paths:
            c["pts"] = paths[pid]
            c["walks"] = True
            if c["leader"] != g:
                c["spread"] = max(c["spread"], c["dist"])
    return out


def seg_dist(p, a, b):
    """2-D distance from p to segment a-b, and the z at the nearest point."""
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax, by - ay
    f = 0.0 if dx == dy == 0 else max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - (ax + f * dx), p[1] - (ay + f * dy)), a[2] + f * (b[2] - a[2])


def reach(p, c):
    """Closest the creature comes to point p on p's floor (2-D, minus its spread); None when never on that floor."""
    pts = c["pts"]
    best = None
    for a, b in (zip(pts, pts[1:]) if len(pts) > 1 else [(pts[0], pts[0])]):
        d, z = seg_dist(p, a, b)
        if abs(z - p[2]) <= FLOOR and (best is None or d < best):
            best = d
    return None if best is None else max(0.0, best - c["spread"])


def parse_route(path):
    items = []
    for line in open(path):
        body, _, comment = line.partition("#")
        f = body.split()
        if not f or f[0] not in ("pack", "boss", "summoned") or len(f) < 5:
            continue
        kv = dict(x.split("=", 1) for x in f[2:] if "=" in x)
        xyz = lambda s: tuple(map(float, s.split(","))) if s else None  # noqa: E731
        try:
            centre = (float(f[2]), float(f[3]), float(f[4]))
        except ValueError:
            centre = None
        items.append(dict(key=f"{f[0]} {f[1]}", kind=f[0], spawns=[g for g in kv.get("spawns", "").split(",") if g],
                          side=kv.get("side", "0"), hold=xyz(kv.get("hold")), spot=xyz(kv.get("from")),
                          fight=xyz(kv.get("fight")), cc=kv.get("cc"), stay=kv.get("stay"), sent=kv.get("sent"),
                          repeat=kv.get("repeat"), centre=centre, name=comment.strip().split(";")[0][:70]))
    return items


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--routes", required=True)
    ap.add_argument("--defaults", required=True)
    ap.add_argument("--margin", type=float, default=5.0)
    ap.add_argument("--tsv")
    args = ap.parse_args()
    hostile = hostile_factions()
    rows, summary = [], []
    for route in sorted(Path(args.routes).glob("*.route")):
        map_id = route.name.split("-")[0]
        items = parse_route(route)
        mobs = creatures(args.defaults, map_id, hostile)
        owner = {g: it["key"] for it in items for g in it["spawns"]}
        dead = set()
        seen_points = {}
        n_hold = n_bad = 0
        for it in items:
            if it["side"] != "1":
                for kind in ("hold", "from", "fight"):
                    p = it["hold" if kind == "hold" else "spot" if kind == "from" else "fight"]
                    if not p:
                        continue
                    if kind == "hold":
                        n_hold += 1
                    worst = None
                    for g, c in mobs.items():
                        if g in dead:
                            continue
                        d = reach(p, c)
                        if d is None or d >= c["radius"] + args.margin:
                            continue
                        rel = "own" if g in it["spawns"] else owner.get(g, "off-route")
                        rows.append(dict(route=route.name, item=it["key"], what=it["name"], point=kind,
                                         xyz="%.1f,%.1f,%.1f" % p, creature=f"{c['name']} #{g}", level=c["level"],
                                         walks=int(c["walks"]), of=rel, d=round(d, 1), R=c["radius"],
                                         verdict="INSIDE" if d < c["radius"] else "MARGIN", stay=it["stay"] or "",
                                         cc=it["cc"] or ""))
                        if kind == "hold" and (worst is None or d - c["radius"] < worst):
                            worst = d - c["radius"]
                    if kind == "hold" and worst is not None:
                        n_bad += 1
                        seen_points.setdefault(p, worst)
                dead.update(it["spawns"])
        packs = [it for it in items if it["kind"] == "pack" and it["side"] != "1" and not it["sent"] and not it["repeat"]]
        bare = [it for it in packs if not it["hold"] and not it["spot"]]
        chain = [it for it in bare if it["cc"] != "0" and len(it["spawns"]) >= 3]
        lvl81 = [it for it in bare if any(mobs.get(g, {}).get("level", 80) >= 81 for g in it["spawns"])]
        summary.append((route.name, len(packs), n_hold, n_bad, len(seen_points), len(bare), len(chain), len(lvl81)))
    cols = ["route", "item", "what", "point", "xyz", "verdict", "d", "R", "creature", "level", "walks", "of", "stay", "cc"]
    if args.tsv:
        with open(args.tsv, "w") as f:
            print(*cols, sep="\t", file=f)
            for r in rows:
                print(*(r[c] for c in cols), sep="\t", file=f)
    print("| route | packs | items with hold= | of them within R+M of a live creature | distinct hold points flagged | "
          "packs with no hold/from (leader stops at 20.0 yd) | of them cc chain (>=3, no cc=0) | of them with a level "
          ">=81 member |\n|---|---:|---:|---:|---:|---:|---:|---:|")
    for s in summary:
        print("| " + " | ".join(map(str, s)) + " |")
    print("| total | " + " | ".join(str(sum(s[i] for s in summary)) for i in range(1, 8)) + " |")
    print()
    print("| route | item | point | verdict | d | R | nearest offender | walks | belongs to |\n|---|---|---|---|---:|---:|---|---|---|")
    best = {}
    for r in rows:
        k = (r["route"], r["item"], r["point"], r["of"])
        if k not in best or r["d"] - r["R"] < best[k]["d"] - best[k]["R"]:
            best[k] = r
    for r in sorted(best.values(), key=lambda r: (r["route"], float(r["item"].split()[1]), r["point"], r["d"] - r["R"])):
        print(f"| {r['route'].split('.')[0]} | {r['item']} {r['what'][:40]} | {r['point']} | {r['verdict']} | {r['d']} | "
              f"{r['R']:.0f} | {r['creature']} L{r['level']} | {'patrol' if r['walks'] else ''} | {r['of']} |")


if __name__ == "__main__":
    main()
