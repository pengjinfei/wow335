"""Find first steam sequence, pit re-pulls and construct recoveries in archived attempts."""
import csv,gzip,re,sys,math
from pathlib import Path
def scan(f):
    mobs, pos, health, steam, pit, seen, party = {}, {}, {}, [], [], set(), set()
    tank = None
    heal = exposure = chasing = 0
    for line in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x = line.rstrip('\n').split('\t',7)
        if k=='damage' and p=='59141' and d in party and d!=tank and int(v)>0:
            g,at=mobs.get(s,(0,0))
            if g in (126947,126948):
                steam.append((g,int(t)-at))
        if k!='state':continue
        if x.startswith('tank_state:'): tank=s
        elif x.startswith('resource:'):
            party.add(s)
            if 'power_type=3 ' in x: rogue=s
        elif x.startswith('pos:'): pos[s]=tuple(map(float,x[4:].split(',')[:2]))
        elif x.startswith('creature_engage:'):
            g=int(re.search(r'spawn_id=(\d+)',x)[1])
            seen.add(g)
            mobs.setdefault(s,(g,int(t)))
            if e=='28585': pit.append(g)
        elif x.startswith('unit:pos=') and s in mobs:
            g,at=mobs[s]
            if g in (126896,126897):
                hp,full=map(int,re.search(r'hp=(\d+)/(\d+)',x).groups())
                heal+=hp==full and 0<health.get(s,full)<full*.8
                health[s]=hp
            if g==126947 and 8000<=int(t)-at<=14000 and d==tank and 'alive=true' in x:
                q=tuple(map(float,x.split()[0][9:].split(',')[:2]))
                r=pos[rogue]
                a=float(re.search(r' o=([^ ]+)',x)[1])
                dist=math.dist(r,q)
                chasing+=dist<=15
                exposure+=dist<=2 or (dist<=15 and math.cos(a-math.atan2(r[1]-q[1],r[0]-q[0]))>=math.cos(math.radians(26.5)))
    return [len(pit),len(pit)-len(set(pit)),int(126961 not in seen),heal,chasing,exposure,
            sum(g==126947 and ms<=15000 for g,ms in steam),len(steam)]
if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('batch realm slag_events repeats miss549 recovered1314 close947 cone947 early947 steam700'.split())
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            out.writerow([b.name,f.parent.name,*scan(f)])
