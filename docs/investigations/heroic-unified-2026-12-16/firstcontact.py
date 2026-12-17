"""Fights a non-tank opened: a creature's first engage on a non-tank member while the group was out of combat.

One row per fight start (engages inside the same second are one start). "since" is how long the previous fight had
been over: a few seconds means the group was turning around after a kill (the tank walks back to the hold point, the
others follow to where it stood); long means someone walked into a pack on the way. "taken" is what creatures did to
that member in the next 10 s.

usage: firstcontact.py <batch or realm dir>... [--max-since S]
"""
import collections
import gzip
import json
from pathlib import Path
import sys


def scan(lane):
    tank, fighting, ended, along, rows, pending = None, False, None, 0, [], []
    for line in gzip.open(lane / "events.tsv.gz", "rt"):
        t, kind, src, dst, _, entry, amount, text = line.rstrip("\n").split("\t", 7)
        t = int(t) / 1000
        for row in pending:
            if kind == "damage" and dst == row["who"] and int(entry or 0) and t <= row["t"] + 10:
                row["taken"] += int(amount)
        if text.startswith("tank_state:") and tank is None:
            tank = src
        elif text.startswith("route_progress:along="):
            along = int(text[21:].split()[0])
        elif text.startswith("team_stage:"):
            now = text.startswith("team_stage:fighting")
            if fighting and not now:
                ended = t
            fighting = now
        elif text.startswith("creature_engage:") and "victim_member=true" in text and "Type: Player" not in text:
            if not fighting and tank and dst != tank and not (rows and t - rows[-1]["t"] < 1):
                row = dict(lane=f"{lane.parent.name}/{lane.name}", t=t, who=dst, entry=entry, along=along, taken=0,
                           since=round(t - ended, 1) if ended is not None else -1,
                           dist=text.split("victim_dist=")[1].split()[0])
                rows.append(row)
                pending.append(row)
        pending = [row for row in pending if t <= row["t"] + 10]
    return rows


def main():
    limit = float(sys.argv[sys.argv.index("--max-since") + 1]) if "--max-since" in sys.argv else None
    per = collections.defaultdict(lambda: [0, 0, 0])
    for arg in (Path(a) for a in sys.argv[1:] if not a.startswith("--") and Path(a).is_dir()):
        for lane in sorted(arg.glob("realm*")) or [arg]:
            if not (lane / "events.tsv.gz").exists():
                continue
            name = json.loads((lane / "terminal.json").read_text())["scenario"]
            per[name][0] += 1
            for row in scan(lane):
                if limit is not None and not 0 <= row["since"] <= limit:
                    continue
                per[name][1] += 1
                per[name][2] += row["taken"]
                print(name, *(f"{k}={v}" for k, v in row.items()), sep="\t")
    print()
    for name, (runs, starts, taken) in sorted(per.items()):
        print(f"{name}\truns={runs}\tnon_tank_first={starts}\ttaken_10s={taken}")


if __name__ == "__main__":
    main()
