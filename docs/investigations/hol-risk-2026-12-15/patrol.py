"""Opening order at the ramp. Flag a pull split before the patrol and a follower running against the tank."""
import sys,gzip,re,math,csv
from pathlib import Path


def scan(f):
    seen, pos = {}, {}
    for row in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=row.rstrip('\n').split('\t',7)
        t=int(t)
        if k!='state':
            continue
        if x.startswith('tank_state:'):
            tank=s
        elif x.startswith('pos:'):
            pos.setdefault(t,{})[s]=tuple(map(float,x[4:].split(',')))
        elif x.startswith('creature_engage:'):
            g=int(re.search(r'spawn_id=(\d+)',x)[1])
            if g in (126953,126954,126955,126963,126964):
                seen.setdefault(g,(t,d,tuple(map(float,x.split(' pos=')[1].split()[0].split(',')))))
            if len(seen)==5:
                break
    if len(seen)!=5:
        raise RuntimeError(str(f))
    pt,d,_=min(seen[126954],seen[126955])
    st,_,xy=seen[126953]
    first,last=sorted([seen[126963][0],seen[126964][0]])
    window=[m for m in pos if pt-3600<=m<pt and len(pos[m])==5]
    reverse=False
    for a,b in zip(window,window[1:]):
        if pos[b][tank][1]-pos[a][tank][1]<-1 and any(pos[b][r][1]-pos[a][r][1]>1 for r in pos[b] if r!=tank):
            reverse=True
    return [int(d!=tank),int(last<pt<st),int(reverse),pt-first,st-pt,*xy]


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('batch realm non_tank split reverse patrol_minus_fire steam_minus_patrol x y z'.split())
    for b in map(Path,sys.argv[1:]):
        files=sorted(b.glob('realm*/events.tsv.gz'))
        assert len(files)==8
        for f in files:
            w.writerow([b.name,f.parent.name,*scan(f)])
