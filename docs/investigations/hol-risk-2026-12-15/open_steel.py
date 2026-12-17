"""Separate social aggro, proximity and prior combat for the four route Berserkers."""
import csv
import gzip
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

def scan(f):
    tank = None
    pos, mobs, seen, damage, hist = {}, {}, {}, defaultdict(list), defaultdict(list)
    engages, track = [], []
    for line in gzip.open(f, 'rt'):
        t,k,s,d,p,e,v,x = line.rstrip('\n').split('\t',7)
        t = int(t)
        if k == 'damage' and int(v) > 0 and (s in pos or e == '28579'):
            damage[s,d].append((t,int(v)))
        if k == 'state':
            if x.startswith('tank_state:'):
                tank = s
            elif x.startswith('pos:'):
                pos[s] = t,tuple(map(float,x[4:].split(',')))
                if s == tank:
                    track.append(pos[s])
            elif x.startswith('unit:pos=') and 'alive=true combat=true' in x:
                hist[s].append(t)
            elif x.startswith('route_progress:') and float(x.split('=')[1].split()[0]) >= 420:
                break
            elif x.startswith('creature_engage:'):
                mob=int(re.search(r'spawn_id=(\d+)',x)[1])
                if mob: mobs[s]=mob
                if e == '28579' and mob not in seen and tank:
                    xy=tuple(map(float,x.split(' pos=')[1].split()[0].split(',')))
                    dt=math.dist(pos[tank][1],xy)
                    dist=float(x.split('victim_dist=')[1].split()[0])
                    seen[mob]=(t,s,d,dt,dist,re.search(r'victim_entry=(\d+)',x)[1],xy)
                engages.append((t,s))
    for mob,(t,s,d,dt,dist,victim_entry,xy) in seen.items():
        active = {mobs[g] for g in hist if g!=s and g in mobs and any(t-1100<=ms<t for ms in hist[g])}
        group = {mobs[g] for ms,g in engages if g!=s and g in mobs and abs(t-ms)<=500}
        first = min((ms-t for ms,_ in damage[tank,s] if ms>=t),default=None)
        blows = [(ms-t,v) for ms,v in damage[s,d] if t<=ms<t+3500]
        # Measure retreat from the engage location, independent of how far the mob runs after the tank.
        away = max([0] + [math.dist(p,xy)-dt for ms,p in track if t < ms <= t+6000])
        early = sum(v for g in pos if g != tank for ms,v in damage[g,s]
                    if t <= ms < t+6000 and (first is None or ms-t < first))
        yield [victim_entry,first,sum(v for ms,v in blows),mob,int(d!=tank),round(dt,1),dist,' '.join(map(str,sorted(active))),' '.join(map(str,sorted(group))),round(away,1),early]

if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('batch realm victim_entry tank_hit_ms victim_damage3500 spawn open_nt tank_center victim_net active simultaneous retreat6 pre_tank_damage6'.split())
    for batch in map(Path,sys.argv[1:]):
        for f in sorted(batch.glob('realm*/events.tsv.gz')):
            for row in scan(f):
                out.writerow([batch.name,f.parent.name,*row])
