"""HoL 1071 and 1180 opening, approach position, incoming hits and evade misses."""
from pathlib import Path
import gzip,csv,re,sys,math
def scan(f):
    groups={1071:{126874,126876,126877},1180:{126911,126928,126929}}
    players=set()
    pos,seen,first,mobs,stats={},set(),{},{},{}
    for line in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x=line.rstrip('\n').split('\t',7)
        if x.startswith('tank_state:'):tank=s
        if x.startswith('heal_actions:'):healer=s
        if x.startswith('pos:'):
            players.add(s)
            pos[s]=tuple(map(float,x[4:].split(',')[:3]))
        if x.startswith('creature_engage:'):
            g=int(re.search(r'spawn_id=(\d+)',x)[1])
            for group,gs in groups.items():
                if g not in gs:continue
                seen.add(g);mobs[s]=group
                if group not in first:
                    first[group]=int(t)
                    q=tuple(map(float,x.split(' pos=')[1].split()[0].split(',')))
                    stats[group]=[group,g,int(d!=tank),*pos[tank],round(math.dist(pos[healer],pos[tank]),1),round(math.dist(pos[tank],q),1),0,0,0,0]
        if k=='damage' and s in mobs and d in players and d!=tank and int(v)>0:
            row=stats[mobs[s]]
            row[-4]+=1
            row[-3]+=int(v) if int(t)-first[mobs[s]]<=6000 else 0
        if d in mobs and 'miss=6' in x:
            stats[mobs[d]][-2]+=1
    for g in sorted(stats):
        stats[g][-1]=len(groups[g]-seen)
        yield stats[g]
if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('batch realm group first nt tx ty tz heal dist hits damage6 miss6 absent'.split())
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            for row in scan(f):out.writerow([b.name,f.parent.name,*row])
