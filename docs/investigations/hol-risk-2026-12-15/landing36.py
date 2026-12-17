"""Retrospective test only. Project the tank along each active Steamrager facing at 579.
Use the same 2D, one-second observations for positive and negative cases."""
import csv,gzip,math,re,sys
from pathlib import Path

def audit(f):
    pos,units,src,off={}, {},set(),set()
    start=contact=None
    end=0
    samples=[]
    for row in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=row.rstrip('\n').split('\t',7)
        t=int(t)
        if x.startswith('tank_state:'):
            tank=s
        if x.startswith('pos:'):
            pos[s]=(t,tuple(map(float,x[4:].split(',')[:2])))
        if x.startswith('creature_engage:'):
            g=int(re.search(r'spawn_id=(\d+)',x)[1])
            if g in (126953,126963,126964):
                break
            if g in (126956,126957,126966):
                contact=contact or t
            if g in (126945,126946):
                src.add(s)
                start=start or t
        if e in ('28583','28584') and x.startswith('unit:pos='):
            q=tuple(map(float,x.split()[0][9:].split(',')[:2]))
            units[s]=t,q,float(x.split(' o=')[1].split()[0]),d,'alive=true' in x,'combat=true' in x
            if 1286<=q[0]<=1312 and -249<=q[1]<=-229:
                off.add(s)
        if x.startswith('tank_state:') and start and not contact:
            if tank not in pos:continue
            now,b=pos[tank]
            others=[q for i,(w,q,_,_,alive,fight) in units.items() if i in off and alive and not fight and abs(w-now)<150]
            if not others:continue
            for i in src:
                if i not in units:continue
                w,q,o,target,alive,fight=units[i]
                if not alive or not fight or abs(w-now)>=150 or target!=tank or math.dist(q,b)>7:continue
                margin=[min(math.dist((b[0]+j*math.cos(o),b[1]+j*math.sin(o)),other) for other in others) for j in (0,10,20)]
                samples.append((now,*margin))
    flat=[min((r[i] for r in samples),default=999) for i in (1,2,3)]
    warn=next((r[0] for r in samples if r[2]<=21),None)
    return [len(samples),int(bool(contact)),int(bool(contact and start and contact>start)),*(round(d,2) if d!=999 else '' for d in flat),contact-warn if warn and contact else '']

out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow('batch realm samples any571 later571 here next10 next20 lead_ms'.split())
for b in map(Path,sys.argv[1:]):
    for f in sorted(b.glob('realm*/events.tsv.gz')):
        out.writerow([b.name,f.parent.name,*audit(f)])
