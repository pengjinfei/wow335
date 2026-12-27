# 坦克近战内同时有 >=2 只在手、且都没到“快丢”的怪；接下来 5 秒内有一只真被非坦克抢走（仇恨>=坦克）时，各规则是否已把它排第一
# 规则：最低仇恨(现行) / 比例 / 余量 / 余量减去集火人数*K
import glob,gzip,sys,re,collections,math,os
from multiprocessing import Pool
C=collections.Counter
CL={'48666':'贼','49238':'萨','60043':'萨','42833':'法','42859':'法','53007':'牧','48066':'牧'}
def one(r):
    T=C();cl={};P=collections.defaultdict(dict);U=collections.defaultdict(dict);W=collections.defaultdict(C)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            if c[4] in CL: cl[c[2]]=CL[c[4]]
        elif c[1]=='damage' and len(c[2])==4 and len(c[3])!=4 and c[6].isdigit(): W[(s,c[3])][c[2]]+=int(c[6])
        elif c[7].startswith('pos:'): P[c[2]][s]=tuple(map(float,c[7][4:].split(',')[:2]))
        elif c[7].startswith('unit:pos') and 'combat=true' in c[7]:
            m=re.match(r'unit:pos=([-\d.]+),([-\d.]+)',c[7]); U[s][c[2]]=(float(m[1]),float(m[2]),c[3],[(a,int(b)) for a,b in re.findall(r't\d=(\d+):(\d+)',c[7])],int((re.search(r'hp=(\d+)',c[7]) or [0,1])[1]))
    if not T: return None
    tk=T.most_common(1)[0][0]; o=C(); lost={}; L={}
    for s in sorted(U):
        for u,(x,y,v,th,hp) in U[s].items():
            p=U.get(s-1,{}).get(u)
            if p and p[2]==tk and len(v)==4 and v!=tk and dict(th).get(v,0)>=max(dict(th).get(tk,0),1): lost.setdefault(u,[]).append((s,v))
    for s,q in sorted(U.items()):
        p=P[tk].get(s) or P[tk].get(s-1)
        if not p: continue
        A={}
        for u,(x,y,v,th,hp) in q.items():
            if v!=tk or hp<=0 or math.dist(p,(x,y))>7: continue
            d=dict(th); own=d.get(tk,0); ot=[(b,w) for w,b in d.items() if w!=tk]; b,w=max(ot) if ot else (0,None)
            pw=P.get(w,{}).get(s) if w else None; near=pw and math.dist(pw,(x,y))<7; mg=1.0 if near else 1.15
            if b>own*mg and own>0: A=None; break   # 已有“快丢”级，现行就会先管
            n=len({a for j in(0,1,2) for a in W.get((s-j,u),()) if a!=tk}); A[u]=(own,b,mg,n)
        if not A or len(A)<2: continue
        o['格']+=1; hit={u for u in A for t,v in lost.get(u,()) if s<t<=s+5}
        k={'最低仇恨':lambda a:a[0],'比例':lambda a:-(a[1]/a[2]/max(a[0],1)),'比例+兜底1000':lambda a:-((a[1]/a[2]+1000)/max(a[0],1)),'比例+兜底2000':lambda a:-((a[1]/a[2]+2000)/max(a[0],1)),'比例+兜底4000':lambda a:-((a[1]/a[2]+4000)/max(a[0],1)),'余量':lambda a:a[0]*a[2]-a[1],'余量-2000人':lambda a:a[0]*a[2]-a[1]-2000*a[3],'余量-4000人':lambda a:a[0]*a[2]-a[1]-4000*a[3]}
        pk={nm:min(A,key=lambda u:(f(A[u]),u)) for nm,f in k.items()}
        for nm,u in pk.items():
            if L.get(nm,(0,0))[0]==s-1 and L[nm][1] in A and L[nm][1]!=u: o['跳:'+nm]+=1
            L[nm]=(s,u)
            o['换:'+nm]+=u!=pk['最低仇恨']; o['选中仇恨<2000:'+nm]+=A[u][0]<2000
        if len(hit)!=1: continue
        h=next(iter(hit)); w=[v for t,v in lost[h] if s<t<=s+5][0]; kk=cl.get(w,'?'); o['丢']+=1; o['丢'+kk]+=1
        for nm,u in pk.items(): o['中:'+nm]+=u==h; o['中'+kk+':'+nm]+=u==h
        o['怪数']+=len(A)
    return o
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(D+g+'/realm*')) if os.path.exists(r+'/events.tsv.gz')]
    with Pool(8) as p: o=sum((z for z in p.map(one,rs) if z),C())
    print(len(rs),'场 格',o['格'],'5秒内会丢的格',o['丢'],{k:o['丢'+k] for k in '贼萨法牧?'},'平均怪数',round(o['怪数']/max(o['丢'],1),1))
    for nm in ('最低仇恨','比例','比例+兜底1000','比例+兜底2000','比例+兜底4000','余量','余量-2000人','余量-4000人'):
        print(nm,'指对%',round(100*o['中:'+nm]/max(o['丢'],1)),{k:round(100*o['中'+k+':'+nm]/max(o['丢'+k],1)) for k in '贼萨法牧'},'每分钟换',round(60*o['跳:'+nm]/o['格'],1),'和现行不同%',round(100*o['换:'+nm]/o['格']),'选到仇恨<2000的怪%',round(100*o['选中仇恨<2000:'+nm]/o['格'],1))
