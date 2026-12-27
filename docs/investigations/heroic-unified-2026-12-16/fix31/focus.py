# 每 3 秒一格、至少 2 只怪在打坦克：输出集火的那只(非坦伤害最多)是不是坦克单体技能的目标；坦克当时在打的那只，谁仇恨余量更小
import glob,gzip,sys,re,collections
from multiprocessing import Pool
C=collections.Counter; ST={'61411','53408','48806','0','31804','42463'}
def one(r):
    T=C();F=collections.defaultdict(C);K=collections.defaultdict(C);H=collections.defaultdict(dict);W=collections.defaultdict(C)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//3000
        if c[1]=='spell' and len(c[2])==4 and c[4] in('48827','48952','53595'): T[c[2]]+=1
        elif c[1]=='damage' and len(c[2])==4 and len(c[3])!=4 and c[6].isdigit():
            W[(s,c[2])][c[3]]+=int(c[6])
            if c[4] in ST: K[(s,c[2])][c[3]]+=1
        elif c[7].startswith('unit:') and 'combat=true' in c[7]: H[s][c[2]]=(c[3],{a:int(b) for a,b in re.findall(r't\d=(\d+):(\d+)',c[7])})
    if not T: return None
    tk=T.most_common(1)[0][0]; o=C()
    for s,U in H.items():
        on=[u for u,(v,_) in U.items() if v==tk]
        k=K.get((s,tk))
        if len(on)<2 or not k: continue
        d=C()
        for (a,w),x in W.items() if False else [((s,w),W[(s,w)]) for w in {w for (a,w) in W if a==s} if w!=tk]: d.update(x)
        if not d: continue
        f=d.most_common(1)[0][0]; mt=k.most_common(1)[0][0]
        if f not in on or mt not in on: continue
        o['格']+=1; o['同']+=f==mt
        rt=lambda u:max([x for w,x in U[u][1].items() if w!=tk] or [0])/max(U[u][1].get(tk,1),1)
        if f!=mt: o['不同']+=1; o['集火那只更危险']+=rt(f)>rt(mt); o['集火>70%']+=rt(f)>.7
    return o
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(D+g+'/realm*'))][::3]
    with Pool(8) as p: o=sum((z for z in p.map(one,rs) if z),C())
    print(len(rs),'场',dict(o),'同目标%',round(100*o['同']/o['格']))
