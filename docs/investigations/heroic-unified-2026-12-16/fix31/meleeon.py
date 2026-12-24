# 每场坦克以外的队员挨的怪物普攻（法术 0）和总伤害，按副本取中位。坦克=放奉献 48819 的人。参数=批次目录
import glob,gzip,re,sys,collections,statistics
from concurrent.futures import ProcessPoolExecutor
def j(r):
    m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read());d=[];pl=set();tank=set()
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        if f[1]=='damage' and f[6].isdigit(): d.append((f[2],f[3],f[4],int(f[6])))
        if f[1]=='spell' and f[4]=='48819': tank.add(f[2])
        if f[1]=='state' and f[7].startswith('unit:') and 'player' in f[7]: pl.add(f[2])
    t=max(tank,key=lambda x:sum(y[0]==x for y in d),default=None)
    pl=pl or {x[0] for x in d if x[2] in('48819','49233','48664','42859','48125')} or {t}
    base={str(i) for i in range(int(t)-10,int(t)+11)} if t else set()
    mem={x[0] for x in d if x[0] in base}-{t}
    return m[1],sum(x[3] for x in d if x[1] in mem and x[0] not in base and x[2]=='0')/1000,sum(x[3] for x in d if x[1] in mem and x[0] not in base)/1000,r
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    A=collections.defaultdict(list)
    with ProcessPoolExecutor(6) as p:
        for d,a,b,r in p.map(j,rs): A[d].append((a,b))
    for d,v in sorted(A.items()): print(f"{d:6}{len(v):3}场 非坦克挨普攻 中位{statistics.median(x[0] for x in v):.0f}k 最高{max(x[0] for x in v):.0f}k | 总伤害 中位{statistics.median(x[1] for x in v):.0f}k 最高{max(x[1] for x in v):.0f}k")
