"""How far was the first Firestorm from the pull point upon departure and on approach?"""
import csv,gzip,math,sys
from pathlib import Path
def scan(f):
    tank_pos=[]
    observed={}
    for l in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=l.rstrip('\n').split('\t',7)
        if k!='state':continue
        if x.startswith('tank_state:'): tank=s
        if x.startswith('pos:') and s==tank:tank_pos.append((int(t),*map(float,x[4:].split(',')[:3])))
        if e!='28584':continue
        if x.startswith('unit:pos='):
            observed.setdefault(s,[]).append((int(t),*map(float,x.split()[0][9:].split(','))))
        if x.startswith('creature_engage:') and 'spawn_id=126964' in x:
            t=int(t)
            mob=tuple(map(float,x.split(' pos=')[1].split()[0].split(',')))
            pos=(1347,-206,50.3)
            departure=next((w for w in reversed(tank_pos) if w[2]<=-222 and w[0]>=t-10000),None)
            past=next((q for q in reversed(observed.get(s,[])) if departure and q[0]<=departure[0]+50),None)
            return [t-departure[0] if departure else '', round(math.dist(past[1:],pos),2) if past else '',
                    round(math.dist(mob,pos),2),round(math.dist(mob,(1342,-206,50.3)),2)]
    return ['']*4
if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('batch realm travel_ms depart at_contact west_estimate'.split())
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            out.writerow([b.name,f.parent.name,*scan(f)])
