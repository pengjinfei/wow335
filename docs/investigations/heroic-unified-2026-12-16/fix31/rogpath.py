"""盗贼离首领 >8 码的每一秒：绕开所有冰面走到首领 4–5.5 码内的最短路比直线多多少；无路=-1；首领在冰里=-2"""
import sys,math,gzip,re,heapq,collections,glob,os
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import icepath3 as I
def path(P,b,c,reach):
    clear=10.5; ice=lambda x,y:min([math.hypot(p-x,q-y) for p,q in P] or [99])
    if ice(*c)+reach<clear: return -2
    lim=min(clear,ice(*b)-.5);S=(0,0);cost={S:0};Q=[(0,S)]
    while Q:
        d,u=heapq.heappop(Q)
        if d>cost[u]: continue
        x,y=b[0]+3*u[0],b[1]+3*u[1]
        if u!=S and math.hypot(x-c[0],y-c[1])<=reach and ice(x,y)>=clear: return d
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                v=(u[0]+dx,u[1]+dy)
                if v==u or max(map(abs,v))>24: continue
                nx,ny=b[0]+3*v[0],b[1]+3*v[1];e=d+3*math.hypot(dx,dy)
                if e>=cost.get(v,1e9) or ice(nx,ny)<lim or (round((nx-I.X0)/3),round((ny-I.Y0)/3)) not in I.G: continue
                cost[v]=e;heapq.heappush(Q,(e,v))
    return -1
def load(r):
    pos=collections.defaultdict(dict);ice=collections.defaultdict(set);boss={};rog=None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8: continue
        s=int(c[0])//1000;x=c[7]
        if x.startswith('pos:'): pos[s][c[2]]=tuple(map(float,x[4:].split(',')[:2]))
        elif x.startswith('aoe:') and c[4] in('69628','69238'): m=re.search(r'pos=([-\d.]+),([-\d.]+)',x);ice[s].add((float(m[1]),float(m[2])))
        elif x.startswith('unit:') and c[5]=='36658': m=re.search(r'pos=([-\d.]+),([-\d.]+)',x);boss[s]=(float(m[1]),float(m[2]))
        if not rog and c[1]=='spell' and c[4] in('48638','57993','57970','6774') and len(c[2])==4: rog=c[2]
    return {s:v[rog] for s,v in pos.items() if rog in v},{s:list(v) for s,v in ice.items()},boss
def one(r):
    p,ice,b=load(r);o=[]
    for s in sorted(ice):
        if s in p and s in b and math.dist(p[s],b[s])>8:
            k=path(ice[s],p[s],b[s],4.5); d=math.dist(p[s],b[s]); o.append((s,round(d),k if k<0 else round(k-d)))
    return r[len(I.D):],o
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(I.D+g+'/realm*')) if os.path.exists(r+'/events.tsv.gz') and '-pos-' in open(r+'/terminal.json').read()]
    C=collections.Counter()
    with Pool(8) as q: R=q.map(one,rs,1)
    for r,o in R:
        for s,d,k in o: C['首领在冰里' if k==-2 else '无路' if k==-1 else '多走<=20' if k<=20 else '多走>20']+=1
        # 连续段
        segs=[];
        for s,d,k in o:
            if segs and s-segs[-1][-1][0]<=2: segs[-1].append((s,d,k))
            else: segs.append([(s,d,k)])
        for g in segs:
            if len(g)>=12: print(r,g[0][0],len(g),'秒 多走/无路:',' '.join('%d'%k for _,_,k in g))
    print(len(rs),'场',dict(C))
