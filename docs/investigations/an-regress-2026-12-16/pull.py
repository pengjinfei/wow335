"""Hadronox entering the upper landing. Count player combat before a tank hit and proximity to proposed camp."""
import gzip,sys
from pathlib import Path
from math import dist

for root in map(Path,sys.argv[1:]):
    for lane in sorted(root.glob('realm*')) or [root]:
        near=boss=tank=poison=first=combat=reset=None
        pos=[]
        for row in gzip.open(lane/'events.tsv.gz','rt'):
            t,k,s,d,a,e,_,text=row.split('\t',7)
            t=int(t)
            if text.startswith('tank_state:'):
                tank=s
            if e=='28921' and text.startswith('unit:pos='):
                boss=s
                p=tuple(map(float,text[9:].split()[0].split(',')))
                if not near and dist(p,(530.42,560.003,733.225))<6:
                    near=t
                if near and 'casting=59417' in text:
                    poison=poison or t
            if not near and e in ('29062','29063','29064','29096','29097','29098') and text.startswith('unit:pos='):
                pos.append((t,tuple(map(float,text[9:].split()[0].split(',')))))
            if near and s==tank and text.startswith('resource:') and 'in_combat=true' in text:
                combat=combat or t
            if near and e=='28921' and text.startswith('creature_evade:'):
                reset=t
                break
            if near and s==tank and d==boss and k in ('spell','damage'):
                first=t
                break
        if near:
            minimum=min((dist(p,(536,533,735.50)) for t,p in pos if t>=near-16000),default=None)
            print(lane.parent.name,lane.name, 'near',near,'first',first,'combat',combat,'poison',poison,'reset',reset,'min',round(minimum,2) if minimum else None)
