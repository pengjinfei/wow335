# 每组怪首次接战打中谁，按路线条目有没有 hold=/from= 分类；routehit.py <路线目录> dirs
import sys,gzip,re,glob,math,collections,json
from concurrent.futures import ProcessPoolExecutor
RT=sys.argv[1];R={}
for f in glob.glob(RT+'/*.route'):
    mp=f.rsplit('/',1)[1].split('-')[0];L=[]
    for l in open(f):
        m=re.match(r'pack (\d+) .*?side=(\d) .*?spawns=([\d,]+)',l)
        if m and m[2]!='1': h=l.split('#')[0];L.append((m[1],set(m[3].split(',')),'hold=' in h,'from=' in h))
    R[mp]=L
def job(d):
    try:
        rq=open(d+'/request.json').read();g={}
        mp=None
        sc=re.search(r'heroic-(\w+?)5?-run',rq)[1]
        mp=dict(uk='574',nexus='576',an='601',ak='619',dtk='600',vh='608',gd='604',hos='599',hol='602',cos='595',up='575',fos='632',toc='650',hor='668',pos='658',oc='578')[sc]
        for r in glob.glob(d+'/rosters/*slot-*.tsv'):
            kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
        tk=next(k for k,v in g.items() if v=='paladin');P={};o={};S2={s:p[0] for p in R[mp] for s in p[1]}
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000;s7=c[7]
            if c[2] in g and s7.startswith('pos:'): P[c[2]]=tuple(map(float,s7[4:].split(',')))
            elif s7.startswith('resource:hp=') and c[2] in g and c[2]!=tk:
                m=re.match(r'resource:hp=(\d+)/(\d+)',s7)
                for x in o.values():
                    if x[0]<=t<x[0]+15: x[3]=min(x[3],100*int(m[1])/max(1,int(m[2])))
            elif c[1]=='death' and c[2] in g:
                for x in o.values():
                    if x[0]<=t<x[0]+15 and c[2]!=tk: x[4]+=1
            elif s7.startswith('creature_engage'):
                m=re.search(r'spawn_id=(\d+)',s7);n=S2.get(m[1]) if m else None
                if n and n not in o and tk in P:
                    q=tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+)',s7).groups()));dt=math.dist(P[tk][:2],q)
                    o[n]=[t,c[3]!=tk and c[3] in g,min([math.dist(P[k][:2],q) for k in P if k!=tk] or [99])<dt-1,100,0]
        return sc,mp,o
    except Exception as e: return
if __name__=='__main__':
    T=collections.defaultdict(lambda:[0,0,0,0,0,0])
    with ProcessPoolExecutor(6) as e:
        for r in e.map(job,sys.argv[2:],chunksize=8):
            if not r: continue
            for n,x in r[2].items():
                a=T[r[0],r[1],n];a[0]+=1;a[1]+=x[1];a[2]+=x[2];a[3]+=x[3]<40;a[4]+=x[1] and x[3]<40;a[5]+=x[4]
    K={(mp,p[0]):('hold' if p[2] else 'from' if p[3] else 'none') for mp,L in R.items() for p in L}
    C=collections.defaultdict(lambda:[0]*7)
    for (q,mp,n),a in T.items():
        k=K[mp,n];C[k][6]+=1
        for i in range(6): C[k][i]+=a[i]
    print('类 | 接战 | 首击非坦 | 坦克不是最近 | 非坦<40% | 首击非坦且<40% | 15秒内非坦死亡 | 组数')
    for k,a in C.items(): print(k,a[:1],f'{a[1]/a[0]:.1%} {a[2]/a[0]:.1%} {a[3]/a[0]:.1%} {a[4]/a[0]:.2%}',a[5],a[6])
    print('--- 首击非坦且<40% 最多的组');
    for (q,mp,n),a in sorted(T.items(),key=lambda x:-(x[1][4]+3*x[1][5]))[:28]: print(q,n,K[mp,n],'接战',a[0],'首击非坦',a[1],'不最近',a[2],'<40',a[3],'首击且<40',a[4],'死',a[5])
