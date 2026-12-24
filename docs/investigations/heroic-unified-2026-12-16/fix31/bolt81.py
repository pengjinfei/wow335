# 法庭：召唤者每次打非坦时，坦克身上有几只护卫者、召唤者离集合点多远、离坦克多远 → 新规则是否管得着
import sys,gzip,re,glob,math,collections,statistics as st
from concurrent.futures import ProcessPoolExecutor
HOLD=(915.0,355.0)
def job(d):
    if 'heroic-hos' not in open(d+'/request.json').read(): return
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    tk=next(k for k,v in g.items() if v=='paladin');U={};P=None;C=collections.Counter();tot=0
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;s=c[7]
        if c[2]==tk and s.startswith('pos:'): P=tuple(map(float,s[4:].split(',')[:2]))
        elif s.startswith('unit:pos') and c[5] in('27983','27984') and 'alive=true' in s: U[c[2]]=(t,c[5],c[3],tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+)',s).groups())))
        elif c[1]=='damage' and c[5]=='27984' and c[3] in g and c[3]!=tk:
            v=int(c[6]);tot+=v
            n=sum(1 for x in U.values() if x[1]=='27983' and x[2]==tk and t-x[0]<1.6)
            r=math.dist(U[c[2]][3],HOLD) if c[2] in U else -1
            C['新规则管得着(>=2只,20-35码)' if n>=2 and 20<r<=35 else '>35码' if r>35 else '<=20码' if 0<=r<=20 else '坦克不足2只,20-35码' if r>0 else '位置不明']+=v
    return '/'.join(d.split('/')[-2:]),tot,C
if __name__=='__main__':
    ds=[r.rstrip('/') for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(6) as p: A=[a for a in p.map(job,ds) if a]
    X=[a[1] for a in A];S=sum((a[2] for a in A),collections.Counter())
    print(len(A),'场 均',round(st.mean(X)),'中位',round(st.median(X)),'标准差',round(st.pstdev(X)),{k:round(v/len(A)) for k,v in S.most_common()})
    if len(A)<15: [print(a[0],a[1],dict(a[2])) for a in sorted(A,key=lambda a:-a[1])[:4]]
