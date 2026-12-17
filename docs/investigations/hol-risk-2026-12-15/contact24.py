"""First contacts at 1160 and at 655 including patrol arrivals after 627 leaves combat."""
import csv
import gzip
import math
import re
import sys
from pathlib import Path


def read(f):
    mob, pos, seen, team = {}, {}, {}, set()
    spear = steam = 0
    for line in gzip.open(f, 'rt'):
        t,k,s,d,p,e,v,x=line.rstrip('\n').split('\t',7)
        if k=='state':
            if x.startswith('resource:'):
                team.add(s)
            elif x.startswith('tank_state:'):
                tank=s
            elif x.startswith('pos:'):
                pos[s]=tuple(map(float,x[4:].split(',')[:3]))
            elif x.startswith('creature_engage:'):
                g=int(re.search(r'spawn_id=(\d+)',x)[1])
                mob[s]=g
                if g in (126954,126955,126937,126938,126963,126964,126953):
                    seen.setdefault(g,(int(t),d,pos.copy()))
        elif k=='damage' and d in team and d!=tank and int(v)>0:
            if p=='59178' and mob.get(s) in (126937,126938):
                spear+=int(v)
            elif p=='59141' and mob.get(s) in (126953,126954,126955):
                steam+=int(v)
    assert len(team)==5 and tank in team
    def first(keys):
        return min((seen[g] for g in keys),key=lambda x:x[0])
    t,d,q=first([126937,126938])
    h=(1072,-245,61.2)
    advance=max(math.dist(q[m],h) for m in team-{tank})
    u,v,r=first([126954,126955])
    assert all(m in r and m in q for m in team)
    return [int(d!=tank),round(advance,1),round(math.dist(q[tank],h),1),spear,
            int(v!=tank),round(r[tank][1],1),round(max(r[m][1] for m in team-{tank}),1),steam]


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('batch realm v_non_tank v_far v_tank spear p_non_tank p_ty p_max_y steam'.split())
    for b in map(Path,sys.argv[1:]):
        files=sorted(b.glob('realm*/events.tsv.gz'))
        assert len(files)==8
        for f in files:
            w.writerow([b.name,f.parent.name,*read(f)])
