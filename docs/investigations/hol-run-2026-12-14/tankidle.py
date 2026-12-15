"""Seconds the tank sat in the non-combat engine (engine=1) while in combat and a creature was attacking another member.
Episodes are printed with start, length, the creature and its victim. Usage: tankidle.py <realm dir>..."""
import gzip
import re
import sys
from pathlib import Path

tot_runs = tot_sec = tot_ep = 0
for a in sys.argv[1:]:
    d = Path(a)
    tank, members = None, set()
    idle = {}      # second -> tank idle in combat
    onmember = {}  # second -> (unit, victim) of a creature attacking a non-tank member
    with gzip.open(d / "events.tsv.gz", "rt") as f:
        for line in f:
            c = line.rstrip("\n").split("\t")
            if len(c) < 8 or c[1] != "state":
                continue
            s = int(c[0]) // 1000
            x = c[7]
            if x.startswith("tank_state:"):
                tank = c[2]
                idle[s] = "engine=1" in x and "combat=true" in x and "alive=true" in x
            elif x.startswith("pos:"):
                members.add(c[2])
            elif x.startswith("unit:") and "combat=true" in x and "alive=true" in x and c[3] not in ("0", tank):
                onmember.setdefault(s, (c[2], c[3], c[5]))
    secs = sorted(s for s, v in idle.items() if v and s in onmember and onmember[s][1] in members)
    eps, start, prev = [], None, None
    for s in secs:
        if start is None or s > prev + 2:
            if start is not None:
                eps.append((start, prev))
            start = s
        prev = s
    if start is not None:
        eps.append((start, prev))
    tot_runs += 1
    tot_sec += len(secs)
    tot_ep += len(eps)
    print(d, len(secs), [(a, b - a + 1, onmember[a]) for a, b in eps if b - a >= 1])
print("TOTAL runs", tot_runs, "seconds", tot_sec, "episodes", tot_ep)
