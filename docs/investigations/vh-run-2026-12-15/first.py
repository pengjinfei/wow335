"""Count first engagement and early melee, one observation per spawned creature."""
import collections
import gzip
from pathlib import Path
import sys

kind = {entry: name for name, entries in {
    "adds": (30661, 30961, 30662, 30962, 30663, 30918, 30664, 30963),
    "elite": (30666, 30667, 30668, 32191),
    "keeper": (30660, 30695, 30893),
}.items() for entry in entries}


def scan(run):
    members, first, swings = set(), {}, []
    tank = None
    with gzip.open(run / "events.tsv.gz", "rt") as events:
        for line in events:
            t, event, src, dst, spell, entry, amount, info = line.rstrip("\n").split("\t", 7)
            if event == "state":
                if info.startswith("tank_state:"):
                    tank = src
                elif info.startswith("resource:hp="):
                    members.add(src)
                elif info.startswith("creature_engage:") and int(entry) in kind:
                    first.setdefault(src, (int(t), kind[int(entry)], dst))
            elif event == "damage" and spell == "0" and int(entry) in kind and int(amount) > 0:
                swings.append((int(t), src, dst))
    assert tank in members and len(members) == 5 and first, run
    early = collections.defaultdict(list)
    for t, src, dst in swings:
        if src in first and dst in members and dst != tank and 0 <= t - first[src][0] <= 1000:
            early[src].append((t, dst))
    for group in ("keeper", "adds", "elite"):
        ids = [s for s in first if first[s][1] == group]
        targets = collections.Counter(first[s][2] for s in ids)
        bursts = []
        by_target = collections.defaultdict(list)
        for t, dst in sorted(hit for s in ids for hit in early[s]):
            times = by_target[dst]
            times.append(t)
            if len(times) >= 3 and t - times[-3] <= 100:
                bursts.append((t, dst))
                times.clear()
        yield group, (len(ids), targets[tank], sum(targets[v] for v in members - {tank}),
                      sum(bool(early[s]) for s in ids), len(bursts))
        for t, dst in bursts:
            print(run, group, t, dst)


if __name__ == "__main__":
    totals = collections.defaultdict(list)
    runs = sorted(Path(sys.argv[1]).glob("realm*/events.tsv.gz"))
    assert runs
    for events in runs:
        for group, row in scan(events.parent):
            totals[group].append(row)
    print(len(runs), "runs: group engaged first_tank first_other_player melee_non_tank_1s triples_in_100ms")
    for group, rows in totals.items():
        print(group, *map(sum, zip(*rows)))

