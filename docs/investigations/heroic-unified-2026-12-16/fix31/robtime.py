import sys,glob,collections
sys.path.insert(0,'/Users/nowcoder/IdeaProjects/github/wow335/.heroic-1216/docs/investigations/heroic-unified-2026-12-16/fix31')
import over
from multiprocessing import Pool
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
C=collections.Counter
if __name__=='__main__':
    A={}
    for g in ('108','109','111','113'):
        rs=[r for k in 'lh' for r in glob.glob(f'{D}{k}full{g}?/realm*') if glob.glob(r+'/events.tsv.gz')]
        with Pool(7) as p: Z=[o for q in p.map(over.one,rs) if q for o in q if o[5]>=1]
        A[g]=Z; print(g,len(rs),'场 抢',len(Z),'致死',sum(o[7] for o in Z),'掉半血',sum(o[6]>=.5 for o in Z),'首领',sum(o[2]>200000 for o in Z),'场次有抢',len({o[8] for o in Z}))
        print('  开打后秒',sorted(C(min(o[4]//5*5,30) for o in Z).items()),'贼',sorted(C(min(o[4]//5*5,30) for o in Z if o[3]=='贼').items()))
        print('  副本',C(o[0] for o in Z).most_common()); print('  怪',C(o[1] for o in Z).most_common(8))
    for o in []:
        if o[3]=='贼': print(o[0],o[1],o[4],o[5],o[6],o[8][len(D):],o[9])
