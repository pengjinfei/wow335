# 泰兰努斯：远程离中心过远且直路有冰时，按不同选路规则比“在冰里走的码数”。用法 way.py <批次>...
import glob,gzip,re,sys,math,collections
from concurrent.futures import ProcessPoolExecutor
CL=10.5;R=10.0
def ins(P,a,b):   # 线段在各冰片 9 码内的长度（重叠取并集，0.5 码步长）
    L=math.dist(a,b);n=max(1,int(L*2));return sum(any(math.dist(p,(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n))<R for p in P) for i in range(n))*L/n
def cr(P,f,t):
    if any(math.dist(p,t)<CL for p in P): return -1
    n=0
    for p in P:
        if math.dist(p,f)<10: continue
        s=(t[0]-f[0],t[1]-f[1]);k=max(0,min(1,((p[0]-f[0])*s[0]+(p[1]-f[1])*s[1])/max(s[0]**2+s[1]**2,.01)))
        n+=math.dist(p,(f[0]+k*s[0],f[1]+k*s[1]))<CL
    return n
def plan(P,b,c,reach):
    st=[];co=[];al=[]
    for r in(reach,reach-6,reach-12):
        for i in range(-12,13):
            a=math.atan2(b[1]-c[1],b[0]-c[0])+i*math.pi/12;t=(c[0]+r*math.cos(a),c[1]+r*math.sin(a));k=cr(P,b,t)
            if k<0: continue
            if k==0 and i==0 and r==reach: return None
            d=math.dist(b,t);st.append((k*100+d,k,d,(t,)));al.append((d+4*ins(P,b,t),d,(t,)))
    if st and min(st)[1]==0: return None
    for d in(8,14,20,26):
        for i in range(16):
            a=i*math.pi/8;q=(b[0]+d*math.cos(a),b[1]+d*math.sin(a));L=max(0,math.dist(q,c)-reach);g=math.atan2(q[1]-c[1],q[0]-c[0]);e=(q[0]-L*math.cos(g),q[1]-L*math.sin(g))
            k1,k2=cr(P,b,q),cr(P,q,e)
            if k1==0 and k2==0: co.append((d+L,d+L,(q,e)))
            if k1>=0 and k2>=0: al.append((d+L+4*(ins(P,b,q)+ins(P,q,e)),d+L,(q,e)))
    f=lambda w:(round(w[1],0),round(sum(ins(P,x,y) for x,y in zip((b,)+w[2],w[2])),1),[tuple(round(v) for v in x) for x in w[2]]) if w else None
    old=min(st)[2:] if st else None
    return f((0,)+old) if old else None, f(min(co)) if co else None, f(min(al)) if al else None
def j(r):
    try:
        if 'heroic-pos-run' not in open(r+'request.json').read(): return []
    except OSError: return []
    T=H=None;pos={};ice=collections.defaultdict(dict);o=[];last=-99;B=None;D=[]
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        t=int(f[0])/1000;s=f[7]
        if s.startswith('tank_state'): T=f[2]
        elif s.startswith('heal_actions'): H=f[2]
        elif s.startswith('aoe:') and f[4]=='69628':
            m=re.search(r'pos=([-\d.]+),([-\d.]+)',s);ice[int(t)][(float(m[1]),float(m[2]))]=1
        elif f[1]=='damage' and f[4]=='69628' and f[3]==H: D.append((t,int(f[6])))
        elif s.startswith('pos:') and s[4]!='=':
            pos[f[2]]=tuple(map(float,s[4:].split()[0].split(',')[:2]))
            if f[2]==H and T in pos:
                P=list(ice.get(int(t)-1,{}))
                if P and t-last>12 and math.dist(pos[H],pos[T])>37.5:
                    w=plan(P,pos[H],pos[T],34.5)
                    if w: last=t;o.append([r.split('/')[-3]+'/'+r.split('/')[-2],round(t),round(math.dist(pos[H],pos[T])),len(P),*w])
    for x in o: x.append(sum(d for t,d in D if x[1]<=t<x[1]+12))
    return o
if __name__=='__main__':
    rs=sorted({r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')})
    with ProcessPoolExecutor(8) as p: z=[x for q in p.map(j,rs) for x in q]
    print(len(z),'段 | 场 时刻 离坦克 冰片数 | 旧(总长,冰里码数,路线) 89轮干净拐点 按冰里码数选 | 实际12秒冰伤')
    for x in z: print(*x)
    g=lambda k:[(x[k] or x[4])[1] for x in z];h=lambda k:[(x[k] or x[4])[0] for x in z]
    for k,n in((4,'旧'),(5,'89轮'),(6,'按冰里码数')): print(n,'冰里总码数',round(sum(g(k))),'进冰段数',sum(v>0 for v in g(k)),'总路长',round(sum(h(k))))
