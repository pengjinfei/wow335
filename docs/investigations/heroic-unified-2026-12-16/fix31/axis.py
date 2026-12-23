# 读条期间施法者朝向是否变化；落地命中/未命中者相对最后采样朝向的角度
import sys,gzip,re,collections,math
from concurrent.futures import ProcessPoolExecutor
def ang(a,b): return math.degrees(abs((a-b+math.pi)%(2*math.pi)-math.pi))
def job(d):
    U=collections.defaultdict(list);P=collections.defaultdict(list);H=collections.defaultdict(list)
    try:
      if 'heroic-hos' not in open(d+'/request.json').read(): return None
      for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])
        if c[1]=='state' and c[7].startswith('pos:'): P[c[2]].append((t,)+tuple(map(float,c[7][4:].split(',')))[:2])
        elif c[5]=='27963' and c[7].startswith('unit:'):
            m=re.match(r'unit:pos=(\S+) o=(\S+)',c[7]);x,y,_=map(float,m[1].split(','))
            U[c[2]].append((t,x,y,float(m[2]),'casting=59152' in c[7],c[3]))
        elif c[1]=='damage' and c[4]=='59152': H[c[2]].append((t,c[3]))
    except Exception: pass
    turn=[];hit=[];miss=[];mv=[]
    for u,L in U.items():
        for a,b in zip(L,L[1:]):
            if a[4] and b[4] and b[0]-a[0]<1500: turn.append(ang(a[3],b[3]));mv.append(math.dist(a[1:3],b[1:3]))
        last=0
        for t,_ in H[u]:
            if t-last<1500: continue
            last=t
            s=[a for a in L if t-1600<=a[0]<=t and a[4]]
            if not s: continue
            s=s[-1];hs={v for tt,v in H[u] if t<=tt<t+600}
            for v,pl in P.items():
                p=[q for q in pl if t-1000<=q[0]<=t+400]
                if not p: continue
                p=min(p,key=lambda q:abs(q[0]-t));ds=math.dist(p[1:3],s[1:3])
                if ds>32 or ds<3: continue
                (hit if v in hs else miss).append(ang(math.atan2(p[2]-s[2],p[1]-s[1]),s[3]))
    return turn,hit,miss,mv
if __name__=='__main__':
    ds=[l.strip() for l in open(sys.argv[1])]
    T,H,M,V=[],[],[],[]
    with ProcessPoolExecutor(5) as ex:
        for r in ex.map(job,ds):
            if r: T+=r[0];H+=r[1];M+=r[2];V+=r[3]
    def q(a): a=sorted(a);return len(a),[round(a[min(len(a)-1,int(len(a)*x))],1) for x in(.05,.25,.5,.75,.9,.95,.99)] if a else None
    print('turn/s in cast',q(T),'>5deg',sum(x>5 for x in T));print('caster move in cast',q(V));print('hit angle',q(H),'>30',sum(x>30 for x in H));print('miss angle',q(M),'<24',sum(x<24 for x in M))
