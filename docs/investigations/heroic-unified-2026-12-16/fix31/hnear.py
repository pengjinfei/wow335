# 逃亡段盗贼静止时离最近憎恶的距离分布、血量最低值；hnear.py dirs
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec']
    rg=next(k for k in g if 'rogue' in g[k]);P={};A=collections.defaultdict(list);hp={}
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000
        if c[1]=='state' and c[2]==rg and c[7].startswith('pos:'): P[s]=tuple(map(float,c[7][4:].split(',')))[:2];hp[s]=c[3:7]
        elif c[5]=='37069' and c[7].startswith('unit:') and 'alive=true combat=true' in c[7]:
            m=re.match(r'unit:pos=([-\d.]+),([-\d.]+)',c[7]);A[s].append((float(m[1]),float(m[2])))
    H=collections.Counter()
    for s,a in A.items():
        if s in P:
            q=min(math.dist(P[s],x) for x in a);H['<=2' if q<=2 else '2-3' if q<=3 else '3-6' if q<=6 else '>6']+=1
    return H
if __name__=='__main__':
    T=collections.Counter();n=0
    with ProcessPoolExecutor(6) as e:
        for h in e.map(job,sys.argv[1:]): n+=1;T+=h
    print(n,{k:round(v/n,1) for k,v in sorted(T.items())})
