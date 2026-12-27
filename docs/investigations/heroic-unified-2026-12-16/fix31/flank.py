# 每次盗贼吃顺劈/锥形(怪在打坦克)：当时离坦克贴身的怪里，他处在几只的正面；目标周围(背后/侧后)有没有正面数为 0 的点；没有的话最少几只
import glob,gzip,sys,re,collections,math,os
from multiprocessing import Pool
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from sdbc import load
S=load(); C=collections.Counter
def one(r):
    T=C();R=C();P=collections.defaultdict(dict);U=collections.defaultdict(dict);D=[];A={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0]);s=t//1000
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            if c[4]=='48666': R[c[2]]+=1
        elif c[1]=='damage' and len(c[3])==4 and len(c[2])!=4 and c[6].isdigit(): D.append((t,c[2],c[3],c[4],int(c[6]),c[5]))
        elif c[1]=='damage' and len(c[2])==4 and len(c[3])!=4: A.setdefault((c[2],s),c[3])
        elif c[7].startswith('pos:'): P[c[2]][s]=tuple(map(float,c[7][4:].split(',')[:2]))
        elif c[7].startswith('unit:pos') and 'combat=true' in c[7]:
            m=re.match(r'unit:pos=([-\d.]+),([-\d.]+),\S+ o=([-\d.]+)',c[7])
            if m: U[s][c[2]]=(float(m[1]),float(m[2]),float(m[3]),c[3],c[5])
    if not T or not R: return []
    tk=T.most_common(1)[0][0]; rg=R.most_common(1)[0][0]; out=[]
    for t,g,v,sp,d,e in D:
        if v!=rg or d<1500: continue
        x=S.get(int(sp),{'name':'','tgt':()})
        if not('leave' in x['name'] or any(z in(24,54,104,129,130) for z in x['tgt'])): continue
        s=t//1000; q=U.get(s) or {}
        if g not in q or q[g][3]!=tk: continue
        p=P[rg].get(s) or P[rg].get(s-1); k=P[tk].get(s) or P[tk].get(s-1); tg=A.get((rg,s)) or A.get((rg,s-1)) or A.get((rg,s-2))
        if not p or not k: continue
        F=[u for u in q.values() if u[3]==tk and math.dist(u[:2],k)<8]
        fr=lambda z:sum(abs((math.atan2(z[1]-u[1],z[0]-u[0])-u[2]+math.pi)%(2*math.pi)-math.pi)<math.pi/2 for u in F)
        best=None
        if tg in q:
            u=q[tg]; best=min(fr((u[0]+rr*math.cos(u[2]+a*math.pi),u[1]+rr*math.sin(u[2]+a*math.pi))) for rr in(3.5,) for a in(.6,-.6,1.0))
            all_=min(fr((u[0]+rr*math.cos(u[2]+a*math.pi/12),u[1]+rr*math.sin(u[2]+a*math.pi/12))) for rr in(2.5,3.5,4.5) for a in range(24))
        else: all_=None
        kp=P[tk].get(s-3); out.append((len(F),fr(p),best,all_,kp is not None and math.dist(kp,k)>3,d,r[-16:],s,e,sp))
    return out
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(D+g+'/realm*')) if os.path.exists(r+'/events.tsv.gz')]
    with Pool(6) as p: Z=[x for q in p.map(one,rs) for x in q]
    M=[z for z in Z if z[0]>1]; print(len(rs),'场',len(Z),'次; 多怪',len(M),'坦克 3 秒内挪过',sum(z[4] for z in M))
    print('多怪时 盗贼在几只正面',sorted(C(z[1] for z in M).items())); print('现有三个候选点最少正面数',sorted(C(z[2] for z in M if z[2] is not None).items()),'目标周围任意点',sorted(C(z[3] for z in M if z[3] is not None).items()),'目标未知',sum(z[2] is None for z in M))
    print('单怪 在正面',C(z[1] for z in Z if z[0]==1)); print([z for z in Z if z[6]=='lfull1042/realm7' and 295<z[7]<304])
