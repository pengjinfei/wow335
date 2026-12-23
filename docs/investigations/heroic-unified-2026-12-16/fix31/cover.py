"""Urom's first visible teleport/cast, shelter choices and observed Arcane Explosion hits."""
import gzip
import math
from pathlib import Path
import sys

PILLARS = [(1138.88,1052.22),(1084.62,1079.71),(1087.42,1020.132)]

def cost(p, dest, ice):
    d = math.dist(p, dest)
    slow = sum(any(math.dist((p[0]+(dest[0]-p[0])*i/16, p[1]+(dest[1]-p[1])*i/16), a)<15
                   for a in ice) for i in range(1,17))
    return d*(1+slow/16*(1/0.70-1))

def xy(text):
    return tuple(map(float,text.split()[0].split(',')[:2]))

def audit(lane):
    positions, patches, hits, casts, starts = {}, {}, [], [], []
    with gzip.open(lane/'events.tsv.gz','rt') as f:
        for line in f:
            if not any(s in line for s in ('\tpos:', 'casting=51112 ', 'casting=59377 ', '\t59377\t', '\t51103\t')):
                continue
            t, kind, src, dst, spell, _, n, info = line.split('\t',7)
            t = int(t)
            if info.startswith('pos:'):
                positions.setdefault(src, {})[t] = xy(info[4:])
            if spell=='51103' and info.startswith('aoe:'):
                patches.setdefault(t,set()).add(xy(info.split('pos=')[1]))
            if info.startswith('unit:') and ('casting=51112 ' in info or 'casting=59377 ' in info):
                if not starts or t-starts[-1]>12000:
                    starts.append(t)
                    casts.append(None)
                if 'casting=59377 ' in info and casts[-1] is None:
                    casts[-1] = t
            if kind=='damage' and spell=='59377' and int(n)>0:
                hits.append((t,dst,int(n)))
    for start,cast in zip(starts, casts):
        if cast is None:
            continue
        ice = [p for t,ps in patches.items() if abs(t-start)<100 for p in ps]
        for who,track in sorted(positions.items()):
            def at(t):
                k = min(track,key=lambda k: abs(k-t))
                return track[k] if abs(k-t)<1100 else None
            p, end = at(start), at(cast+5500)
            if p is None or end is None:
                continue
            old = min(range(3),key=lambda i: math.dist(p,PILLARS[i]))
            new = min(range(3),key=lambda i: cost(p,PILLARS[i],ice))
            actual = min(range(3),key=lambda i: math.dist(end,PILLARS[i]))
            dmg = sum(n for t,d,n in hits if start<=t<start+9000 and d==who)
            print(lane.parent.name,lane.name,start,who,int(start<cast),old,new,actual,
                  round(math.dist(p,PILLARS[old]),1),round(cost(p,PILLARS[old],ice),1),
                  round(cost(p,PILLARS[new],ice),1),round(math.dist(end,PILLARS[actual]),1),dmg,sep='\t')

if __name__=='__main__':
    assert cost((0,0),(32,0),[(16,0)])>40 and cost((0,0),(32,0),[])==32
    print('batch lane start who teleport nearest suggested endNear yards weighted viaIceAware remaining hit'.replace(' ','\t'))
    for name in sys.argv[2:]:
        for lane in sorted((Path(sys.argv[1])/name).glob('realm*/terminal.json')):
            if 'heroic-oc-run-h5g' in lane.read_text():
                audit(lane.parent)
