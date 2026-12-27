# 盗贼抢怪前 2 秒他打在这只怪身上的伤害：武器技能/毒药/流血/普攻 各多少；最后一次武器技能离抢怪多久
import sys,glob,gzip,collections
F='/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/docs/investigations/heroic-unified-2026-12-16/fix31'; sys.path.insert(0,F)
import over
from multiprocessing import Pool
AB={'48665','48664','48666','57993','48638','51723','48668','48657'}
def one(r):
    Z=[o for o in (over.one(r) or []) if o[3]=='贼' and o[5]>=1]
    if not Z: return []
    B=collections.defaultdict(list)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)>6 and c[1]=='damage' and len(c[2])==4 and c[6].isdigit(): B[c[2]].append((int(c[0])/1000,c[3],c[4],int(c[6])))
    rog=max(B,key=lambda k:sum(s=='48665' for _,_,s,_ in B[k])); out=[]
    for o in Z:
        t=o[9]
        # 怪的编号没有存，取他 2 秒内打得最多的目标
        q=[x for x in B[rog] if t-2.5<=x[0]<=t+.6]; 
        if not q: out.append((o[0],o[1],o[4],o[5],{},None)); continue
        g=collections.Counter()
        for x in q: g[x[1]]+=x[3]
        g=g.most_common(1)[0][0]; k=collections.Counter(); last=None
        for x in q:
            if x[1]!=g: continue
            k['技' if x[2] in AB else '普' if x[2]=='0' else '毒/流血']+=x[3]
            if x[2] in AB: last=round(t-x[0],1)
        out.append((o[0],o[1],o[4],o[5],dict(k),last))
    return out
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(g+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with Pool(5) as p: Z=[o for q in p.map(one,rs) for o in q]
    print(len(rs),'场 盗贼抢',len(Z),'前 2.5 秒有武器技能',sum(o[5] is not None for o in Z)); s=collections.Counter()
    for o in Z: s.update(o[4])
    print(s); print(collections.Counter(min(o[2]//5*5,30) for o in Z if o[5] is not None))
