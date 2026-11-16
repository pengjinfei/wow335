#!/usr/bin/env python3
"""Per-segment ledger for full dungeon runs: where groups fight, chain-pull, die and wipe.

A run is split into fights by team_stage (fighting / out_of_combat). Every creature engaged in a fight is mapped to its
route item: pack/boss lines by spawn guid, summoned/boss lines by entry. Deaths belong to the fight they happen in; a
fight in which all five members die is a wipe. A fight with more than one route item is a chain pull.

All runs count, finished or not (filtering on finished runs biases towards early wipes). A run is keyed by its
directory (batch/realmN), never by run id alone: run ids repeat across realms.

usage: segments.py --route <file.route> <batch dir>... [--min-runs N] [--names <mysql defaults file>]
"""
import argparse
import collections
import gzip
import re
import statistics
import subprocess
from pathlib import Path

MEMBERS = 5
FIGHT_TAIL_MS = 3000  # deaths logged just after the last "fighting" sample still belong to that fight
SPAWN = re.compile(r"spawn_id=(\d+)")


def load_route(path):
    """Return (by_spawn, by_entry, along) maps from a .route file."""
    by_spawn, by_entry, along = {}, {}, {}
    for line in Path(path).read_text().splitlines():
        parts = line.split("#", 1)
        fields = parts[0].split()
        if not fields or fields[0] not in ("pack", "boss", "summoned"):
            continue
        comment = parts[1].strip() if len(parts) > 1 else ""
        key = f"{fields[0]} {fields[1]}"
        along[key] = (float(fields[1]), comment)
        for field in fields:
            if field.startswith("spawns="):
                for guid in field[7:].split(","):
                    by_spawn[guid] = key
            elif field.startswith("entry=") and fields[0] != "pack":
                for entry in field[6:].split(","):
                    by_entry.setdefault(entry, key)
    return by_spawn, by_entry, along


def fights(events_file, by_spawn, by_entry):
    """Yield (start_ms, end_ms, items, deaths) per fight; deaths is a list of member guids."""
    rows = [line.rstrip("\n").split("\t", 7) for line in gzip.open(events_file, "rt")]
    members = {r[2] for r in rows if r[1] == "state" and r[7].startswith("resource:")}
    out, current = [], None
    for r in rows:
        t = int(r[0])
        if r[1] == "state" and r[7].startswith("team_stage:"):
            fighting = r[7].startswith("team_stage:fighting")
            if fighting and current is None:
                current = [t, t, set(), []]
            elif fighting:
                current[1] = t
            elif current is not None:
                out.append(current)
                current = None
        elif r[1] == "state" and r[7].startswith("creature_engage"):
            m = SPAWN.search(r[7])
            guid = m[1] if m else "0"
            item = by_spawn.get(guid) or by_entry.get(r[5]) or f"entry {r[5]}"
            target = current if current is not None else (out[-1] if out and t - out[-1][1] <= FIGHT_TAIL_MS else None)
            if target is None:  # an engage just before the first "fighting" sample opens the fight
                current = target = [t, t, set(), []]
            target[2].add(item)
        elif r[1] == "death" and r[2] in members:
            target = current if current is not None else (out[-1] if out and t - out[-1][1] <= FIGHT_TAIL_MS else None)
            if target is not None:
                target[3].append(r[2])
    if current is not None:
        out.append(current)
    return out


def entry_names(defaults, entries):
    if not defaults or not entries:
        return {}
    sql = "SELECT entry,name FROM creature_template WHERE entry IN (%s)" % ",".join(sorted(entries))
    text = subprocess.check_output(["/opt/homebrew/opt/mysql@8.4/bin/mysql", f"--defaults-extra-file={defaults}", "-N", "acore_world", "-e", sql],
                                   text=True)
    return dict(line.split("\t", 1) for line in text.splitlines())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--route", required=True)
    parser.add_argument("--min-runs", type=int, default=3, help="hide segments reached by fewer runs")
    parser.add_argument("--names", help="mysql defaults file (read-only account) to name unrouted entries")
    parser.add_argument("batches", nargs="+")
    args = parser.parse_args()

    by_spawn, by_entry, along = load_route(args.route)
    seg = collections.defaultdict(lambda: dict(runs=set(), chained=set(), death_runs=set(), deaths=0, wipes=set(),
                                               secs=[]))
    combos = collections.Counter()
    combo_wipes = collections.Counter()
    ends = collections.Counter()
    runs = 0
    for batch in args.batches:
        for events in sorted(Path(batch).glob("realm*/events.tsv.gz")):
            run = f"{Path(batch).name}/{events.parent.name}"
            runs += 1
            last_wipe = None
            for start, end, items, deaths in fights(events, by_spawn, by_entry):
                routed = sorted(i for i in items if not i.startswith("entry "))
                if not items:
                    continue
                wipe = len(set(deaths)) >= MEMBERS
                label = " + ".join(routed or sorted(items))
                if len(routed) > 1:
                    combos[label] += 1
                    combo_wipes[label] += wipe
                for item in items:
                    s = seg[item]
                    s["runs"].add(run)
                    s["secs"].append((end - start) / 1000)
                    if len(routed) > 1 and item in routed:
                        s["chained"].add(run)
                    if deaths:
                        s["death_runs"].add(run)
                        s["deaths"] += len(deaths)
                    if wipe:
                        s["wipes"].add(run)
                if wipe:
                    last_wipe = label
            ends[last_wipe or "no wipe"] += 1

    names = entry_names(args.names, {k.split()[1] for k in seg if k.startswith("entry ")})

    def order(key):
        return (along[key][0] if key in along else 1e9, key)

    def describe(key):
        if key in along:
            return f"{key} {along[key][1]}".strip()
        return f"{key} {names.get(key.split()[1], '')}".strip()

    def table(keys):
        print("| along | segment | runs | chained | runs with a death | deaths | wipes | wipe % | median fight s |")
        print("|---:|---|---:|---:|---:|---:|---:|---:|---:|")
        for key in keys:
            s = seg[key]
            n = len(s["runs"])
            if n < args.min_runs:
                continue
            a = f"{along[key][0]:.0f}" if key in along else ""
            print(f"| {a} | {describe(key)} | {n} | {len(s['chained'])} | {len(s['death_runs'])} | {s['deaths']} | "
                  f"{len(s['wipes'])} | {100 * len(s['wipes']) / n:.0f}% | {statistics.median(s['secs']):.0f} |")

    wiped = runs - ends["no wipe"]
    print(f"runs: {runs}, wiped: {wiped} ({100 * wiped / max(1, runs):.0f}%)\n")
    print("Deaths in a chain pull count for every route item of that fight.\n")
    table(sorted((k for k in seg if k in along), key=order))
    print("\n## Where runs wiped (fight of the last wipe)\n")
    print("| fight | runs | share of wipes |\n|---|---:|---:|")
    for label, n in ends.most_common():
        if label != "no wipe":
            print(f"| {label} | {n} | {100 * n / max(1, wiped):.0f}% |")
    print("\n## Chain pulls (fights with more than one route item)\n")
    print("| items | fights | wipes |\n|---|---:|---:|")
    for label, n in combos.most_common(15):
        print(f"| {label} | {n} | {combo_wipes[label]} |")
    print("\n## Engaged creatures not on the route (critters, boss adds, summons): they share the fight's outcome\n")
    table(sorted(k for k in seg if k not in along))


if __name__ == "__main__":
    main()
