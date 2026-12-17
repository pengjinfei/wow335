"""Retrospective first-aggro margins at 155 and 373. Distances use the actual creature at engage."""
from pathlib import Path
import csv
import gzip
import math
import re
import sys


def scan(f):
    opened,team,first,positions=set(),set(),{},{}
    for row in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=row.rstrip('\n').split('\t',7)
        if k!='state':
            continue
        if x.startswith('tank_state:'):
            tank=s
        elif x.startswith('resource:'):
            team.add(s)
        elif x.startswith('pos:'):
            positions[s]=tuple(map(float,x[4:].split(',')[:3]))
        elif x.startswith('creature_engage:'):
            g=int(re.search(r'spawn_id=(\d+)',x)[1])
            if g in opened:
                continue
            opened.add(g)
            if g in (126879,126887,126942,126886,126899):
                group=155 if g in (126879,126887,126942) else 373
                origin=first.setdefault(group,int(t))
                alt=(1324,133,46) if group==155 else (1310.09,-34.95,39.79)
                pt=tuple(map(float,x.split(' pos=')[1].split()[0].split(',')))
                assert len(team)==5 and tank in team
                far=min(math.dist(pt,positions[a]) for a in team-{tank})
                yield [group,g,int(t)-origin,int(d in team and d!=tank),round(math.dist(pt,positions[tank]),1),
                       round(far,1),round(math.dist(pt,alt),1),*pt]
            if len({126879,126887,126942,126886,126899}&opened)==5:
                return


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('batch realm group mob ms non_tank tank nearest reference x y z'.split())
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            rows=list(scan(f))
            assert len(rows)==5,f
            for row in rows:w.writerow([b.name,f.parent.name,*row])
