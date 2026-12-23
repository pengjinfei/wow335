# lpass74：盗贼 ≤2 码停留的来源，新规则下的离线重选。 h75.py dirs
import sys,gzip,re,glob,math,collections,bisect
from concurrent.futures import ProcessPoolExecutor
E={'37069','36940','36941'};ACT={'mutilate':'48666','envenom':'57993','fan of knives':'51723','kidney shot':'8643','kick':'1766','rupture':'48672','slice and dice':'6774'}
def load(d):
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=(kv['spec'],kv.get('name',''))
    rg=next(k for k in g if 'rogue' in g[k][0]);tk=next(k for k in g if 'prot' in g[k][0])
    P=collections.defaultdict(list);U=collections.defaultdict(list);cast=[];hit=[];spray=[];HP=[]
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])
        if c[1]=='state' and c[2] in g and c[7].startswith('pos:'): P[c[2]].append((t,)+tuple(map(float,c[7][4:].split(','))))
        elif c[5] in E and c[7].startswith('unit:pos'):
            m=re.match(r'unit:pos=(\S+) o=(\S+)',c[7]);q=tuple(map(float,m[1].split(',')));U[c[2]].append((t,q[0],q[1],float(m[2]),c[3],'alive=true combat=true' in c[7],c[5],q[2]))
        elif c[1]=='spell' and c[2]==rg and c[4] in ACT.values(): cast.append((t,c[4]))
        elif c[1]=='damage' and c[2]==rg and int(float(c[6] or 0))>0: hit.append((t,c[3],int(float(c[6])),c[4]))
        elif c[1]=='damage' and c[4]=='70181' and c[3]==rg and int(float(c[6] or 0))>0: spray.append((t,c[2]))
    return g,rg,tk,P,U,cast,hit,spray
def at(S,t,tol=700):
    if not S: return None
    i=bisect.bisect(S,(t+1,));c=S[max(0,i-1):i+1];x=min(c,key=lambda s:abs(s[0]-t));return x if abs(x[0]-t)<=tol else None
def log(d,cast):
    # 盗贼成功施放序列对齐 -> 行号->时间
    import difflib
    L=[];mv=[];nm=None;n=0
    for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace'):
        n+=1
        if 'cnfive A:' in l:
            m=re.search(r'cnfive A:(.+?) - (OK)',l)
            if m:
                if m[1] in ACT: L.append((n,ACT[m[1]]))
                elif m[1] in('reach melee','set behind','hor escape keep up','hor escape formation','set facing','avoid aoe','follow','combat formation move','check melee flank'): mv.append((n,m[1],None))
        elif l.startswith('melee-back') and ' how=' in l:
            m=re.search(r'dist=([\d.]+) how=(\w+)',l);mv.append((n,'mb-'+m[2],float(m[1])))
        elif l.startswith('melee-back') and 'waits' in l: mv.append((n,'waits','front=true' in l))
    sm=difflib.SequenceMatcher(None,[x[1] for x in L],[x[1] for x in cast],autojunk=False);A=[]
    for a,b,k in sm.get_matching_blocks():
        for i in range(k): A.append((L[a+i][0],cast[b+i][0]))
    A.sort();xs=[a[0] for a in A];out=[]
    for m in mv:
        i=bisect.bisect(xs,m[0])
        if 0<i<len(A):
            (n0,t0),(n1,t1)=A[i-1],A[i]
            if t1-t0<30000: out.append((t0+(t1-t0)*(m[0]-n0)/(n1-n0),)+m[1:]+(t1-t0,))
    return out,len(L),len(cast),len(A)
def cleaves(U,P,rg,t):
    r=[]
    for k,S in U.items():
        u=at(S,t)
        if not u or not u[5] or u[6]!='37069' or u[4]==rg or u[4] not in P: continue
        v=at(P[u[4]],t)
        if not v: continue
        ds=math.dist(u[1:3],v[1:3])
        if ds<CR['37069']+1.5+4/3: r.append((k,u[1],u[2],u[3],v[1:3],True))
        else:
            f=math.atan2(v[2]-u[2],v[1]-u[1]);c=CR['37069']+1.5;r.append((k,v[1]-c*math.cos(f),v[2]-c*math.sin(f),f,v[1:3],False))
    return r
CR={'37069':3.0,'36940':1.0,'36941':1.0}
def infr(cl,x,y): return any(math.dist((x,y),c[4])<12.5 and abs((math.atan2(y-c[2],x-c[1])-c[3]+math.pi)%(2*math.pi)-math.pi)<=math.pi/2 for c in cl)
def fy(cl,a,b):
    n=math.dist(a,b);return sum(infr(cl,a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(1,math.ceil(n))) if n else 0
def ang(u,R): return abs((math.atan2(R[1]-u[2],R[0]-u[1])-u[3]+math.pi)%(2*math.pi)-math.pi)
def spots(cl,tg,tu,R,inF,lim,extra=0.0):
    # 返回 (cost,x,y,kind)；lim=离 stance 下限；extra=另加一圈更远的贴身点
    o=[]
    def add(x,y,c,k):
        if (c==0 or math.dist(R,(x,y))<=25) and not infr(cl,x,y) and not any(math.dist((x,y),s[1:3])<lim for s in cl): o.append((c+math.dist(R,(x,y))+4*fy(cl,R,(x,y)),x,y,k))
    own=False
    for c in cl:
        if c[0]==tg: own=True
        elif not inF: continue
        for a in(.75,1,1.25): add(c[1]+4.5*math.cos(c[3]+a*math.pi),c[2]+4.5*math.sin(c[3]+a*math.pi),0 if c[0]==tg else 5,'own' if c[0]==tg else 'oth')
    if not own and tu and infr(cl,*tu[1:3]):
        for r in [CR[tu[6]]+1.5]+([extra] if extra else []):
            for i in range(12): add(tu[1]+r*math.cos(i*math.pi/6),tu[2]+r*math.sin(i*math.pi/6),0,'beside')
    if inF:
        for r in(4,8,12):
            for i in range(12): add(R[0]+r*math.cos(i*math.pi/6),R[1]+r*math.sin(i*math.pi/6),10,'open')
    return sorted(o)
def job(d):
    g,rg,tk,P,U,cast,hit,spray=load(d);mv,a,b,c=log(d,cast);mv.sort();C=collections.Counter();X=[]
    C['casts log']+=a;C['casts ev']+=b;C['matched']+=c
    sng=[(t,k) for t,k,v,s in hit if s!='51723' and k in U]  # 单体伤害的目标
    def tgt(t):
        i=bisect.bisect(sng,(t,));n=[x for x in sng[max(0,i-1):i+1]];
        if not n: return None
        aft=[x for x in n if x[0]>=t and x[0]-t<4000]
        return (aft or [min(n,key=lambda x:abs(x[0]-t))])[0][1] if min(abs(x[0]-t) for x in n)<6000 else None
    def aboms(t): return [(at(S,t),k) for k,S in U.items() if (u:=at(S,t)) and u[5] and u[6]=='37069']
    secs=[];prev=None
    for r in P[rg]:
        t=r[0];A=aboms(t)
        if not A: prev=None;continue
        C['s']+=1;u,k=min(A,key=lambda q:math.dist(q[0][1:3],r[1:3]));n=math.dist(u[1:3],r[1:3])
        near=n<=2.0;C['near s']+=near
        if near:
            fr=ang(u,r[1:3])<=math.pi/2;C['near '+('victim=rogue' if u[4]==rg else 'other victim')]+=1
            cl=cleaves(U,P,rg,t);T=tgt(t);tu=at(U[T],t) if T else None
            tt='none' if not tu else 'this abom' if T==k else 'other abom' if tu[6]=='37069' else 'ghoul/wd';C['near target '+tt]+=1
            if tu and T!=k:
                # 盗贼不在正面、目标若够不着：能选哪些点
                for lim,ex in((0,0),(2.5,0),(3,0),(3,4.0)):
                    if tu[6]=='37069':
                        cc=[(c[1]+4.5*math.cos(c[3]+a*math.pi),c[2]+4.5*math.sin(c[3]+a*math.pi)) for c in cl if c[0]==T for a in(.75,1,1.25)]
                    else: cc=[(tu[1]+q*math.cos(i*math.pi/6),tu[2]+q*math.sin(i*math.pi/6)) for q in [CR[tu[6]]+1.5]+([ex] if ex else []) for i in range(12)]
                    ok=[p for p in cc if not infr(cl,*p) and not any(math.dist(p,s[1:3])<lim for s in cl)]
                    C[f'near nonself lim{lim} ex{ex} has spot']+=bool(ok);C[f'near nonself lim{lim} ex{ex} nspots']+=len(ok)
                C['near nonself secs']+=1;C['near nonself tgt in front']+=infr(cl,*tu[1:3])
            if tt=='this abom':
                ok=[1 for c in cl if c[0]==k for a in(.75,1,1.25) for p in[(c[1]+4.5*math.cos(c[3]+a*math.pi),c[2]+4.5*math.sin(c[3]+a*math.pi))] if not infr(cl,*p) and not any(math.dist(p,s[1:3])<3 for s in cl)]
                C['near self has back at lim3']+=bool(ok)
        if near and not(prev and prev[1]): X.append([t,k,1,r[1:3],u[1:3]])
        elif near: X[-1][2]+=1
        prev=(t,near)
    # 起因
    for t,k,n,Rp,Up in X:
        r0=at(P[rg],t-1000,600) or at(P[rg],t-2000,600);u0=at(U[k],t-1000,600) or at(U[k],t-2000,600)
        rm=math.dist(r0[1:3],Rp) if r0 else 0;um=math.dist(u0[1:3],Up) if u0 else 99
        l=[m for m in mv if t-4500<=m[0]<=t+400 and m[1] not in('waits','set facing','check melee flank')]
        w=l[-1][1] if l else 'no log'
        c='abom came' if rm<1 and um>=1 else 'both moved' if rm>=1 and um>=1 else 'rogue came' if rm>=1 else '?'
        C['ep '+c]+=1;C['ep s '+c]+=n;C[f'why {w}']+=1;C[f'why s {w}']+=n;C[f'x {c} / {w} s']+=n
    # 每次绕背决策重选
    for m in mv:
        if m[1] not in('mb-back','mb-out','mb-round','mb-through'): continue
        t=m[0];R=at(P[rg],t);T=tgt(t)
        if not R or not T: C['dec skipped']+=1;continue
        cl=cleaves(U,P,rg,t);tu=at(U[T],t)
        if not cl or not tu: C['dec skipped']+=1;continue
        inF=infr(cl,*R[1:3]);kk='out' if inF else 'back';C['dec '+m[1]]+=1
        o=spots(cl,T,tu,R[1:3],inF,0)
        if o:
            q=o[0];dd=min(math.dist(q[1:3],s[1:3]) for s in cl);C['dec old pick']+=1;C['dec old pick <2 of stance']+=dd<2;C['dec old pick 2-2.5']+=2<=dd<2.5;C['dec old pick 2.5-3']+=2.5<=dd<3;C['dec old kind '+q[3]]+=1
            for lim,ex in((2.5,0),(3,0),(3,4.0)):
                nw=spots(cl,T,tu,R[1:3],inF,lim,ex);C[f'dec lim{lim} ex{ex} '+('none' if not nw else nw[0][3])]+=1
                if nw and dd<lim: C[f'dec lim{lim} ex{ex} extra yd']+=nw[0][0]-q[0]
    # 所有时刻：目标背后点因 3 码被排掉
    for r in P[rg]:
        t=r[0];cl=cleaves(U,P,rg,t)
        for c in cl:
            for a in(.75,1,1.25):
                p=(c[1]+4.5*math.cos(c[3]+a*math.pi),c[2]+4.5*math.sin(c[3]+a*math.pi))
                if infr(cl,*p): continue
                C['back ok']+=1;C['back lost lim2.5']+=any(math.dist(p,s[1:3])<2.5 for s in cl);C['back lost lim3']+=any(math.dist(p,s[1:3])<3 for s in cl)
    # 喷吐命中时距离
    for t,k in spray:
        R=at(P[rg],t,1100);u=at(U[k],t,1100)
        if R and u: x=math.dist(R[1:],(u[1],u[2],u[7]));C['spray '+('<=2' if x<=2 else '2-2.5' if x<=2.5 else '2.5-3' if x<=3 else '>3')+(' front' if ang(u,R[1:3])<math.pi/15 else ' back')]+=1
    return C
if __name__=='__main__':
    T=collections.Counter();n=0
    with ProcessPoolExecutor(8) as e:
        for c in e.map(job,sys.argv[1:]): n+=1;T+=c
    print(n);[print(f'{v/n:8.2f}',k) for k,v in sorted(T.items())]
