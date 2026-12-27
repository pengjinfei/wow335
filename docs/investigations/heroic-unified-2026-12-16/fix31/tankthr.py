# 坦克仇恨核对：正义之怒覆盖、每点伤害折合仇恨(坦/贼/萨/法)、坦克技能每分钟次数、战斗中每秒伤害、坦克和盗贼是否打同一只
import glob,gzip,sys,re,collections
from multiprocessing import Pool
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from sdbc import load
S=load(); C=collections.Counter
K={'48666':'贼','49238':'萨','60043':'萨','42833':'法','42859':'法','48827':'坦','48952':'坦','53595':'坦','48066':'牧'}
def one(r):
    cl={};cast=C();cb=C();dm=C();aura=C();thr=collections.defaultdict(dict);D=collections.defaultdict(C);swing=C();ids=C();tg=collections.defaultdict(C);boss=set();DB=C();CBs=set()
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])//1000
        if c[1]=='spell' and len(c[2])==4:
            if c[4] in K: cl[c[2]]=K[c[4]]
            cast[(c[2],c[4])]+=1
        elif c[1]=='damage' and len(c[2])==4 and len(c[3])!=4 and c[6].isdigit():
            d=int(c[6]); dm[c[2]]+=d; D[(c[2],c[3])][t]+=d; tg[(c[2],t//3)][c[3]]+=d; ids[(c[2],c[4])]+=d
        elif c[7].startswith('resource:') and 'in_combat=true' in c[7]: cb[c[2]]+=1
        elif c[7].startswith('unit:') and 'combat=true' in c[7]:
            for w,x in re.findall(r't\d=(\d+):(\d+)',c[7]): thr[(w,c[2])][t]=int(x)
        if 'aura' in c[7] and c[4]=='25780': aura[c[7][:9]]+=1
    tk=[g for g,k in cl.items() if k=='坦']; rg=[g for g,k in cl.items() if k=='贼']
    if not tk or not rg: return None
    tk=tk[0]; rg=rg[0]; R=collections.defaultdict(lambda:[0,0])
    for (w,u),q in thr.items():
        k=cl.get(w); 
        if not k: continue
        ts=sorted(q)
        for a in ts:
            b=a+5
            if b in q and q[b]>q[a]>0:
                d=sum(D[(w,u)][s] for s in range(a+1,b+1))
                if d>500: R[k][0]+=q[b]-q[a]; R[k][1]+=d
    same=n=0
    for (w,s),x in tg.items():
        if w==rg and sum(tg.get((tk,s),{}).values())>0:
            n+=1; f=x.most_common(1)[0][0]; y=tg[(tk,s)]; same+=y[f]/sum(y.values())
    return {k:tuple(v) for k,v in R.items()},{k:(dm[g],cb[g]) for g,k in cl.items()},C({i:v for (g,i),v in cast.items() if g==tk}),C({i:v for (g,i),v in ids.items() if g==tk}),cb[tk],aura,(same,n)
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(D+g+'/realm*'))]
    with Pool(8) as p: Z=[z for z in p.map(one,rs) if z]
    print(len(Z),'场'); cs=sum(z[4] for z in Z)
    for k in '坦贼萨法':
        a=sum(z[0].get(k,(0,0))[0] for z in Z); b=sum(z[0].get(k,(0,0))[1] for z in Z); d=sum(z[1].get(k,(0,0))[0] for z in Z); s=sum(z[1].get(k,(0,0))[1] for z in Z)
        print(k,'仇恨/伤害',round(a/max(b,1),2),'战斗中每秒伤害',d//max(s,1))
    print('正义之怒光环事件',sum((z[5] for z in Z),C()))
    print('坦克打的里面，盗贼那只占',round(100*sum(z[6][0] for z in Z)/sum(z[6][1] for z in Z)),'%')
    N=lambda i:S.get(int(i),{'name':'普攻'})['name'] if i!='0' else '普攻'
    print('坦克每分钟施放',[(N(i),i,round(v*60/cs,1)) for i,v in sum((z[2] for z in Z),C()).most_common(26)])
    t=sum((z[3] for z in Z),C()); print('坦克伤害构成%',[(N(i),i,round(100*v/sum(t.values()),1)) for i,v in t.most_common(14)])
