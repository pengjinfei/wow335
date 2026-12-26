# 第 105 轮对比：按新批次的副本配比，每场抢仇恨次数（over.py 口径）、非坦各职业伤害、打断/佯攻次数、停火（在战斗、自己目标血厚、连续 >=5 秒没出伤害也没移动）
import sys,glob,gzip,re,collections
from multiprocessing import Pool
sys.path.insert(0,sys.path[0])
import over
C=collections.Counter
CL={'48666':'贼','49238':'萨','42833':'法','53007':'牧','48827':'坦','53595':'坦'}
def one(r):
    dun=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]; o=C(场=1); cl={}; dmg=C(); cast=C(); last=0; act=collections.defaultdict(list); fight=collections.defaultdict(list); pos=collections.defaultdict(dict)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000; last=t; v=c[2]
        if len(v)!=4: continue
        if c[1]=='spell':
            if c[4] in CL: cl.setdefault(v,CL[c[4]])
            if c[4] in('1766','57994','2139'): cast['打断']+=1
            if c[4]=='48659': cast['佯攻']+=1
            act[v].append(t)
        elif c[1]=='damage' and len(c[3])!=4 and c[6].isdigit(): dmg[v]+=int(c[6]); act[v].append(t)
        elif c[7].startswith('resource:'): fight[v].append((t,'in_combat=true' in c[7] and 'alive=true' in c[7]))
    for v,d in dmg.items():
        if v in cl: o['伤'+cl[v]]+=d/1000
    o['分']=last/60; o.update(cast)
    for v,k in cl.items():
        if k in '坦牧': continue
        A=sorted(act[v]); i=0; run=0; since=None
        for t,f in fight[v]:
            while i<len(A) and A[i]<=t: since=A[i]; i+=1
            idle=f and since is not None and t-since>=5
            if idle and not run: o['停火段']+=1; o['停火段'+k]+=1
            if idle: o['停火秒']+=1
            run=idle
    for x in over.one(r) or []:
        if x[5]<1: o['点名']+=1; continue  # 仇恨不到坦克：脚本换目标，不是抢
        o['抢']+=1; o['抢'+x[3]]+=1; o['抢后掉半血']+=x[6]>=.5; o['抢致死']+=x[7]
    return dun,o
if __name__=='__main__':
    G={'新':sys.argv[1].split(','),'旧':(sys.argv[2] if len(sys.argv)>2 else 'lfull103[1-4],hfull103[5-9],lfull104[1-4],hfull104[5-9]').split(',')}; A={}
    for nm,gs in G.items():
        with Pool(5) as p: Z=p.map(one,[r for g in gs for r in sorted(glob.glob(g+'/realm*')) if glob.glob(r+'/events.tsv.gz')])
        A[nm]={d:sum((o for x,o in Z if x==d),C()) for d in {d for d,_ in Z}}
    W={d:o['场'] for d,o in A['新'].items()}; n=sum(W.values()); print(n,'场',W)
    for k in ['抢','抢萨','抢法','抢贼','抢牧','抢后掉半血','抢致死','点名','伤贼','伤萨','伤法','打断','佯攻','停火段','停火秒','停火段贼','停火段萨','停火段法','分']:
        v=[sum(A[m][d][k]/A[m][d]['场']*W[d] for d in W)/n for m in('旧','新')]; print(f'{k} {v[0]:.2f} → {v[1]:.2f}')
    print('抢/副本',' '.join(f"{d} {A['旧'][d]['抢']/A['旧'][d]['场']:.1f}→{A['新'][d]['抢']/A['新'][d]['场']:.1f}" for d in sorted(W)))
    print('用时',' '.join(f"{d} {A['旧'][d]['分']/A['旧'][d]['场']:.1f}→{A['新'][d]['分']/A['新'][d]['场']:.1f}" for d in sorted(W)))
