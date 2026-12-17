"""Supplement audit.py with boss overlap, traversal times and approaches to node 704.
Usage: python3 timing.py <batch dir> ..."""
import csv
import gzip
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


def scan(lines):
    tank = None
    along, groups, times, states = {}, {}, {}, defaultdict(set)
    seen, statues, first, waves, dead = set(), {}, {}, [], {}
    pos, points, idle = {}, [], False
    for line in lines:
        t, k, s, d, p, e, v, x = line.rstrip('\n').split('\t', 7)
        t = int(t)
        if x.startswith('tank_state:'):
            tank = s
        elif x.startswith('route_progress:'):
            for mark in (284, 349, 420, 575, 688, 787):
                if float(x.split('=')[1].split()[0]) >= mark:
                    along.setdefault(mark, t)
        elif x.startswith('team_stage:'):
            idle = 'in_combat=0' in x
        elif x.startswith('pos:'):
            pos[s] = tuple(map(float, x[4:].split(',')[:2]))
            if s == tank and 700 in times and 715 not in times:
                points.append((t, pos[s], idle))
        elif x.startswith('creature_engage:'):
            spawn = int(re.search(r'spawn_id=(\d+)', x)[1])
            seen.add(spawn)
            for group, members in ((324, (126885, 126898, 126914)), (330, (126981,)),
                                   (700, (126947, 126948, 126959)), (715, (126982,))):
                if spawn in members:
                    groups[s] = group
                    times.setdefault(group, t)
            if e in ('28961', '28965'):
                if not waves or t - waves[-1] > 1000:
                    waves.append(t)
                statues[s] = (len(waves), d == tank)
        elif x.startswith('unit:'):
            if s in groups and 'alive=true combat=true' in x:
                states[groups[s]].add(t)
            if s in statues and 'alive=false' in x:
                dead.setdefault(s, t)
        elif k == 'damage' and s in pos and d in statues and int(v) > 0:
            first.setdefault(d, (s, p))
    assert tank
    spells = Counter(p for guid, (actor, p) in first.items() if statues[guid][1] and actor != tank)
    # Count movement in the direction of 704 during a combat break; this does not identify the issuing action.
    forward = 0
    for (t, a, u), (t2, b, w) in zip(points, points[1:]):
        if not (u and w and t2 - t <= 1500):
            continue
        length = math.dist(a, b)
        toward = math.dist(a, (1335.8, -112.4)) - math.dist(b, (1335.8, -112.4))
        if length >= 3 and toward >= 0.98 * length and b[1] > -140 and b[1] > a[1]:
            forward += 1
    def seconds(a, b):
        return round((along[b] - along[a]) / 1000) if a in along and b in along else ''
    overlap = len(states[324] & states[330])
    gap = times[324] - times[330] if 324 in times and 330 in times else ''
    wave1 = [s for s, (wave, _) in statues.items() if wave == 1]
    end = round((max(dead[s] for s in wave1) - waves[0]) / 1000) if wave1 and all(s in dead for s in wave1) else ''
    return [gap, overlap, len({126885, 126898, 126914} - seen), seconds(284, 349), seconds(420, 575),
            seconds(688, 787), forward, end, sum(spells.values()), spells['42859'], spells['59159'], spells['42917']]


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('batch realm gap324_ms overlap324 absent324 s324 pit_s s700 toward704 wave1_s other scorch storm nova'.split())
    for batch in map(Path, sys.argv[1:]):
        for run in sorted(batch.glob('realm*')):
            with gzip.open(run / 'events.tsv.gz', 'rt') as f:
                out.writerow([batch.name, run.name, *scan(f)])
