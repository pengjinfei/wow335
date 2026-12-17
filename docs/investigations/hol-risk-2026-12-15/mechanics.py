"""HoL full-run mechanism counts. One row per realm, using the same spawn groups even when a pull is split."""
import csv
import gzip
import math
import re
import sys
from collections import defaultdict
from pathlib import Path


def scan(path):
    tank = rogue = healer = None
    start, group, party, sparks, dying = {}, {}, defaultdict(dict), defaultdict(list), defaultdict(list)
    hits, blasts, feints, energy, risk = [], [], [], {}, []
    for line in gzip.open(path / 'events.tsv.gz', 'rt'):
        ts, kind, src, dst, spell, entry, val, x = line.rstrip('\n').split('\t', 7)
        t = int(ts)
        if kind == 'state':
            if x.startswith('tank_state:'):
                tank = src
            elif x.startswith('heal_actions:'):
                healer = src
            elif x.startswith('resource:') and 'power_type=3 ' in x:
                rogue = src
                energy[t] = int(re.search(r' power=(\d+)', x)[1])
            elif x.startswith('pos:'):
                party[t][src] = tuple(map(float, x[4:].split(',')[:2]))
            elif x.startswith('creature_engage:'):
                spawn = int(re.search(r'spawn_id=(\d+)', x)[1])
                start.setdefault(spawn, t)
                group[src] = spawn
            elif x.startswith('unit:pos=') and 'alive=true' in x:
                pt = tuple(map(float, x.split()[0][9:].split(',')[:2]))
                if entry == '28926':
                    sparks[t].append(pt)
                if entry == '28585' and dst == tank:
                    hp, full = map(int, re.search(r'hp=(\d+)/(\d+)', x).groups())
                    if 0 < 2 * hp <= full:
                        dying[round(t / 100)].append(pt)
        if kind == 'damage' and int(val) > 0:
            if spell == '59141' and group.get(src) in (126947, 126948) and dst == tank:
                hits.append(t)
            if spell == '22424' and entry == '28585' and dst == rogue:
                blasts.append((t, int(val)))
        if kind == 'spell' and src == rogue and spell == '48659':
            feints.append(t)
    assert tank and healer and rogue and start.get(126982)
    end = start[126982]
    for t in hits:
        if t < end:
            risk.extend(w for w, team in party.items() if t < w <= t+1800 and w < end and tank in team
                        and math.dist(team[tank], (1332.38, -102.08)) < 32)
    close = steps = better = 0
    trial = []
    for w, team in party.items():
        if rogue in team and dying.get(round(w / 100)):
            near = [math.dist(team[rogue], p) for p in dying[round(w / 100)]]
            if (min(near) < 5 and sum(d <= 12 for d in near) >= 2 and
                    (not trial or w-trial[-1] >= 10000) and not any(w-10000 < t < w for t in feints)
                    and energy[max(t for t in energy if t <= w+50)] >= 20):
                trial.append(w)
        if not sparks.get(w) or healer not in team or len(team) != 5:
            continue
        for member, p in team.items():
            if member in (tank, healer):
                continue
            peers = [q for m, q in team.items() if m != member]
            sep = min(math.dist(p, q) for q in peers)
            close += sep <= 13
            if (sep > 13 or min(math.dist(p, q) for q in sparks[w]) >= 14 or
                    math.dist(p, team[healer]) > 35):
                continue
            # Geometric screen only. No collision, path, movement lock or idle-pack veto in this estimate.
            safe = []
            for j in range(16):
                a = j * math.pi / 8
                xy = p[0] + 10*math.cos(a), p[1] + 10*math.sin(a)
                reach = math.dist(xy, team[healer])
                if reach <= 35 and min(math.dist(xy, q) for q in sparks[w]) >= 14:
                    safe.append((reach, min(14, min(math.dist(xy, q) for q in peers))))
            if safe:
                steps += 1
                best = max(d for _, d in safe)
                better += best < 14 and best - min(safe)[1] >= 2
    burst = simulated = actual = 0
    for t, _ in blasts:
        recent = [(s, n) for s, n in blasts if t-3000 < s <= t]
        burst += sum(n for s, n in recent) >= 10000
        simulated += sum(n*(.5 if any(at+250 < s < at+6250 for at in trial) else 1)
                         for s, n in recent) >= 10000
        actual += any(at <= t < at+6000 for at in feints)
    def span(members):
        if any(g not in start for g in members):
            return -1
        times = [start[g] for g in members]
        return max(times)-min(times)
    late = any(start.get(g, math.inf) > min(start.get(j, math.inf) for j in (126947,126948,126959))
               for g in (126949,126950,126960))
    with gzip.open(path / 'Playerbots.txt.gz', 'rt', errors='replace') as f:
        log = [line for line in f if 'dungeon-run bot=' in line and 'item=' in line]
    # The west-wall waypoint before the statues moves both late pull indices by one.
    wait_items = r"item=(25|60|62) " if any("along=780" in line for line in log) else r"item=(25|59|61) "
    return [span((126945,126946,126958)), span((126902,126920,126934)),
            sum('pull item=26 along=627 ' in l for l in log), int(late), len(risk),
            len(blasts), len(trial), len(feints), actual, burst, simulated, close, steps, better,
            sum('skip item=' in l for l in log), sum('waiting at the pull spot of item=' in l and
                re.search(wait_items,l) is not None for l in log)]


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(('batch realm spread579 spread1237 pull627 late671 risk700 blasts warnings feints '
                  'hits6s burst3 simulated3 close13 safeSteps betterSteps skips waits').split())
    for batch in map(Path, sys.argv[1:]):
        paths = sorted(batch.glob('realm*/events.tsv.gz'))
        assert paths
        for p in paths:
            out.writerow([batch.name, p.parent.name, *scan(p.parent)])
