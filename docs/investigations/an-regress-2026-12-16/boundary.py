"""Pound snapshots behind/beside the boss inside the core's 2 yd minimum boundary."""
import gzip,sys
from math import dist,atan2,cos,acos,degrees
from pathlib import Path

for arg in map(Path,sys.argv[1:]):
    for lane in sorted(arg.glob('realm*')) or [arg]:
        frames, boss, hits = {}, {}, []
        tank = None
        for row in gzip.open(lane/'events.tsv.gz','rt'):
            ms,kind,src,dst,spell,entry,_,text = row.split('\t',7)
            if text.startswith('tank_state:'):
                tank=src
            if entry=='29120' and text.startswith('unit:pos=') and 'casting=59433' in text:
                xyz,o=text.split()[:2]
                boss[ms]=(tuple(map(float,xyz[9:].split(','))),float(o[2:]))
            if text.startswith('pos:') and src!=tank:
                frames.setdefault(ms,{})[src]=tuple(map(float,text[4:].split(',')))
            if entry=='29120' and spell=='59432' and kind=='spell' and dst!=tank:
                hits.append((int(ms),dst))
        exposed=[]
        for t,(p,o) in boss.items():
            for who,q in frames.get(t,{}).items():
                angle=degrees(acos(cos(atan2(q[1]-p[1],q[0]-p[0])-o)))
                if dist(p,q)<2 and angle>75:
                    exposed.append((t,who,round(dist(p,q),2),round(angle,1)))
        print(lane.parent.name, lane.name,'frames',len(boss),'inside',len(exposed),exposed,'hits',hits)
