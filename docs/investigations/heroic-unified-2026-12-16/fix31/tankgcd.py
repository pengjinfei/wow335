# 只数坦克 5 码内有怪在打他的秒：各技能每分钟次数、公共冷却占用、空档分布；被抢(比>=1)前 8 秒坦克对那只怪和别的怪各放了什么
import glob,gzip,sys,re,collections,math
from multiprocessing import Pool
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import over
from sdbc import load
S=load(); C=collections.Counter
G={'53595':'正义之锤','61411':'正义盾击','48819':'奉献','53408':'审判','20271':'审判','53407':'审判','48952':'神圣之盾','48827':'复仇者之盾','48806':'愤怒之锤','48817':'神圣愤怒','4987':'清洁术','10308':'制裁之锤','48785':'圣光闪现','48782':'圣光术','48801':'驱邪术','53601':'圣洁护盾','42463':None}
def one(r):
    T=C();cs=[];P={};U=collections.defaultdict(dict);cb=set();D=[];mana={}
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in('48827','48952','53595'): T[c[2]]+=1
            cs.append((t,c[2],c[4],c[3]))
        elif c[7].startswith('pos:'): P.setdefault(c[2],{})[t//1000]=tuple(map(float,c[7][4:].split(',')[:2]))
        elif c[7].startswith('unit:pos') and 'combat=true' in c[7]:
            m=re.match(r'unit:pos=([-\d.]+),([-\d.]+)',c[7]); U[t//1000][c[2]]=(float(m[1]),float(m[2]),c[3],c[5])
        elif c[1]=='damage' and len(c[2])==4 and len(c[3])!=4 and c[6].isdigit(): D.append((t,c[2],c[3],c[4],int(c[6]),c[5]))
        elif c[7].startswith('resource:'):
            m=re.search(r'power=(\d+)/(\d+)',c[7]) or re.search(r'mana=(\d+)/(\d+)',c[7])
            if m and int(m[2]): mana.setdefault(c[2],{})[t//1000]=int(m[1])/int(m[2])
    if not T: return None
    tk=T.most_common(1)[0][0]; near={s for s,u in U.items() if (p:=P[tk].get(s)) and any(v==tk and math.dist(p,(x,y))<6 for x,y,v,_ in u.values())}
    k=C(); g=[]
    for t,w,s,x in cs:
        if w==tk and t//1000 in near and G.get(s): k[G[s]]+=1; g.append(t)
    g=sorted(set(g)); gp=[]
    for a,b in zip(g,g[1:]):
        if all(s in near for s in range(a//1000,b//1000+1)): gp.append((b-a)/1000)
    lo=[mana[tk][s] for s in near if s in mana.get(tk,{})]
    E={u:y[3] for q in U.values() for u,y in q.items()}; V={(u,s+j):y[2] for s,q in U.items() for u,y in q.items() for j in(0,)}
    st=[]
    for z in over.one(r) or []:
        if z[5]<1: continue
        t1=z[9]*1000; best=C(d[2] for d in D if E.get(d[2])==z[1] and t1-8000<=d[0]<=t1+500 and d[1]!=tk and V.get((d[2],z[9]),tk)!=tk)
        if not best: continue
        q=best.most_common(1)[0][0]; a=sum(d[4] for d in D if d[1]==tk and t1-8000<=d[0]<=t1 and d[2]==q); b=sum(d[4] for d in D if d[1]==tk and t1-8000<=d[0]<=t1); o=sum(d[4] for d in D if d[1]!=tk and t1-8000<=d[0]<=t1 and d[2]==q)
        kk=C(G[s] for t,w,s,x in cs if w==tk and t1-8000<=t<=t1 and G.get(s)); n=len(U.get(z[9],{})); near8=sum(1 for s in range(z[9]-8,z[9]) if s in near)
        ag=min((s for s in U if q in U[s]),default=0); on=[s for s in range(ag,z[9]) if any(d[1]==tk and d[2]==q and d[0]//1000==s for d in D)]; st.append((z[0],z[1],z[3],n,a,b,o,sum(kk.values()),near8,dict(kk),z[9]-ag,len(on)))
    return len(near),k,gp,st,lo
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(D+g+'/realm*'))]
    with Pool(8) as p: Z=[z for z in p.map(one,rs) if z]
    n=sum(z[0] for z in Z); k=sum((z[1] for z in Z),C()); print(len(Z),'场 贴身秒/场',n//len(Z)); print('每分钟',{a:round(b*60/n,1) for a,b in k.most_common()},'合计',round(sum(k.values())*60/n,1),'(公共冷却上限 40)')
    g=[x for z in Z for x in z[2]]; tot=sum(g); print('相邻施放间隔 秒占比',{f'<={h}':round(100*sum(x for x in g if x<=h)/tot) for h in(1.7,2.5,3.5,5)},'%  >3.5s 段',sum(x>3.5 for x in g)//len(Z),'/场')
    lo=sorted(x for z in Z for x in z[4]); print('法力',len(lo) and [round(lo[int(len(lo)*q)],2) for q in(.05,.25,.5)])
    st=[x for z in Z for x in z[3]]; m=lambda i:sorted(x[i] for x in st)[len(st)//2]
    print('被抢',len(st),'前8秒中位: 坦克打它',m(4),'坦克总伤',m(5),'队友打它',m(6),'坦克施放数',m(7),'贴身秒',m(8),'在场怪',m(3)); print('坦克对它 0 伤害',sum(x[4]==0 for x in st),'坦克施放<=3 次',sum(x[7]<=3 for x in st),'坦克伤害不到一半在它身上',sum(x[4]*2<x[5] for x in st))
    print('怪开打到被抢 秒',sorted(x[10] for x in st)); print('职业',C(x[2] for x in st))
    for k in '贼萨法':
        q=[x for x in st if x[2]==k]; f=lambda i:sorted(x[i] for x in q)[len(q)//2]; print(k,len(q),'中位 坦克打它',f(4),'坦克总',f(5),'队友合计打它',f(6),'施放',f(7),'在场怪',f(3),'开打秒',f(10),'其中坦克一半以上伤害在别的怪',sum(x[4]*2<x[5] for x in q))
    for x in st[::5]: print(x)
