"""One-second step ending near a Spark. Replay first contacts separately from repeat hits."""
import csv, gzip, math, sys
from collections import defaultdict
from pathlib import Path


def scan(f):
    party, sparks, team, damage = defaultdict(dict), defaultdict(dict), set(), defaultdict(list)
    for line in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=line.rstrip('\n').split('\t',7)
        if k=='state':
            if x.startswith('tank_state:'):
                tank=s
            elif x.startswith('heal_actions:'):
                healer=s
            elif x.startswith('resource:'):
                team.add(s)
            elif x.startswith('pos:'):
                party[int(t)][s]=tuple(map(float,x[4:].split(',')[:2]))
            elif e=='28926' and x.startswith('unit:pos=') and 'alive=true' in x:
                sparks[int(t)][s]=tuple(map(float,x[9:].split(',')[:2]))
        elif p=='59834' and e=='28926' and k=='damage':
            damage[d].append((int(t),int(v)))
    assert {healer,tank} <= team and len(team)==5
    samples=[]
    for t in sorted(sparks):
        w=min(party,key=lambda j:abs(j-t))
        if abs(t-w)<50 and team<=party[w].keys():
            samples.append((t,party[w],sparks[t]))
    counts=defaultdict(int)
    for (t,q,s),(u,r,j) in zip(samples,samples[1:]):
        if not 850<=u-t<=1150:continue
        for m in team-{tank}:
            a,b=q[m],r[m]
            before=min(math.dist(a,z) for z in s.values())
            after=min(math.dist(b,z) for z in j.values())
            static=min(math.dist(b,z) for z in s.values())
            delta=math.dist(a,b)
            burn=sum(v for w,v in damage[m] if t<=w<u)
            if m==healer:continue
            zone='out' if math.dist(q[healer],a)>35 else 'in'
            counts[zone]+=1
            if before>6 and after<=6:
                counts[zone+'Contact']+=1
                counts[zone+'Slow']+=delta<2
                counts[zone+'Closing']+=delta>=2 and static<before
                counts[zone+'Side']+=delta>=2 and before<=static<before+3.5
            if before<=6:
                counts[zone+'Caught']+=1
                counts[zone+'Repeat']+=after<=6
                counts[zone+'Damage']+=burn
            if m!=healer and math.dist(q[healer],a)>35 and before<14:
                options=[]
                for i in range(16):
                    x=a[0]+10*math.cos(i*math.pi/8)
                    y=a[1]+10*math.sin(i*math.pi/8)
                    end=min(math.dist((x,y),z) for z in s.values())
                    leash=math.dist((x,y),q[healer])
                    if end>=before and leash<math.dist(q[healer],a):
                        options.append((leash,min(end,14)))
                if options:
                    old=min(options)[1]
                    new=max(score for _,score in options)
                    counts['options']+=1
                    counts['gain']+=new-old>=3.5
                    counts['safe']+=old<14 and new==14
                    if f.parent.name=='realm8' and f.parent.parent.name=='r17' and m=='1075':
                        print(t,round(before,1),round(after,1),round(old,1),round(new,1),file=sys.stderr)
    return counts


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    cols=[z+k for z in ('in','out') for k in ('','Contact','Slow','Closing','Side','Caught','Repeat','Damage')]+['options','gain','safe']
    w.writerow(['batch','realm',*cols])
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            counts=scan(f)
            assert counts['gain']<=counts['options'] and counts['outRepeat']<=counts['outCaught']
            w.writerow([b.name,f.parent.name,*(counts[k] for k in cols)])
