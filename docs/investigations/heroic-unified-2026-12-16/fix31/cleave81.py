# 法庭：每一下打到盗贼的护卫者顺劈，前 2 秒怪转了多少度、坦克挪了多远、盗贼挪了多远、命中时盗贼在怪正面几度、怪的目标是谁
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
def ang(a): return abs((a+math.pi)%(2*math.pi)-math.pi)*180/math.pi
def job(d):
    if 'heroic-hos' not in open(d+'/request.json').read(): return []
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    N={v:k for k,v in g.items()};P=collections.defaultdict(list);U=collections.defaultdict(list);H=[]
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;s=c[7]
        if c[2] in g and s.startswith('pos:'): P[c[2]].append((t,)+tuple(map(float,s[4:].split(',')))[:2])
        elif s.startswith('unit:pos') and c[5]=='27983':
            x=re.search(r'pos=([-\d.]+),([-\d.]+),[-\d.]+ o=([-\d.]+)',s);U[c[2]].append((t,float(x[1]),float(x[2]),float(x[3]),c[3]))
        elif c[1]=='damage' and c[4]=='42724' and c[3]==N['rogue'] and int(c[6]): H.append((t,c[2],int(c[6])))
    near=lambda L,t:min(L,key=lambda x:abs(x[0]-t))
    o=[]
    for t,m,v in H:
        if m not in U: continue
        a,b=near(U[m],t),near(U[m],t-2.2);tk,rg=N['paladin'],N['rogue']
        ta,tb,ra,rb=near(P[tk],t),near(P[tk],t-2.2),near(P[rg],t),near(P[rg],t-2.2)
        face=round(ang(math.atan2(ra[2]-a[2],ra[1]-a[1])-a[3]))
        o.append(('/'.join(d.split('/')[-2:]),round(t,1),v,'怪目标',g.get(a[4],a[4]),'怪转',round(ang(a[3]-b[3])),'坦克挪',round(math.dist(ta[1:3],tb[1:3]),1),'盗贼挪',round(math.dist(ra[1:],rb[1:]),1),'盗贼在正面',face,'坦克离怪',round(math.dist(ta[1:3],a[1:3]),1),'盗贼离怪',round(math.dist(ra[1:],a[1:3]),1)))
    return o
if __name__=='__main__':
    ds=[r.rstrip('/') for b in sys.argv[2:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(8) as p: R=[x for r in p.map(job,ds) for x in r]
    if sys.argv[1]=='v':
        for x in R: print(*x)
    C=collections.Counter()
    for x in R:
        k='怪正打别人' if x[4]!='paladin' else '怪跟着坦克转>60度' if x[6]>60 else '坦克挪动>3码' if x[8]>3 else '盗贼自己走>3码' if x[10]>3 else '都没动'
        C[k]+=1
    print(len(R),C)
