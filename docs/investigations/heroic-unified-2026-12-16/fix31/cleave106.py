# 怪在打坦克，但同一毫秒的法术同时打到坦克和盗贼（正面范围）：次数、伤害、盗贼当时离坦克/离怪、是否在怪正面、坦克 4 秒内是否挪过
import glob,gzip,re,sys,collections,math
from multiprocessing import Pool
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from sdbc import load
S=load(); C=collections.Counter
FR={24,54,104,6,22,15,16,53}
def one(r):
    dun=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]; T=C(); rg=C(); pos=collections.defaultdict(dict); U=collections.defaultdict(dict); D=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            if c[4]=='48666': rg[c[2]]+=1
        elif c[1]=='damage' and len(c[3])==4 and len(c[2])!=4 and c[4]!='0' and c[6].isdigit(): D.append((t,c[2],c[5],c[4],c[3],int(c[6])))
        elif c[7].startswith('pos:'):
            try: pos[c[2]][t//1000]=tuple(map(float,c[7][4:].split(',')[:2]))
            except ValueError: pass
        elif c[7].startswith('unit:pos'):
            m=re.match(r'unit:pos=([-\d.]+),([-\d.]+),\S+ o=([-\d.]+)',c[7])
            if m: U[c[2]][t//1000]=(float(m[1]),float(m[2]),float(m[3]),c[3])
    if not T or not rg: return []
    tk=T.most_common(1)[0][0]; rv=rg.most_common(1)[0][0]; both=collections.defaultdict(dict); out=[]
    for t,g,e,s,v,d in D: both[(t,g,e,s)][v]=d
    for (t,g,e,s),h in both.items():
        x9=S.get(int(s),{'name':'','tgt':()})
        if rv in h and h[rv]>1500 and ('leave' in x9['name'] or any(z in (24,54,104,129,130) for z in x9['tgt'])) and (U[g].get(t//1000) or (0,0,0,0))[3]==tk:
            k=t//1000; u=U[g].get(k) or U[g].get(k-1); p=pos[rv].get(k) or pos[rv].get(k-1); q=pos[tk].get(k) or pos[tk].get(k-1); q0=pos[tk].get(k-4)
            if not(u and p and q): continue
            a=abs((math.atan2(p[1]-u[1],p[0]-u[0])-u[2]+math.pi)%(2*math.pi)-math.pi)*57.3
            n=sum(1 for w in U.values() if (x:=w.get(k)) and x[3]==tk and math.dist(x[:2],q)<8)
            out.append((dun,e,s,h[rv],round(math.dist(p,q),1),round(a),q0 is not None and math.dist(q,q0)>3,n,r,k))
    return out
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(g+'/realm*')) if glob.glob(r+'/events.tsv.gz')]
    with Pool(5) as p: Z=[o for q in p.map(one,rs) for o in q]
    print(len(rs),'场',len(Z),'次',sum(o[3] for o in Z)//len(rs),'伤/场')
    for (e,s),n in C((o[1],o[2]) for o in Z).most_common(14):
        q=[o for o in Z if (o[1],o[2])==(e,s)]; print(e,s,S[int(s)]['name'],C(o[0] for o in q).most_common(1)[0][0],n,'均伤',sum(o[3] for o in q)//n)
    print('夹角',sorted(C(min(o[5]//30*30,150) for o in Z).items())); print('离坦',sorted(C(min(o[4]//2*2,12) for o in Z).items()))
    print('坦克 4 秒内挪 >3 码',sum(o[6] for o in Z)); print('围坦怪数',sorted(C(min(o[7],7) for o in Z).items()))
    b=collections.defaultdict(list)
    for o in Z: b[o[8]].append((o[9],o[3]))
    bad=[(sum(d for t2,d in q if t<=t2<=t+4),r[-16:],t) for r,q in b.items() for t,_ in q]; print('4 秒内累计最大',sorted(bad,reverse=True)[:8])
