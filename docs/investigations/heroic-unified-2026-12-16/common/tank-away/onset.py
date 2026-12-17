#!/usr/bin/env python3
"""Where the healer stands when the tank's fight starts (read-only).

An onset is a second the tank's in_combat turns true (false the second before) with a creature hitting it within the
next 10 s. For each: the healer's distance to the tank at that second, how long until it is within 40 yd (while the tank
stays in combat, 90 s at most), the healer's first heal after the onset, the tank's lowest health and the deaths in the
30 s after. Listed when the healer starts more than --min yd away (default 40).

usage: onset.py <data dir> [--batches ...] [--min 40] [--list]
"""
import argparse, collections, gzip, json, math, re
from pathlib import Path
import scan

ap = argparse.ArgumentParser()
ap.add_argument("data"); ap.add_argument("--batches", nargs="*"); ap.add_argument("--min", type=float, default=40.0)
ap.add_argument("--list", action="store_true")
args = ap.parse_args()
rows, runs, onsets = [], collections.Counter(), collections.Counter()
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
            pos, res, hit, heals, deaths, map_id, last = {}, {}, set(), set(), collections.Counter(), None, 0
            pulls, stay = set(), []  # seconds the tank's sampled ticks show a pull under way; (second, healer told to stay)
            for line in gzip.open(rd / "events.tsv.gz", "rt"):
                r = line.rstrip("\n").split("\t", 7)
                if len(r) < 8:
                    continue
                s = int(r[0]) // 1000
                last = max(last, s)
                if r[1] == "damage" and r[3] == tank and r[2] not in spec:
                    hit.add(s)
                elif r[1] == "death" and r[2] in spec:
                    deaths[s] += 1
                elif r[1] == "spell" and r[2] == healer and r[4] in scan.SHIELDS:
                    heals.add(s)
                elif r[1] == "state" and r[2] in (tank, healer):
                    t = r[7]
                    if t.startswith("pos:"):
                        pos[(s, r[2])] = tuple(float(v) for v in t[4:].split(","))
                    elif t.startswith("resource:"):
                        m = scan.RES.search(t)
                        if m:
                            mx = int(m.group(2))
                            res[(s, r[2])] = (100.0 * int(m.group(1)) / mx if mx else 0, m.group(3) == "true", m.group(4) == "true")
                            map_id = map_id or r[6]
                    elif t.startswith("heal:") and r[2] == healer:
                        heals.add(s)
                    elif t.startswith("tank_actions:") and r[2] == tank:
                        if "Multiplier pull made" in t or "pull start - OK" in t or "pull action - OK" in t:
                            pulls.add(s)
                    elif t.startswith("heal_strategies:0:") and r[2] == healer:
                        stay.append((s, bool(re.search(r"[ ,]stay(,|$)", t))))
            items = scan.route_items(map_id) if map_id else []
            fight = lambda s: (res.get((s, tank)) or (0, False, False))[1:] == (True, True)
            dist = lambda s: math.dist(pos[(s, tank)], pos[(s, healer)]) if (s, tank) in pos and (s, healer) in pos else None
            for s in range(1, last + 1):
                if not fight(s) or fight(s - 1) or not any(x in hit for x in range(s, s + 11)):
                    continue
                hs, d = res.get((s, healer)), dist(s)
                if not hs or not hs[2] or d is None:
                    continue
                onsets[(group, scen)] += 1
                if d <= args.min:
                    continue
                arrive = next((x - s for x in range(s, min(last, s + 90) + 1) if not fight(x) or (dist(x) is not None and dist(x) <= 40)), None)
                still_fighting = arrive is not None and fight(s + arrive)
                first_heal = next((x - s for x in range(s, min(last, s + 90) + 1) if x in heals), None)
                lo = min((res[(x, tank)][0] for x in range(s, min(last, s + 60) + 1) if (x, tank) in res and res[(x, tank)][2]), default=100.0)
                dead = sum(deaths[x] for x in range(s, min(last, s + 60) + 1))
                rows.append(dict(group=group, run=f"{batch}/{rd.name}", scen=scen, s=s, d=d, arrive=arrive if still_fighting else None,
                                 first_heal=first_heal, lo=lo, dead=dead, item=scan.nearest_item(items, pos[(s, tank)]),
                                 hcombat=hs[1], pull=any(x in pulls for x in range(s - 10, s + 4)),
                                 held=next((h for x, h in reversed(stay) if x <= s), False)))
if args.list:
    for e in sorted(rows, key=lambda e: (e["scen"], e["item"], e["run"])):
        print(f"{e['group']:8s} {e['run']:10s} {e['scen']:6s} {e['s']:5d}s {e['item']:14s} healer {e['d']:4.0f} yd "
              f"within40_after={e['arrive']}s first_heal_after={e['first_heal']}s tank_lo60={e['lo']:.0f}% dead60={e['dead']} healer_in_combat={int(e['hcombat'])} pull={int(e['pull'])} held={int(e['held'])}")
print(f"\nonsets with the healer more than {args.min:.0f} yd from the tank: runs / all onsets / far onsets / of them >60 yd / "
      "tank <25% or a death within 60 s")
for scen in sorted({s for _, s in runs}) + ["total"]:
    line = f"{scen:7s}"
    for group, _ in scan.GROUPS:
        sel = [e for e in rows if e["group"] == group and (scen == "total" or e["scen"] == scen)]
        n = sum(v for (g, s), v in runs.items() if g == group and (scen == "total" or s == scen))
        o = sum(v for (g, s), v in onsets.items() if g == group and (scen == "total" or s == scen))
        line += f" | {group[:4]} n={n:2d} {o:4d} {len(sel):3d} {sum(1 for e in sel if e['d'] > 60):3d} {sum(1 for e in sel if e['lo'] < 25 or e['dead']):3d}"
    print(line)
print("\nfar onsets by how the fight began (all groups): no pull seen / pull seen; and of each, healer more than 60 yd; bad")
for label, f in (("no pull", lambda e: not e["pull"]), ("pull", lambda e: e["pull"])):
    sel = [e for e in rows if f(e)]
    print(f"  {label:8s} {len(sel):3d}  >60yd {sum(1 for e in sel if e['d'] > 60):3d}  held {sum(1 for e in sel if e['held']):3d}  "
          f"bad {sum(1 for e in sel if e['lo'] < 25 or e['dead']):3d}  median within40 "
          f"{sorted([e['arrive'] for e in sel if e['arrive'] is not None] or [0])[len([e for e in sel if e['arrive'] is not None]) // 2]}s")
