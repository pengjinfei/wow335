# 矿坑泰兰努斯：每场每人踩 Icy Blast 地面(有伤害)的次数、最长连续、期间走了多远；对比第 100+ 轮
import gzip,glob,re,sys,collections,math
from multiprocessing import Pool
K={'48666':'贼','49238':'萨','60043':'萨','42833':'法','53007':'牧','48066':'牧','48827':'坦','48952':'坦'}
def one(r):
    if 'heroic-pos' not in open(r+'/request.json').read(): return None
    cl={};H=collections.defaultdict(list);P=collections.defaultdict(dict)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        if c[1]=='spell' and c[4] in K and len(c[2])==4: cl[c[2]]=K[c[4]]
        elif c[1]=='damage' and c[5]=='36661' and c[4] not in('0',) and c[6].isdigit() and len(c[3])==4: H[(c[3],c[4])].append((int(c[0]),int(c[6])))
        elif c[7].startswith('pos:'): P[c[2]][int(c[0])//1000]=tuple(map(float,c[7][4:].split(',')[:2]))
    out=[]
    for (g,s),q in H.items():
        run=[q[0]]
        for a in q[1:]+[(9e12,0)]:
            if a[0]-run[-1][0]<=1600: run.append(a)
            else:
                if len(run)>=4:
                    p=[P[g].get(int(x[0]//1000)) for x in run]; p=[x for x in p if x]; out.append((cl.get(g),s,len(run),sum(x[1] for x in run),round(sum(math.dist(a,b) for a,b in zip(p,p[1:])),1)))
                run=[a]
    return r[-16:],out
if __name__=='__main__':
    D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
    rs=[r for g in('hfull9*','hfull10*','hpass10*') for r in sorted(glob.glob(D+g+'/realm*')) if glob.glob(r+'/events.tsv.gz')]
    with Pool(8) as p: Z=[z for z in p.map(one,rs) if z]
    print(len(Z),'场矿坑; 连续>=4 跳:'); C=collections.Counter()
    for r,o in Z:
        for x in o: C[x[0]]+=1
        if o: print(r,o)
    print(C)
