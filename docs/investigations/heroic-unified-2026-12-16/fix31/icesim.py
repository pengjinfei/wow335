"""icesim.py <场次>...：从牧师首次离坦克太远那一秒起闭环走：旧规则（最多拐一次）对新规则（最短路），冰面和坦克位置按记录逐秒变化。"""
import sys,math,heapq,json,gzip,re,collections
import icepath as I
def leg(P,b,c,reach):
    clear=10.5; ice=lambda x,y:min([math.hypot(p-x,q-y) for p,q in P] or [99]); lim=min(clear,ice(*b)-.5); S=(0,0);cost={S:0};fr={};Q=[(0,S)]
    at=lambda n:(b[0]+3*n[0],b[1]+3*n[1])
    while Q:
        d,u=heapq.heappop(Q)
        if d>cost[u]: continue
        x,y=at(u)
        if u!=S and math.hypot(x-c[0],y-c[1])<=reach and ice(x,y)>=clear and I.ww(x,y)>=24:
            while u!=S:
                t=at(u)
                if I.cross(P,*b,*t)==0: return t
                u=fr[u]
            return t
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                v=(u[0]+dx,u[1]+dy)
                if v==u or max(map(abs,v))>24: continue
                nx,ny=at(v);e=d+3*math.hypot(dx,dy)
                if e>=cost.get(v,1e9) or ice(nx,ny)<lim or (I.ww(nx,ny)<24 and I.ww(nx,ny)<I.ww(x,y)) or (round((nx-I.X0)/3),round((ny-I.Y0)/3)) not in I.G: continue
                cost[v]=e;fr[v]=u;heapq.heappush(Q,(e,v))
def esc(P,b,c,reach):
    best=None
    for k in range(11):
        st=3+1.5*k
        for i in range(24):
            a=i*math.pi/12;x,y=b[0]+st*math.cos(a),b[1]+st*math.sin(a)
            if any(math.hypot(p-x,q-y)<10.5 for p,q in P) or (I.ww(x,y)<24 and I.ww(x,y)<I.ww(*b)): continue
            q=st+2*max(0,math.hypot(x-c[0],y-c[1])-reach)+100*max(0,I.cross(P,*b,x,y))
            if best is None or q<best[0]: best=(q,x,y)
    return best and best[1:]
def sim(ice,tank,b,s0,new):
    inice=esc_n=0;tg=None;forced=False;away=0
    for k in range(0,600):
        s=s0+k//10
        if s not in tank: return '记录结束',k/10,inice/10,esc_n
        P=ice.get(s,[]);c=tank[s];dm=min([math.hypot(p-b[0],q-b[1]) for p,q in P] or [99])
        if forced and tg and math.dist(b,tg)<.4: forced=False;tg=None
        if dm<10:
            if not forced:
                e=esc(P,b,c,36.5)
                if e: tg=e;forced=True;esc_n+=1
        elif not forced and k%5==0:
            if math.dist(b,c)<=37.5: return '到位',k/10,inice/10,esc_n
            kind,t=I.rule(P,b,c,34.5)
            if new and kind in('拐弯','穿冰','无'): t=leg(P,b,c,34.5) or t
            tg=t
        inice+=dm<8.5
        if tg:
            L=math.dist(b,tg);v=.7*(.24 if dm<8.5 else 1)
            if L>0: f=min(1,v/L);b=(b[0]+f*(tg[0]-b[0]),b[1]+f*(tg[1]-b[1]))
    return '60秒未到',60,inice/10,esc_n
def load(r):
    pos=collections.defaultdict(dict);ice=collections.defaultdict(list);h=t=None
    for l in gzip.open(I.D+r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8: continue
        s=int(c[0])//1000;x=c[7]
        if x.startswith('heal_actions'): h=c[2]
        elif x.startswith('tank_actions'): t=c[2]
        elif x.startswith('pos:'): pos[s][c[2]]=tuple(map(float,x[4:].split(',')[:2]))
        elif x.startswith('aoe:') and c[4] in('69628','69238'):
            m=re.search(r'pos=([-\d.]+),([-\d.]+)',x);ice[s].append((float(m[1]),float(m[2])))
    return {s:list(set(v)) for s,v in ice.items()},{s:v[t] for s,v in pos.items() if t in v},{s:v[h] for s,v in pos.items() if h in v}
def one(r):
    ice,tank,heal=load(r);o=[];skip=0
    for s in sorted(ice):
        if s<skip or s not in heal or s not in tank or math.dist(heal[s],tank[s])<=37.5: continue
        if I.rule(ice[s],heal[s],tank[s],34.5)[0]!='穿冰': continue
        o.append((r,s,'旧',sim(ice,tank,heal[s],s,0),'新',sim(ice,tank,heal[s],s,1)));skip=s+15
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(9) as p:
        R=[x for o in p.map(one,sys.argv[1:],1) for x in o]
    for x in R: print(*x)
    for n,k in(('旧',3),('新',5)): print(n,collections.Counter(x[k][0] for x in R),'平均秒 %.1f 冰上秒 %.1f 被拉回 %.1f'%tuple(sum(x[k][j] for x in R)/len(R) for j in(1,2,3)))
