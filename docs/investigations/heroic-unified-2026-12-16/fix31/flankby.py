# 盗贼挨多怪顺劈按副本、按轮次汇总。用法 python3 flankby.py <批次通配> <批次通配> ...（每个参数一组）
import sys,glob,os,re,collections
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import flank
def one(a):
    g,r=a; d=re.search(r'heroic-(\w+?)5?-run',open(r+'/request.json').read())[1]
    return g,d,[z for z in flank.one(r) if z[0]>1]
if __name__=='__main__':
    J=[(g,r) for g in sys.argv[1:] for p in g.split(',') for r in glob.glob(p+'/realm*') if os.path.exists(r+'/events.tsv.gz')]
    with Pool(6) as p: R=p.map(one,J,2)
    C=collections.defaultdict(collections.Counter)
    for g,d,z in R: C[d][g]+=len(z)
    for d,c in sorted(C.items(),key=lambda x:-sum(x[1].values())): print(d,[c[g] for g in sys.argv[1:]])
    print('合计',[sum(c[g] for c in C.values()) for g in sys.argv[1:]],'场',[sum(1 for x in R if x[0]==g) for g in sys.argv[1:]])
