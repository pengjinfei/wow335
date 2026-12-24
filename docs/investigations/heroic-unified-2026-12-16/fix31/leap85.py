# 28580 弹跳/后撤：怪 1.5 秒内挪 >8 码；其后 6 秒盗贼和坦克谁先到、是否惹上新怪、死人
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    if 'heroic-hol' not in open(d+'/request.json').read(): return
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    N={v:k for k,v in g.items()};P=collections.defaultdict(list);U=collections.defaultdict(list);E=[];X=[];o=[]
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;s=c[7]
        if c[2] in g and s.startswith('pos:'): P[g[c[2]]].append((t,tuple(map(float,s[4:].split(',')[:3]))))
        elif s.startswith('unit:pos') and c[5]=='28580' and 'combat=true' in s:
            U[c[2]].append((t,tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+)',s).groups()))))
        elif s.startswith('creature_engage') and c[3] in g: E.append((t,g[c[3]],c[2],c[5]))
        elif c[1]=='death' and c[2] in g: X.append((t,g[c[2]]))
    at=lambda k,t:min(P[k],key=lambda x:abs(x[0]-t))[1]
    for m,L in U.items():
        last=-99
        for a,b in zip(L,L[1:]):
            if b[0]-a[0]<1.6 and math.dist(a[1],b[1])>8 and b[0]-last>6:
                last=b[0];t=b[0]
                new=[e for e in E if t-1<e[0]<t+8 and e[2]!=m]
                o.append(('/'.join(d.split('/')[-2:]),round(t),'弹',round(math.dist(a[1],b[1])),'3秒后离怪 贼',round(math.dist(at('rogue',t+3),b[1])),'坦',round(math.dist(at('paladin',t+3),b[1])),'新惹',[(e[1],e[3]) for e in new],'死',[x for x in X if t<x[0]<t+12]))
    return o
if __name__=='__main__':
    ds=[r.rstrip('/') for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(8) as p: A=[a for a in p.map(job,ds,chunksize=2) if a is not None]
    L=[x for a in A for x in a];print('场',len(A),'弹跳',len(L),'贼贴上(<7)',sum(x[5]<7 for x in L),'其中坦不在(>10)',sum(x[5]<7 and x[7]>10 for x in L),'惹到新怪',sum(bool(x[9]) for x in L),'死',sum(bool(x[-1]) for x in L))
    for x in L:
        if x[9] or x[-1]: print(*x)
