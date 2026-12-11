#!/usr/bin/env python3
"""Anomaly report for full dungeon runs: states that should not last, found in the events archive.

Checks (each an episode with a start, a duration and the fight it falls in):
  healer_nc_engine   healer alive and in combat, but its AI runs the non-combat engine ("nc" strategy set), which has
                     no combat heals: engine-sync waits for "attackers", a list filtered by line of sight. Only while
                     the others take NC_MIN_GROUP_DPS or more: in quiet stretches (Tribunal between waves) it is
                     harmless - there, nc time near first deaths matched the base rate (48% vs 49%).
  tank_unhealed      tank alive, in combat, under TANK_LOW_PCT health, no heal landed for TANK_UNHEALED_S, while a
                     healer is alive with mana above HEALER_MANA_PCT.
  combat_holder      raidtest reported a creature holding the group in combat while the route stalled.
  drink_blocked      healer out of combat under DRINK_MANA_PCT mana and its drink action IMPOSSIBLE for DRINK_S.
  creature_evade     every group hit on one creature dealt 0 for EVADE_S or longer (EVADE_HITS hits at least): the core
                     flagged its target unreachable (Creature::IsEvadingAttacks) and, from the 5th second, it regains a
                     third of its health every 2 s; detail gives its health from the start to EVADE_AFTER_MS after.
                     Mostly harmless at 97% in a fight's first seconds; it hid a core pathing bug for 22 batches until
                     Falric healed 10% -> 77% and wiped the group (hor 2026-12-11). Also catches immunity phases.

Roles come from the logs: tank = source of tank_state rows, healers = sources of heal_strategies rows.
A run is keyed by batch/realmN. Fights and their route labels come from segments.fights().

usage: anomalies.py --route <file.route> <batch dir>... [--top N]
"""
import argparse
import collections
import gzip
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import segments  # noqa: E402

TANK_LOW_PCT = 50
TANK_UNHEALED_S = 10
HEALER_MANA_PCT = 20
DRINK_MANA_PCT = 40
DRINK_S = 30
EVADE_S = 2
EVADE_HITS = 8
EVADE_AFTER_MS = 5000
UNIT_HP = re.compile(r"^unit:.*? hp=(\d+)/(\d+)")
NC_MIN_GROUP_DPS = 300
MIN_EPISODE_S = {"healer_nc_engine": 5, "tank_unhealed": 0, "combat_holder": 0, "drink_blocked": DRINK_S,
                 "creature_evade": EVADE_S}
HOLDER = re.compile(r"combat_holder:reason=(\S+) .*?name=(.*?) spawn=.*? hp=(\S+)")
HOLDER_GAP_MS = 35000  # raidtest repeats the row about every 30 s
RESOURCE = re.compile(r"hp=(\d+)/(\d+) power_type=\d+ power=(\d+)/(\d+) in_combat=(\w+) alive=(\w+)")


class Tracker:
    """Turns a per-sample condition into episodes [start, end]."""

    def __init__(self):
        self.since = {}
        self.episodes = []

    def update(self, key, t, on, detail=""):
        if on and key not in self.since:
            self.since[key] = (t, detail)
        elif not on and key in self.since:
            start, d = self.since.pop(key)
            self.episodes.append((key, start, t, d))

    def close(self, t):
        for key in list(self.since):
            self.update(key, t, False)


def scan(events_file):
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events_file, "rt")]
    tank = next((r[2] for r in rows if r[1] == "state" and r[7].startswith("tank_state:")), None)
    healers = {r[2] for r in rows if r[1] == "state" and r[7].startswith("heal_strategies:")}
    res, engine, last_heal_on_tank = {}, {}, 0  # run start counts as the last heal
    nc, unhealed, drink = Tracker(), Tracker(), Tracker()
    holders, open_holders = [], {}
    hits = []  # (t, amount) taken by members who are not healers
    unit_hp, entry = collections.defaultdict(list), {}  # creature -> [(t, hp%)], creature -> entry
    zero, evades = {}, []  # creature -> [first, last, hits] of the current run of 0-damage group hits
    end = 0
    for r in rows:
        t = int(r[0])
        end = t
        kind, src, text = r[1], r[2], r[7]
        if kind == "damage" and r[3] in res and r[3] not in healers:
            hits.append((t, int(r[6])))
        if kind == "damage" and src in res and r[3] not in res:
            if int(r[6] or 0) == 0:
                z = zero.setdefault(r[3], [t, t, 0])
                z[1], z[2] = t, z[2] + 1
            elif r[3] in zero:
                evades.append((r[3], *zero.pop(r[3])))
        if kind != "state":
            continue
        if text.startswith("unit:"):
            m = UNIT_HP.match(text)
            if m:
                unit_hp[src].append((t, 100 * int(m[1]) // max(1, int(m[2]))))
                entry[src] = r[5]
        if text.startswith("resource:"):
            m = RESOURCE.search(text)
            if m:
                hp, hpmax, pw, pwmax, combat, alive = m.groups()
                res[src] = dict(hp=100 * int(hp) // max(1, int(hpmax)), mana=100 * int(pw) // max(1, int(pwmax)),
                                combat=combat == "true", alive=alive == "true")
        elif text.startswith("heal_strategies:0:"):
            strategies = text.split("Strategies:", 1)[1]
            engine[src] = "dead" if " dead," in f" {strategies}," else ("nc" if " nc," in f" {strategies}," else "combat")
        elif text.startswith("heal:") and r[3] == tank:
            last_heal_on_tank = t
        elif text.startswith("combat_holder:"):
            m = HOLDER.search(text)
            reason, name, hp = m.groups() if m else ("?", "?", "?")
            # rows repeat while it holds; consecutive rows for one name are one episode
            if name in open_holders and t - open_holders[name][2] <= HOLDER_GAP_MS:
                open_holders[name][2] = t
                open_holders[name][3] = f"{reason} hp={hp}"
            else:
                if name in open_holders:
                    holders.append(tuple(open_holders[name]))
                open_holders[name] = [name, t, t, f"{reason} hp={hp}"]
        elif text.startswith("heal_actions:0:") and src in healers:
            s = res.get(src, {})
            drink.update(src, t, bool(s) and not s["combat"] and s["alive"] and s["mana"] < DRINK_MANA_PCT and
                         "A:drink - IMPOSSIBLE" in text, f"mana {s.get('mana')}%")
        if text.startswith("resource:"):
            for h in healers:
                s = res.get(h)
                nc.update(h, t, bool(s) and s["alive"] and s["combat"] and engine.get(h) == "nc")
            if tank and tank in res:
                s = res[tank]
                low = s["alive"] and s["combat"] and s["hp"] < TANK_LOW_PCT
                able = any(res.get(h, {}).get("alive") and res[h]["mana"] > HEALER_MANA_PCT for h in healers)
                quiet = t - last_heal_on_tank >= TANK_UNHEALED_S * 1000
                unhealed.update("tank", t, low and able and quiet, f"hp {s['hp']}%")
    for tracker in (nc, unhealed, drink):
        tracker.close(end)
    holders += [tuple(h) for h in open_holders.values()]
    evades += [(c, *z) for c, z in zero.items()]
    evading = []
    for c, first, last, n in evades:
        if n < EVADE_HITS or last - first < EVADE_S * 1000:
            continue
        before = [hp for s, hp in unit_hp[c] if s <= first]
        after = [hp for s, hp in unit_hp[c] if first <= s <= last + EVADE_AFTER_MS]
        hp = f"hp {before[-1]}% -> {max(after)}%" if before and after else "hp ?"
        evading.append((f"entry {entry.get(c, '?')} guid {c}", first, last, f"{n} hits, {hp}"))
    busy = []
    for key, start, stop, _ in nc.episodes:
        dps = sum(a for t, a in hits if start <= t <= stop) / max(1.0, (stop - start) / 1000)
        if dps >= NC_MIN_GROUP_DPS:
            busy.append((key, start, stop, f"others take {dps:.0f}/s"))
    return dict(healer_nc_engine=busy, tank_unhealed=unhealed.episodes, drink_blocked=drink.episodes,
                combat_holder=holders, creature_evade=evading)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--route", required=True)
    parser.add_argument("--top", type=int, default=10, help="longest episodes listed per check")
    parser.add_argument("batches", nargs="+")
    args = parser.parse_args()
    by_spawn, by_entry, along = segments.load_route(args.route)

    total = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0, set()]))  # check->fight->[n,s,runs]
    longest = collections.defaultdict(list)
    runs = 0
    for batch in args.batches:
        for events in sorted(Path(batch).glob("realm*/events.tsv.gz")):
            run = f"{Path(batch).name}/{events.parent.name}"
            runs += 1
            fights = segments.fights(events, by_spawn, by_entry)

            def label(t):
                for start, stop, items, _ in fights:
                    if start <= t <= stop + segments.FIGHT_TAIL_MS:
                        routed = sorted(i for i in items if not i.startswith("entry "))
                        return " + ".join(routed or sorted(items))
                return "out of fight"

            for check, episodes in scan(events).items():
                for key, start, stop, detail in episodes:
                    secs = (stop - start) / 1000
                    if secs < MIN_EPISODE_S[check]:
                        continue
                    where = label(start)
                    agg = total[check][where]
                    agg[0] += 1
                    agg[1] += secs
                    agg[2].add(run)
                    longest[check].append((secs, run, start / 1000, key, where, detail))

    print(f"runs: {runs}")
    for check in ("healer_nc_engine", "tank_unhealed", "combat_holder", "drink_blocked", "creature_evade"):
        rows = total[check]
        print(f"\n## {check}\n")
        if not rows:
            print("none")
            continue
        print("| fight | episodes | runs | total s |\n|---|---:|---:|---:|")
        for where, (n, secs, rs) in sorted(rows.items(), key=lambda kv: -kv[1][1]):
            print(f"| {where} | {n} | {len(rs)} | {secs:.0f} |")
        print(f"\nlongest {args.top}:\n")
        print("| s | run | at s | who | fight | detail |\n|---:|---|---:|---|---|---|")
        for secs, run, at, key, where, detail in sorted(longest[check], reverse=True)[:args.top]:
            print(f"| {secs:.0f} | {run} | {at:.0f} | {key} | {where} | {detail} |")


if __name__ == "__main__":
    main()
