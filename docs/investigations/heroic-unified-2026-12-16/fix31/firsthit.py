"""Tribunal: per protector (27983), whose damage reaches it first and what it does to the non-tanks in the next 6 s. Usage: firsthit.py DATA runs.tsv..."""
import gzip,sys,csv
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
D=Path(sys.argv[1])
def one(k):
    p=D/k[0]/k[1]; r={}
    for f in p.glob('rosters/*slot-*.tsv'):
        r[next(s.split()[-1] for s in f.read_text().splitlines() if s.startswith('guid\t'))]=int(f.stem.rsplit('slot-',1)[1].split('-')[0])
    guards=set(); first={}; hurt=[]
    for l in gzip.open(p/'events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8: continue
        if c[1]=='state' and c[5]=='27983': guards.add(c[2])
        elif c[1]=='damage':
            if c[2] in r and c[3] in guards and c[3] not in first and int(c[6])>0: first[c[3]]=(int(c[0]),r[c[2]],c[4])
            elif c[5]=='27983' and c[3] in r and r[c[3]]: hurt.append((int(c[0]),r[c[3]],int(c[6]),c[2]))
    return [(s,sp,sum(a for x,w,a,g in hurt if g==gd and t<=x<t+6000)) for gd,(t,s,sp) in first.items()]
if __name__=='__main__':
    ks=[(r[0],r[1]) for f in sys.argv[2:] for r in csv.reader(open(f),delimiter='\t') if len(r)>2 and r[2]=='hos']
    a=defaultdict(list)
    with ProcessPoolExecutor(8) as ex:
        for x in ex.map(one,ks):
            for s,sp,h in x: a[(s,sp)].append(h); a[(s,'all')].append(h)
    for k,v in sorted(a.items(),key=lambda i:-len(i[1]))[:14]: print(k,len(v),'mean hurt',round(sum(v)/len(v)),'>=5k',f"{sum(h>=5000 for h in v)/len(v):.0%}")
