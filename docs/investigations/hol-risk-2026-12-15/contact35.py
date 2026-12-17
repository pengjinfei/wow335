"""When was a non-tank Steam hit first visible? Read only sampled state and positive damage."""
import csv, gzip, math, re, sys
from pathlib import Path


def audit(f):
    team, role, mobs, active, first, spells = {}, {}, {}, {}, {}, {}
    for line in gzip.open(f, 'rt'):
        t,k,s,d,p,e,v,x=line.rstrip('\n').split('\t',7)
        t=int(t)
        if x.startswith('pos:'):
            team[s]=(t,tuple(map(float,x[4:].split(',')[:2])))
        elif x.startswith('tank_state:'):
            role[s]='tank'
        elif x.startswith('heal_actions:'):
            role[s]='healer'
        elif x.startswith('resource:'):
            if 'power_type=3 ' in x:
                role[s]='rogue'
            spells[s]=re.search(r'casting=(\d+)',x)[1]
        elif e=='28583' and x.startswith('creature_engage:'):
            first[s]=(t,role.get(d,'ranged'))
        elif e=='28583' and x.startswith('unit:pos='):
            pt=tuple(map(float,x.split()[0][9:].split(',')[:2]))
            mobs[s]=t,pt,float(x.split(' o=')[1].split()[0]),d
            active[s]='combat=true' in x
        if k!='damage' or p!='59141' or int(v)<=0 or d not in team or role.get(d)=='tank':
            continue
        spawn=re.search(r'spawn_id=(\d+)',x)[1]
        start,who=first.get(s,(t,'unknown'))
        sampled='unknown'
        if s in mobs and d in team:
            at,src,o,aim=mobs[s]
            stamp,pt=team[d]
            if 0<=t-at<=1200 and abs(stamp-at)<150:
                dist=math.dist(src,pt)
                delta=math.atan2(pt[1]-src[1],pt[0]-src[0])-o
                hit=dist<=2 or (dist<=15 and abs(math.remainder(delta,2*math.pi))<=math.radians(26.5))
                sampled=('idle' if not active[s] else 'exposed' if hit else 'outside')
        yield [t,spawn,role.get(d,'ranged'),int(v),who,t-start,sampled,spells.get(d,'')]


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('batch realm ms spawn role damage first delay_ms sample cast'.split())
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            for r in audit(f):
                out.writerow([b.name,f.parent.name,*r])
