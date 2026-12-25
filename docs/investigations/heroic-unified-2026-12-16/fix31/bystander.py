# 已在战斗中，非坦第一个惹上新怪：该非坦当时的目标离坦克多远、坦克离新怪比它远多少
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    try: sc=re.search(r'heroic-(\w+?)5?-run',open(d+'/request.json').read())[1]
    except Exception: return
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    tk=next((k for k,v in g.items() if v=='paladin'),None)
    if not tk: return
    P={};U={};hit={};o=[];dead=[];eng={}
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;s=c[7]
        if c[2] in g and s.startswith('pos:'): P.setdefault(c[2],[]).append((t,tuple(map(float,s[4:].split(',')[:3]))))
        elif s.startswith('unit:pos'):
            x=re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+)',s);U.setdefault(c[2],[]).append((t,tuple(map(float,x.groups()))))
        elif c[1]=='damage' and c[2] in g and c[3] not in g: hit[c[2]]=(t,c[3])
        elif c[1]=='death' and c[2] in g: dead.append((t,g[c[2]]))
        elif s.startswith('creature_engage'):
            m=c[2];w=c[3]
            old=[x for x,tt in eng.items() if 3<t-tt]
            if w in g and w!=tk and m not in eng and w in hit and t-hit[w][0]<3 and hit[w][1] in eng and t-eng[hit[w][1]]>3 and w in P and tk in P:
                f=hit[w][1];q=tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+)',s).groups()))
                pw,pt=P[w][-1][1],P[tk][-1][1]
                if math.dist(pt,q)-math.dist(pw,q)>8 and math.dist(pt,pw)>8 and f in U:
                    back=[x for x in P[w] if x[0]<t-5][-1:]
                    fu=U[f][-1][1];fo=[x for x in U[f] if x[0]<t-5][-1:]
                    o.append((t,g[w],c[5],round(math.dist(pw,q)),round(math.dist(pt,q)),round(math.dist(pw,fu)),round(math.dist(fo[0][1],fu)) if fo else -1,round(math.dist(back[0][1],pw)) if back else -1,m))
            eng[m]=t
    # 合并 5 秒内同一人
    R=[]
    for x in o:
        if R and x[0]-R[-1][0]<5 and x[1]==R[-1][1]: R[-1][-1]+=1;continue
        R.append([*x[:8],1])
    for x in R: x.append(any(0<=t-x[0]<12 and w==x[1] for t,w in dead))
    return '/'.join(d.split('/')[-2:]),sc,R
if __name__=='__main__':
    ds=[r.rstrip('/') for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(8) as p: A=[a for a in p.map(job,ds,chunksize=2) if a]
    n=collections.Counter(a[1] for a in A);C=collections.defaultdict(lambda:[0,0,0])
    L=[]
    for d,sc,R in A:
        for x in R:
            k=(sc,x[1]);C[k][0]+=1;C[k][1]+=x[9];C[k][2]+=x[6]>8;L.append((d,sc,*x))
    print('场',len(A),'次',len(L),'死',sum(x[-1] for x in L));print('副本 职业 次 死 其中自己目标5秒内跑了>8码')
    for k,v in sorted(C.items(),key=lambda k:-k[1][0])[:25]: print(k,v,'共%d场'%n[k[0]])
    for x in L:
        if x[-1]: print(x)
