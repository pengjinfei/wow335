# 每次单体/群体伤害施法出手时：mine+est >= L*tank 就停。统计停掉的施法比例、伤害占比，以及抢怪前 3 秒内有被停的施法的抢怪比例
import glob,gzip,re,sys,collections,bisect,pickle
from multiprocessing import Pool
L=[(1.1,1.3),(1.0,1.2),(1.0,1.0),(.9,1.0)]
def load(r):
    T=collections.Counter();U=collections.defaultdict(list);C=collections.defaultdict(list);D=[];pos=collections.defaultdict(list);avg=collections.defaultdict(list);cl={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            k={'48666':'贼','49238':'萨','42833':'法','53007':'牧'}.get(c[4])
            if k: cl[c[2]]=k
            m=re.search(r'cast_ms=(\d+)',c[7])
            if len(c[3])!=4 and c[3]!='0': C[(c[2],c[3])].append((t,c[4],int(m[1])/1000 if m else 0))
        elif c[1]=='damage' and len(c[2])==4 and len(c[3])!=4 and c[6].isdigit(): D.append((t,c[2],c[3],c[4],int(c[6]))); avg[(c[2],c[4])].append(int(c[6]))
        elif c[7].startswith('pos:') and len(c[2])==4:
            try: pos[c[2]].append((t,)+tuple(map(float,c[7][4:].split(',')[:2])))
            except ValueError: pass
        elif c[7].startswith('unit:') and 'combat=true' in c[7]:
            m=re.search(r't1=(\d+):(\d+)(?: t2=(\d+):(\d+))?',c[7]); q=re.match(r'unit:pos=([-\d.]+),([-\d.]+)',c[7]); h=re.search(r'hp=(\d+)/(\d+)',c[7])
            if m: U[c[2]].append((t,c[3],{m[1]:int(m[2]),m[3]:int(m[4] or 0)},(float(q[1]),float(q[2])),int(h[1]),int(h[2])))
    return T,U,C,D,pos,avg,cl
def one(r):
    T,U,C,D,pos,avg,cl=load(r)
    if not T: return None
    tk=T.most_common(1)[0][0]; av={k:sum(v)/len(v) for k,v in avg.items()}; o=collections.Counter()
    held=collections.defaultdict(list)
    for (b,g),q in C.items():
        if b==tk or b not in cl or cl[b]=='牧' or g not in U: continue
        ut=[u[0] for u in U[g]]; pt=[p[0] for p in pos[b]]
        for t,s,ct in q:
            d=av.get((b,s),0)
            if d<300: continue
            st=t-ct; i=bisect.bisect_right(ut,st)-1
            o['施法',cl[b]]+=1; o['伤',cl[b]]+=d
            if i<0 or st-ut[i]>1.5: continue
            _,v,th,p,hp,hm=U[g][i]
            if hp<17000: continue
            j=bisect.bisect_right(pt,st)-1; near=j>=0 and ((pos[b][j][1]-p[0])**2+(pos[b][j][2]-p[1])**2)**.5<8
            x=th.get(tk,0);y=th.get(b,0)
            for k,(ln,lf) in enumerate(L):
                h=(v==tk and y+d>=(ln if near else lf)*x) or (v==b and x*2>y)
                if h: o['停%d'%k,cl[b]]+=1; o['停伤%d'%k,cl[b]]+=d; held[k,b,g].append(t)
    for g,q in U.items():
        for a,z in zip(q,q[1:]):
            if a[1]==tk and len(z[1])==4 and z[1]!=tk and z[1] in cl and cl[z[1]]!='牧' and z[5]>=40000 and z[2].get(z[1],0)==max(z[2].values()) and z[2].get(tk,0)>=1000:
                o['抢']+=1
                for k in range(len(L)): o['挡%d'%k]+=any(z[0]-4<=t<=z[0] for t in held[k,z[1],g])
    return o
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(g+'/realm*'))]
    with Pool(5) as p: Z=sum((o for o in p.map(one,rs) if o),collections.Counter())
    print(len(rs),'场 抢',Z['抢'])
    for k,x in enumerate(L): print(x,'挡 %d'%Z['挡%d'%k],' '.join('%s 停施法 %.1f%% 伤 %.1f%%'%(c,100*Z['停%d'%k,c]/Z['施法',c],100*Z['停伤%d'%k,c]/Z['伤',c]) for c in '贼萨法'))
