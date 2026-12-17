#!/usr/bin/env python3
"""Tank fights away from the healer: scan of full-run event archives (read-only).

Per run, sampled once a second from events.tsv.gz (tank = paladin_prot, healer = priest_disc, from rosters/):

  a  FAR    tank alive, in_combat=true and hit by a creature within the last 3 s; healer alive and more than
            FAR_YD (40) from the tank (3d). Consecutive seconds, gaps of 1 s allowed, at least 5 s.
            how = nc (healer's combat flag off for more than half of it: held at the hold or on its way), still (in
            combat, moved under 0.5 yd/s) or moving. a>60 = farthest over 60 yd; a_still0 = still and no heal at all.
  b  STILL  healer alive, in_combat=true, every position within 1 yd of the first for at least 10 s, no heal by
            the healer in that time (no "heal:" row with src=healer, no Power Word: Shield / Pain Suppression cast),
            tank alive and in_combat=true throughout.
            b_need = some living member below 65% during it; b_far = healer more than 40 yd from the tank for at
            least half of it.
  c  bad    from the start of the segment to 30 s after its end: the tank below 25%, or a member's death.

Segments are attributed to the route item (pack/boss line of the route file) nearest the tank at the segment start.

usage: scan.py <data dir> [--batches r1 r2 ...] [--list a|b] [--tsv out.tsv]
"""
import argparse
import collections
import gzip
import json
import math
import re
from pathlib import Path

ROUTES = Path("/Users/nowcoder/IdeaProjects/github/wow335/azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes")
GROUPS = [("baseline", ["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8"]),
          ("fixed", ["v1", "v2", "v3", "v4", "v5", "v6", "v7", "v8", "f1", "f2", "f3"]),
          ("fix3", ["f4", "f5"]),
          ("merged", ["g1", "g2", "h1", "h2"])]
FAR_YD = 40.0
RES = re.compile(r"hp=(\d+)/(\d+) .*in_combat=(\w+) alive=(\w+)")
SHIELDS = {"48066", "48065", "33206"}  # Power Word: Shield, Pain Suppression


def route_items(map_id):
    items = []
    for path in ROUTES.glob(f"{map_id}-*.route"):
        for line in path.read_text().splitlines():
            p = line.split()
            if len(p) >= 5 and p[0] in ("pack", "boss", "summoned"):
                try:
                    items.append((p[0], p[1], float(p[2]), float(p[3]), float(p[4])))
                except ValueError:
                    pass
    return items


def nearest_item(items, pos):
    best = None
    for kind, along, x, y, z in items:
        d = math.dist(pos, (x, y, z))
        if best is None or d < best[0]:
            best = (d, f"{kind} {along}")
    return best[1] if best else "?"


def roster(run_dir):
    spec = {}
    for path in (run_dir / "rosters").glob("*.tsv"):
        guid = s = None
        for line in path.read_text().splitlines():
            k, _, v = line.partition("\t")
            if k == "guid":
                m = re.search(r"Low: (\d+)", v)
                guid = m.group(1) if m else None
            elif k == "spec":
                s = v
        if guid and s:
            spec[guid] = s
    return spec


def scan(run_dir):
    spec = roster(run_dir)
    tank = next((g for g, s in spec.items() if s == "paladin_prot"), None)
    healer = next((g for g, s in spec.items() if s == "priest_disc"), None)
    if not tank or not healer:
        return None
    members = set(spec)
    pos, res = collections.defaultdict(dict), collections.defaultdict(dict)
    tank_hit, heals, deaths = set(), set(), collections.defaultdict(list)
    map_id = None
    last = 0
    for line in gzip.open(run_dir / "events.tsv.gz", "rt"):
        r = line.rstrip("\n").split("\t", 7)
        if len(r) < 8:
            continue
        s = int(r[0]) // 1000
        last = max(last, s)
        kind, src, dst, text = r[1], r[2], r[3], r[7]
        if kind == "damage":
            if dst == tank and src not in members:
                tank_hit.add(s)
        elif kind == "spell":
            if src == healer and r[4] in SHIELDS:
                heals.add(s)
        elif kind == "death":
            if src in members:
                deaths[s].append(src)
        elif kind == "state" and src in members:
            if text.startswith("pos:"):
                pos[s][src] = tuple(float(v) for v in text[4:].split(","))
            elif text.startswith("resource:"):
                m = RES.search(text)
                if m:
                    mx = int(m.group(2))
                    res[s][src] = (100.0 * int(m.group(1)) / mx if mx else 0.0, m.group(3) == "true", m.group(4) == "true")
                    if map_id is None:
                        map_id = r[6]
            elif text.startswith("heal:") and src == healer:
                heals.add(s)
    items = route_items(map_id) if map_id else []

    def state(s, who):
        return res.get(s, {}).get(who)

    def tank_fighting(s):
        st = state(s, tank)
        return bool(st and st[2] and st[1])

    def healer_dist(s):
        a, b = pos.get(s, {}).get(tank), pos.get(s, {}).get(healer)
        return math.dist(a, b) if a and b else None

    def bad_after(start, end):
        lo, dead = 100.0, 0
        for x in range(start, min(last, end + 30) + 1):
            st = state(x, tank)
            if st and st[2]:
                lo = min(lo, st[0])
            dead += len(deaths.get(x, []))
        return lo, dead

    segs = []
    # a: far while the tank is being hit
    flag = {}
    for s in range(last + 1):
        hs, d = state(s, healer), healer_dist(s)
        flag[s] = bool(tank_fighting(s) and any(x in tank_hit for x in (s, s - 1, s - 2, s - 3))
                       and hs and hs[2] and d is not None and d > FAR_YD)
    start = prev = None
    for s in range(last + 2):
        if flag.get(s):
            start = s if start is None else start
            prev = s
        elif start is not None and s - prev > 1:
            if prev - start + 1 >= 5:
                ds = [healer_dist(x) for x in range(start, prev + 1) if healer_dist(x) is not None]
                lo, dead = bad_after(start, prev)
                segs.append(dict(kind="a", start=start, end=prev, item=nearest_item(items, pos[start][tank]),
                                 dmax=max(ds), tank_lo=lo, dead=dead,
                                 hc=sum(1 for x in range(start, prev + 1) if (state(x, healer) or (0, 0, 0))[1]),
                                 hpath=sum(math.dist(pos[x][healer], pos[x + 1][healer]) for x in range(start, prev)
                                           if healer in pos.get(x, {}) and healer in pos.get(x + 1, {})),
                                 heals=sum(1 for x in range(start, prev + 1) if x in heals)))
            start = None
    # b: healer in combat, standing still, no heal, tank in combat
    s = 0
    while s <= last:
        hs = state(s, healer)
        p0 = pos.get(s, {}).get(healer)
        if not (hs and hs[2] and hs[1] and p0 and tank_fighting(s) and s not in heals):
            s += 1
            continue
        e = s
        while e + 1 <= last:
            h2, p2 = state(e + 1, healer), pos.get(e + 1, {}).get(healer)
            if not (h2 and h2[2] and h2[1] and p2 and math.dist(p0, p2) <= 1.0 and tank_fighting(e + 1)
                    and (e + 1) not in heals):
                break
            e += 1
        if e - s + 1 >= 10:
            ds = [healer_dist(x) for x in range(s, e + 1) if healer_dist(x) is not None]
            need = min((v[0] for x in range(s, e + 1) for v in res.get(x, {}).values() if v[2]), default=100.0)
            lo, dead = bad_after(s, e)
            segs.append(dict(kind="b", start=s, end=e, item=nearest_item(items, pos[s][tank]) if tank in pos[s] else "?",
                             dmax=max(ds) if ds else 0.0, far=sum(1 for d in ds if d > FAR_YD) * 2 >= len(ds),
                             need=need, tank_lo=lo, dead=dead, tank_hit=sum(1 for x in range(s, e + 1) if x in tank_hit)))
        s = e + 1
    return segs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("--batches", nargs="*")
    ap.add_argument("--list", default="")
    ap.add_argument("--tsv", default="")
    args = ap.parse_args()
    rows = []
    runs = collections.Counter()
    for group, batches in GROUPS:
        for batch in batches:
            if args.batches and batch not in args.batches:
                continue
            for run_dir in sorted((Path(args.data) / batch).glob("realm*")):
                term = run_dir / "terminal.json"
                if not term.exists() or not (run_dir / "events.tsv.gz").exists():
                    continue
                scen = json.loads(term.read_text()).get("scenario", "?").replace("heroic-", "").split("-run")[0]
                segs = scan(run_dir)
                if segs is None:
                    continue
                runs[(group, scen)] += 1
                for e in segs:
                    e.update(group=group, run=f"{batch}/{run_dir.name}", scen=scen,
                             bad=e["tank_lo"] < 25 or e["dead"] > 0)
                    if e["kind"] == "a":
                        secs = e["end"] - e["start"] + 1
                        # what the healer was doing: not flagged in combat (held at the hold or following on its way),
                        # in combat and walking, or in combat and standing (under 0.5 yd/s)
                        e["how"] = ("nc" if e["hc"] * 2 < secs else "still" if e["hpath"] < 0.5 * secs else "moving")
                    rows.append(e)
    if args.tsv:
        with open(args.tsv, "w") as out:
            out.write("group\trun\tscen\tkind\tstart\tend\tsecs\titem\tdmax\ttank_lo\tdead\tbad\tneed\tfar\textra\n")
            for e in rows:
                extra = (f"healer_in_combat_s={e['hc']} heal_s={e['heals']} healer_path={e['hpath']:.0f} how={e['how']}"
                         if e["kind"] == "a" else f"tank_hit_s={e['tank_hit']}")
                out.write(f"{e['group']}\t{e['run']}\t{e['scen']}\t{e['kind']}\t{e['start']}\t{e['end']}\t"
                          f"{e['end'] - e['start'] + 1}\t{e['item']}\t{e['dmax']:.0f}\t{e['tank_lo']:.0f}\t{e['dead']}\t"
                          f"{int(e['bad'])}\t{e.get('need', 0):.0f}\t{int(e.get('far', True))}\t{extra}\n")
    for e in rows:
        if args.list and e["kind"] == args.list:
            print(f"{e['group']:8s} {e['run']:10s} {e['scen']:6s} {e['kind']} {e['start']:5d}-{e['end']:<5d} "
                  f"{e['end'] - e['start'] + 1:3d}s {e['item']:14s} dmax={e['dmax']:.0f} tank_lo={e['tank_lo']:.0f}% "
                  f"dead={e['dead']} " + (f"need={e['need']:.0f}% far={int(e['far'])}" if e["kind"] == "b" else
                                         f"healer_in_combat_s={e['hc']} heal_s={e['heals']} how={e['how']}"))
    scens = sorted({s for _, s in runs})
    cols = [("a", lambda e: e["kind"] == "a"), ("a>60", lambda e: e["kind"] == "a" and e["dmax"] > 60),
            ("a_nc", lambda e: e["kind"] == "a" and e["how"] == "nc"),
            ("a_still", lambda e: e["kind"] == "a" and e["how"] == "still"),
            ("a_still0", lambda e: e["kind"] == "a" and e["how"] == "still" and e["heals"] == 0),
            ("a_bad", lambda e: e["kind"] == "a" and e["bad"]),
            ("b", lambda e: e["kind"] == "b"), ("b_need", lambda e: e["kind"] == "b" and e["need"] < 65),
            ("b_far", lambda e: e["kind"] == "b" and e["far"]),
            ("b_bad", lambda e: e["kind"] == "b" and e["bad"]),
            ("b_far_bad", lambda e: e["kind"] == "b" and e["far"] and e["bad"])]
    print("\nper dungeon: runs | " + " ".join(c for c, _ in cols) + "   (a also: seconds)")
    for scen in scens:
        line = f"{scen:7s}"
        for group, _ in GROUPS:
            n = runs[(group, scen)]
            sel = [e for e in rows if e["group"] == group and e["scen"] == scen]
            secs = sum(e["end"] - e["start"] + 1 for e in sel if e["kind"] == "a")
            line += f" | {group[:4]} n={n:2d} " + " ".join(f"{sum(1 for e in sel if f(e)):3d}" for _, f in cols) + f" ({secs:4d}s)"
        print(line)
    line = "total  "
    for group, _ in GROUPS:
        n = sum(v for (g, _), v in runs.items() if g == group)
        sel = [e for e in rows if e["group"] == group]
        secs = sum(e["end"] - e["start"] + 1 for e in sel if e["kind"] == "a")
        line += f" | {group[:4]} n={n:2d} " + " ".join(f"{sum(1 for e in sel if f(e)):3d}" for _, f in cols) + f" ({secs:4d}s)"
    print(line)


if __name__ == "__main__":
    main()
