"""icepath.py：泰兰努斯战，牧师/远程离坦克太远的每一秒：现规则选出什么（直走/拐一次/穿冰），以及栅格最短路有没有完全避开冰面的走法。"""
import sys,math,heapq,json,gzip,glob,os,re,pickle,collections
from multiprocessing import Pool
sys.path.insert(0,'/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/tools/runlab')
T=os.environ.get('TMPDIR','/tmp')+'/'
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
W='/Users/nowcoder/IdeaProjects/github/wow335/data/world/'
X0,X1,Y0,Y1,ST=950,1072,100,236,3
def walk():
    c=T+'icewalk3.pkl'
    if os.path.exists(c): return pickle.load(open(c,'rb'))
    import replay
    N=replay.load_nav(W+'mmaps',658,(X0,Y0,X1,Y1),615,645)['polys'];i=0;P=[]
    while i<len(N):
        n=N[i];q=N[i+1:i+1+3*n];i+=1+3*n;P.append([(q[k]/10,q[k+1]/10) for k in range(0,3*n,3)])
    g=set()
    for p in P:
        xs=[a for a,_ in p];ys=[b for _,b in p]
        for gx in range(max(0,int((min(xs)-X0)//ST)),int((max(xs)-X0)//ST)+2):
            for gy in range(max(0,int((min(ys)-Y0)//ST)),int((max(ys)-Y0)//ST)+2):
                x,y=X0+gx*ST,Y0+gy*ST;s=0;ok=True
                for a,b in zip(p,p[1:]+p[:1]):
                    k=(b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])
                    if abs(k)<1e-9: continue
                    if s*k<0: ok=False;break
                    s=s or (1 if k>0 else -1)
                if ok: g.add((gx,gy))
    pickle.dump(g,open(c,'wb'));return g
def ww(x,y):
    wx,wy=-9.,20.;t=max(0,min(1,((x-1061)*wx+(y-103)*wy)/(wx*wx+wy*wy)));return math.hypot(x-1061-t*wx,y-103-t*wy)
def cross(P,fx,fy,x,y,clear=10.5):
    n=0
    for px,py in P:
        if math.hypot(px-x,py-y)<clear: return -1
        sx,sy=x-fx,y-fy;t=max(0,min(1,((px-fx)*sx+(py-fy)*sy)/max(sx*sx+sy*sy,.01)))
        if math.hypot(px-fx-t*sx,py-fy-t*sy)<min(clear,math.hypot(px-fx,py-fy)-.5): n+=1
    return n
def rule(P,b,c,reach):
    a0=math.atan2(b[1]-c[1],b[0]-c[0]);best=1e9;tg=None
    for r in (reach,reach-6,reach-12):
        for st in range(13):
            for sg in (1,-1):
                if st==0 and sg<0: continue
                a=a0+sg*st*math.pi/12;x,y=c[0]+math.cos(a)*r,c[1]+math.sin(a)*r;k=cross(P,*b,x,y)
                if k<0 or ww(x,y)<24: continue
                if k==0 and st==0 and r==reach: return '直走',(x,y)
                q=k*100+math.hypot(x-b[0],y-b[1])
                if q<best: best,tg=q,(x,y)
    if best<100: return '直走',tg
    cb=1e9
    for out in (8,14,20,26):
        for i in range(16):
            a=i*math.pi/8;x,y=b[0]+out*math.cos(a),b[1]+out*math.sin(a);l=max(0,math.hypot(c[0]-x,c[1]-y)-reach);s=math.atan2(y-c[1],x-c[0]);ex,ey=x-l*math.cos(s),y-l*math.sin(s)
            if out+l>=cb or cross(P,*b,x,y) or cross(P,x,y,ex,ey) or ww(x,y)<24 or ww(ex,ey)<24: continue
            if (round((x-X0)/ST),round((y-Y0)/ST)) not in G: continue
            cb=out+l;tg=(x,y)
    if cb<1e9: return '拐弯',tg
    return ('穿冰' if tg else '无'),tg
def grid(P,b,c,reach,clear=10.5):
    s=(round((b[0]-X0)/ST),round((b[1]-Y0)/ST));Q=[(0,s)];dist={s:0};d0=min([math.hypot(px-b[0],py-b[1]) for px,py in P] or [99])
    while Q:
        d,u=heapq.heappop(Q)
        if d>dist[u]: continue
        x,y=X0+u[0]*ST,Y0+u[1]*ST
        if math.hypot(x-c[0],y-c[1])<=reach and all(math.hypot(px-x,py-y)>=clear for px,py in P) and ww(x,y)>=24: return d
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                v=(u[0]+dx,u[1]+dy)
                if v==u or v not in G: continue
                nx,ny=X0+v[0]*ST,Y0+v[1]*ST
                m=min([math.hypot(px-nx,py-ny) for px,py in P] or [99])
                if m<min(clear,d0-.5) or (ww(nx,ny)<24 and ww(nx,ny)<ww(x,y)): continue
                e=d+ST*math.hypot(dx,dy)
                if e<dist.get(v,1e9): dist[v]=e;heapq.heappush(Q,(e,v))
    return None
G=walk()
def one(r):
    try:
        if '-pos-' not in json.load(open(r+'/terminal.json'))['scenario']: return
    except Exception: return
    pos=collections.defaultdict(dict);ice=collections.defaultdict(list);h=t=None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8: continue
        s=int(c[0])//1000;x=c[7]
        if x.startswith('heal_actions'): h=c[2]
        elif x.startswith('tank_actions'): t=c[2]
        elif x.startswith('pos:'): pos[s][c[2]]=tuple(map(float,x[4:].split(',')[:2]))
        elif x.startswith('aoe:') and c[4] in('69628','69238'):
            m=re.search(r'pos=([-\d.]+),([-\d.]+)',x);ice[s].append((float(m[1]),float(m[2])))
    o=[]
    for s in sorted(ice):
        b,c=pos[s].get(h),pos[s].get(t)
        if not b or not c or math.dist(b,c)<=34.5+3: continue
        P=list(set(ice[s]));k,tg=rule(P,b,c,34.5);o.append((s,k,tg and tuple(round(z) for z in tg),grid(P,b,c,34.5),round(math.dist(b,c))))
    return r[len(D):],o
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(D+g+'/realm*') if os.path.exists(r+'/events.tsv.gz')]
    C=collections.Counter()
    with Pool(9) as p: R=sorted(filter(None,p.imap_unordered(one,rs,2)))
    for r,o in R:
        for x in o: C[x[1],'有绕路' if x[3] is not None else '无绕路']+=1
        if len(rs)<4:
            for x in o: print(r,*x)
        elif sum(x[1] in('穿冰','无') for x in o)>=8: print(r,'离远秒',len(o),'穿冰',sum(x[1]=='穿冰' for x in o),'其中有绕路',sum(x[1]=='穿冰' and x[3] is not None for x in o),'绕路长',sorted({round(x[3]) for x in o if x[1]=='穿冰' and x[3] is not None}))
    print(len(R),'场',dict(C))
