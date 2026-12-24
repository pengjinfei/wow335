# 离线估算 H5-85 规则：盗贼的目标（最近 3 秒打过的怪）离坦克 >8 码、离盗贼 >5 码、旁边 20 码内有未战斗的敌对怪 → 会被拦；连续秒数
import sys,gzip,re,glob,math,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    try: sc=re.search(r'heroic-(\w+?)5?-run',open(d+'/request.json').read())[1]
    except Exception: return
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    N={v:k for k,v in g.items()}
    if 'rogue' not in N or 'paladin' not in N: return
    P={};U={};last=None;segs=[];n=0
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;s=c[7]
        if s.startswith('unit:pos'):
            x=re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+)',s);U[c[2]]=(t,tuple(map(float,x.groups())),'combat=true' in s,'alive=true' in s and 'hostile=true' in s,c[5])
        elif c[1]=='damage' and c[2]==N['rogue'] and c[3] not in g: last=(t,c[3])
        elif c[2]==N['paladin'] and s.startswith('pos:'): P['t']=tuple(map(float,s[4:].split(',')[:3]))
        elif c[2]==N['rogue'] and s.startswith('pos:'):
            p=tuple(map(float,s[4:].split(',')[:3]))
            if not last or t-last[0]>3 or last[1] not in U or 't' not in P: continue
            u=U[last[1]]
            if t-u[0]>1.6 or not u[3] or not u[2]: continue
            n+=1
            if math.dist(P['t'],u[1])<=8 or math.dist(p,u[1])<=5: continue
            near=[v for k,v in U.items() if t-v[0]<1.6 and v[3] and not v[2] and math.dist(v[1],u[1])<=20]
            if not near: continue
            if segs and t-segs[-1][1]<2.5: segs[-1][1]=t
            else: segs.append([t,t,u[4],near[0][4]])
    return sc,'/'.join(d.split('/')[-2:]),n,[(a,round(b-a)+1,e,f) for a,b,e,f in segs]
if __name__=='__main__':
    ds=[r.rstrip('/') for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(6) as p: A=[a for a in p.map(job,ds,chunksize=2) if a]
    C=collections.defaultdict(lambda:[0,0,0,0,0]);K=collections.defaultdict(lambda:[0,0]);L=[]
    for sc,d,n,S in A:
        v=C[sc];v[0]+=1;v[1]+=n;v[2]+=len(S);v[3]+=sum(x[1] for x in S);v[4]=max([v[4]]+[x[1] for x in S])
        for x in S: K[sc,x[2],x[3]][0]+=1;K[sc,x[2],x[3]][1]+=x[1];L.append((x[1],sc,d,round(x[0]),x[2],x[3]))
    print('副本: 场, 有目标秒, 会拦次数, 会拦秒数, 最长连续')
    for k,v in sorted(C.items(),key=lambda x:-x[1][3]/x[1][1]): print(k,v,'占 %.1f%%'%(100*v[3]/v[1]))
    print('最长'); [print(x) for x in sorted(L,reverse=True)[:14]]
    print('组合'); [print(k,v) for k,v in sorted(K.items(),key=lambda x:-x[1][1])[:14]]
