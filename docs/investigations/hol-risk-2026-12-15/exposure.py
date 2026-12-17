"""HoL incoming steam and slag. Distances use last available sample, not exact impact positions."""
import csv, gzip, math, re, sys
from pathlib import Path

def scan(f):
    players, mobs, pos, slag = set(), {}, {}, {}
    tank = rogue = healer = None
    feint = -100000
    for line in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=line.rstrip('\n').split('\t',7)
        t=int(t)
        if k=='state':
            if x.startswith('tank_state:'): tank=s
            elif x.startswith('heal_actions:'): healer=s
            elif x.startswith('resource:') and 'power_type=3 ' in x: rogue=s
            elif x.startswith('pos:'):
                players.add(s)
                pos[s]=tuple(map(float,x[4:].split(',')[:2]))
            elif x.startswith('creature_engage:'):
                g=int(re.search(r'spawn_id=(\d+)',x)[1])
                if g==126982: break
                mobs[s]=g,t
            elif x.startswith('unit:pos='):
                pos[s]=tuple(map(float,x.split()[0][9:].split(',')[:2]))
                if e=='28585':
                    hp,full=map(int,re.search(r'hp=(\d+)/(\d+)',x).groups())
                    slag[s]=(t,d,hp/full)
        elif k=='spell' and s==rogue and p=='48659':
            feint=t
        elif k=='damage' and int(v)>0 and d in players:
            g,start=mobs.get(s,(0,0))
            if (p=='59141' and g in (126947,126948)) or (p=='22424' and d==rogue and e=='28585'):
                role={tank:'T',rogue:'R',healer:'H'}.get(d,'D')
                near=[(who,h) for a,(at,who,h) in slag.items() if 0<=t-at<=1200 and h>0 and math.dist(pos[d],pos[a])<=12]
                yield [t,p,g,role,v,t-start,t-feint,*pos[tank],*pos[d],*pos.get(s,('','')),sum(who==tank and h<=.5 for who,h in near),sum(who==rogue for who,h in near),len(near)]

if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('batch realm ms spell spawn role amount elapsed since_feint tx ty x y mx my dying on_rogue total'.split())
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            for row in scan(f): w.writerow([b.name,f.parent.name,*row])
