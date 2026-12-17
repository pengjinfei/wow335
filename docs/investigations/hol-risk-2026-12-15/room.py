"""Ionar. Compare pre-split position, wing occupancy, pair exposure and actual damage."""
import csv
import gzip
import math
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path


def scan(f):
    party, live, burn = defaultdict(dict), set(), Counter()
    members = set()
    for line in gzip.open(f, 'rt'):
        t, k, s, d, p, e, v, x = line.rstrip('\n').split('\t', 7)
        if k == 'state':
            if x.startswith('tank_state:'):
                tank = s
            elif x.startswith('heal_actions:'):
                healer = s
            elif x.startswith('resource:'):
                members.add(s)
            elif x.startswith('pos:'):
                party[t][s] = tuple(map(float, x[4:].split(',')[:2]))
            elif e == '28926' and x.startswith('unit:pos=') and 'alive=true' in x:
                live.add(t)
        elif k == 'damage' and p == '59834' and e == '28926':
            burn[d] += int(v)
    # pos also includes the boss. Only party members have resource samples.
    assert len(members) == 5 and {healer, tank} <= members, (f, members)
    valid = [{s: xy for s, xy in party[t].items() if s in members}
             for t in sorted(live, key=int) if members <= party[t].keys()]
    if not valid:
        return
    players = [m for m in valid[0] if m not in (tank, healer)]
    pairs = Counter()
    for q in valid:
        for m,n in combinations(players,2):
            if math.dist(q[m],q[n]) < 3 and min(math.dist(q[j],q[healer]) for j in (m,n)) > 40:
                pairs[m,n] += 1
    for m in players:
        wing = far = near = both = 0
        for q in valid:
            x,y = q[m]
            side = x >= 1108 and (y > -254 or y < -270)
            out = math.dist(q[m],q[healer]) > 40
            wing += side
            far += out
            both += side and out
            near += min(math.dist(q[m],q[n]) for n in q if n!=m)<=13
        yield [m,len(valid),*valid[0][m],wing,far,both,near,
               max([cnt for pair,cnt in pairs.items() if m in pair] or [0]),burn[m]]


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('batch realm player samples x y wing far both near pair damage'.split())
    for b in map(Path,sys.argv[1:]):
        files=sorted(b.glob('realm*/events.tsv.gz'))
        assert len(files)==8
        for f in files:
            for row in scan(f):
                w.writerow([b.name,f.parent.name,*row])
