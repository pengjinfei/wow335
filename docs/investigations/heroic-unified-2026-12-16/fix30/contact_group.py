"""Measure the last and next team position samples around a known first engagement."""
import csv
import gzip
import math
import re
from pathlib import Path
import sys
from collections import defaultdict


def xyz(text):
    return tuple(map(float, text.split()[0].split(',')))


def measure(lane, row):
    t = int(row['ms'])
    players, mobs = defaultdict(list), defaultdict(list)
    engaged, casts = [], []
    victim = tank = enemy = None
    with gzip.open(lane/'events.tsv.gz', 'rt') as events:
        for line in events:
            ms, kind, a, b, sid, entry, value, x = line.split('\t', 7)
            ms = int(ms)
            if ms > t + 1250:
                break
            if ms < t - 6500:
                continue
            if t-1500 <= ms <= t+100 and kind in ('damage','spell'):
                casts.append((a,b,sid,ms-t))
            if x.startswith('tank_state:'):
                tank = a
            elif x.startswith('pos:'):
                players[a].append((ms, xyz(x[4:])))
            elif x.startswith('unit:pos=') and ms <= t:
                mobs[a].append((ms, xyz(x[9:])))
            elif ms == t and x.startswith('creature_engage:'):
                engaged.append((a, b, int(re.search(r'spawn_id=(\d+)', x)[1]), xyz(x.split(' pos=')[1]),
                                float(x.split('victim_dist=')[1].split()[0])))
                if str(engaged[-1][2]) != row['spawn']:
                    continue
                victim, enemy = b, a
                position = xyz(x.split(' pos=')[1])
    assert victim and tank and (victim == tank) == (row['first']=='paladin'), (lane, t)
    leader = [p for ms,p in players[tank] if ms <= t][-1]
    before = [p for ms,p in players[victim] if ms <= t][-1]
    after = [p for ms,p in players[tank] if t < ms <= t+1250]
    assert abs(math.dist(leader,position)-float(row['tankDist'])) < .01
    assert abs(math.dist(before,position)-float(row['victimDist'])) < .01
    old = [p for ms,p in mobs[enemy] if 1000 <= t-ms <= 2250]
    same = [m for m in engaged if m[1]==victim]
    closest = min(same, key=lambda m:m[4])
    prior = [(ms,p) for ms,p in mobs[closest[0]] if 1000 <= t-ms <= 2250]
    change = (math.dist(prior[-1][1],leader) - math.dist(closest[3],leader)) if prior else '-'
    units = {m[0] for m in same}
    hit = next((f'{sid}@{ms}' for a,b,sid,ms in casts if a in players and b in units), '-')
    return (len(same), closest[2], math.dist(closest[3],leader), closest[4],
            (t-prior[-1][0]) if prior else '-', change,
            math.dist(old[-1],position) if old else '-',
            math.dist(leader, after[0]) if after else '-', hit)


if __name__ == '__main__':
    print('batch lane key ms spawn first hp5 age tankStep tankDist same closest tankNear memberNet ago closing mobStep tankNext firstSpell'.replace(' ','\t'))
    seen = set()
    for table in sys.argv[2:]:
        for row in csv.DictReader(Path(table).read_text().splitlines(), delimiter='\t'):
            key = row['batch'], row['lane'], row['ms'], row['spawn']
            if key in seen:
                continue
            seen.add(key)
            values = measure(Path(sys.argv[1])/key[0]/key[1],row)
            print(*(row[k] for k in 'batch lane key ms spawn first hp5 age tankStep tankDist'.split()),
                  *(round(n,2) if isinstance(n,float) else n for n in values),sep='\t')
