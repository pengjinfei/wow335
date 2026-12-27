# 两批全量按副本分层的随机打乱检验：差值是真变化还是场间波动。用法 python3 perm.py <新批次,逗号> <旧批次,逗号>
import sys,glob,os,random,collections
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cmp105,loose,flank
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(a):
    s,r=a; d,o=cmp105.one(r); o=collections.Counter(o); l=loose.one(r)
    if l: o.update(l[1])
    q=[z for z in flank.one(r) if z[0]>1]; o['多怪顺劈']=len(q); o['多怪顺劈>=3只正面']=sum(z[1]>=3 for z in q)
    return s,d,o
def stat(Z,k):
    G=collections.defaultdict(lambda:([],[]))
    for s,d,o in Z: G[d][s].append(o[k])
    G=[g for g in G.values() if g[0] and g[1]]; n=sum(len(g[0]) for g in G)
    f=lambda G:sum(len(a)*(sum(a)/len(a)-sum(b)/len(b)) for a,b in G)/n
    x=f(G); R=random.Random(1); hit=0; N=5000
    for _ in range(N):
        H=[]
        for a,b in G:
            q=a+b; R.shuffle(q); H.append((q[:len(a)],q[len(a):]))
        hit+=abs(f(H))>=abs(x)-1e-9
    old=sum(len(a)*sum(b)/len(b) for a,b in G)/n
    return old,old+x,(hit+1)/(N+1)
if __name__=='__main__':
    rs=[(s,r) for s,a in enumerate(sys.argv[1:3]) for g in a.split(',') for r in sorted(glob.glob(D+g+'/realm*')) if os.path.exists(r+'/events.tsv.gz')]
    with Pool(9) as p: Z=p.map(one,rs,chunksize=1)
    print(len(rs),'场')
    for k in('抢','抢萨','抢法','抢贼','抢牧','打非坦秒','首个目标非坦','非坦承伤k','坦承伤k','多怪顺劈','多怪顺劈>=3只正面','打断','佯攻','停火段','伤贼','伤萨','伤法','分'):
        a,b,p=stat(Z,k); print(f'{k}\t{a:.2f}\t{b:.2f}\tp={p:.3f}')
    G=collections.defaultdict(lambda:([],[]))
    for s,d,o in Z: G[d][s].append(round(o['打非坦秒']))
    for d,g in sorted(G.items(),key=lambda x:sum(x[1][1])/len(x[1][1])-sum(x[1][0])/len(x[1][0]))[:4]: print('打非坦秒',d,'旧',g[1],'新',g[0])
