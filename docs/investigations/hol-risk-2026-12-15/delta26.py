"""One row per run, from first contact through the pit and all five steam groups."""
from collections import Counter
from pathlib import Path
import csv, gzip, re, sys

groups={155:(126879,126887,126942),369:(126878,126939),373:(126886,126899),
        579:(126945,126946),627:(126953,),655:(126954,126955),671:(126949,126950),700:(126947,126948)}
by_spawn={g:k for k,gs in groups.items() for g in gs}
def scan(path):
    role,first,mobs,seen={},{},{},set()
    counts=Counter()
    impacts=[]
    for row in gzip.open(path/'events.tsv.gz','rt'):
        t,k,s,d,p,e,v,x=row.rstrip('\n').split('\t',7)
        if x.startswith('tank_state:'): role[s]='T'
        elif x.startswith('resource:') and 'power_type=3 ' in x: role[s]='R'
        elif x.startswith('pos:'): role.setdefault(s,'D')
        elif x.startswith('creature_engage:'):
            g=int(re.search(r'spawn_id=(\d+)',x)[1])
            if g not in by_spawn:continue
            group=by_spawn[g]
            mobs[s]=group
            seen.add(g)
            if group<500 and group not in first:
                assert d in role and 'T' in role.values()
                first[group]=int(t)
                counts[f'nt{group}']=int(role[d]!='T')
        if k!='damage' or int(v)<=0:continue
        if p=='59141' and s in mobs and d in role and role[d]!='T':
            counts[f'steam{mobs[s]}']+=1
            counts['nonrogue']+=role[d]!='R'
            counts['steam_damage']+=int(v)
        if p=='22424' and e=='28585' and role.get(d)=='R':
            impacts.append((int(t),int(v)))
    counts['missing']=len(set(by_spawn)-seen)
    prev=-10000
    for t,v in impacts:
        total=sum(h for at,h in impacts if t-3000<=at<=t)
        counts['peak']=max(counts['peak'],total)
        if total>=10000:
            counts['chains']+=t-prev>3000
            prev=t
    counts['blasts']=len(impacts)
    with gzip.open(path/'Playerbots.txt.gz','rt',errors='replace') as lines:
        for line in lines:
            if ' - OK' in line:
                counts['flank']+='steam flank - OK' in line
                counts['retreat']+='slag retreat - OK' in line
    return counts

out=csv.writer(sys.stdout,lineterminator='\n')
keys='nt155 nt369 nt373 missing steam579 steam627 steam655 steam671 steam700 nonrogue steam_damage blasts peak chains flank retreat'.split()
out.writerow(['batch','realm',*keys])
for b in map(Path,sys.argv[1:]):
    for path in sorted(b.glob('realm*')):
        c=scan(path)
        out.writerow([b.name,path.name,*[c[k] for k in keys]])
