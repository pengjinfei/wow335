# 因“十字怪”被压住的 AoE：按副本统计 cc protection 行数里目标名=当时十字怪名的
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
def j(r):
    m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read()); x=None;c=collections.Counter();gave=0
    for l in gzip.open(r+'Playerbots.txt.gz','rt',errors='replace'):
        if l.startswith('trash cc mark:') and '-> cross on' in l: x=re.search(r'cross on (.*?) \(',l)[1]
        elif x and l.startswith('cc protection:') and f'because {x} is' in l: c[re.search(r'holds (.*?) because',l)[1]]+=1
        elif l.startswith('trash cc sap:') and ' gave-up ' in l: gave+=1
    return m[1],c,gave
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'Playerbots.txt.gz')]
    A=collections.defaultdict(collections.Counter);n=collections.Counter();g=collections.Counter()
    with ProcessPoolExecutor(6) as p:
        for d,c,v in p.map(j,rs): A[d]+=c;n[d]+=1;g[d]+=v
    for d in sorted(A): print(d,n[d],'场 每场压住',round(sum(A[d].values())/n[d]),dict(A[d].most_common(4)),'放弃行',g[d])
