"""Contact delay and trips back to the route's camp after reaching the Hadronox pull spot."""
import gzip
from math import dist
from pathlib import Path
import sys

for batch in map(Path,sys.argv[1:]):
    for lane in sorted(batch.glob('realm*')) or [batch]:
        route = lane.parent/'601-azjol-nerub.route'
        if not route.exists():
            route = Path(__file__).resolve().parents[3]/'azerothcore-wotlk/modules/mod-playerbots/data/dungeon-routes'/route.name
        line, = (s for s in route.read_text().splitlines() if s.startswith('boss 646 '))
        def point(key):
            return tuple(map(float,line.split(key+'=')[1].split()[0].split(',')))
        spot, camp = point('from'), point('hold')
        assert dist(spot,camp)>6
        tank = boss = near = first = reset = last = None
        pos = []
        for row in gzip.open(lane/'events.tsv.gz','rt'):
            t,k,s,d,a,e,_,text = row.split('\t',7)
            t = int(t)
            if text.startswith('tank_state:'):
                tank = s
            if s==tank and text.startswith('pos:'):
                pos.append((t,tuple(map(float,text[4:].split(',')))))
            if e=='28921' and text.startswith('unit:pos='):
                boss = s
                xyz = tuple(map(float,text[9:].split()[0].split(',')))
                if not near and dist(xyz,(530.42,560.003,733.225))<6:
                    near = t
            if near and e=='28921' and text.startswith('creature_evade:'):
                reset = t
                break
            if near and d==boss and s==tank and k in ('damage','spell'):
                first = t
                break
        if not near:
            continue
        trips=0
        for t,xyz in pos:
            if t<near-5000:
                continue
            if dist(xyz,spot)<3:
                last='spot'
            if dist(xyz,camp)<3:
                trips+=last=='spot'
                last='camp'
        print(lane.parent.name,lane.name,'near',near,'contact',first,'reset',reset,'returns',trips)
