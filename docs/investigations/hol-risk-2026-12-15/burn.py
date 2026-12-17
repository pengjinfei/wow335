"""Arcing Burn damage and chains by original target. Include absorbed hits in casts, not damage."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import gzip
import sys


def split(f):
    casts, hits, team = defaultdict(list), [], set()
    for line in gzip.open(f,'rt'):
        t,k,s,d,p,e,v,x = line.rstrip('\n').split('\t',7)
        if k=='state':
            if x.startswith('tank_state:'):
                tank=s
            elif x.startswith('heal_actions:'):
                healer=s
            elif x.startswith('resource:'):
                team.add(s)
        if p=='59834' and e=='28926':
            if k=='spell':
                casts[s].append((int(t),d))
            if k=='damage':
                hits.append((s,int(t),d,int(v)))
    assert {tank,healer} <= team and len(team)==5
    def role(w):
        return 'T' if w==tank else 'H' if w==healer else 'D'
    stats=Counter()
    for s,t,d,v in hits:
        if d not in team:
            continue
        a,=[w for ms,w in casts[s] if abs(t-ms)<=10]
        stats[role(a)+('direct' if d==a else 'chain')] += v
        if d==a:
            stats[role(a)+'hits']+=1
        if role(d)=='D':
            stats['toD']+=v
    return stats


if __name__=='__main__':
    cols=[a+k for a in 'THD' for k in ['hits','direct','chain']]+['toD']
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['batch','realm',*cols])
    for b in map(Path,sys.argv[1:]):
        for f in sorted(b.glob('realm*/events.tsv.gz')):
            c=split(f)
            out.writerow([b.name,f.parent.name,*(c[k] for k in cols)])
