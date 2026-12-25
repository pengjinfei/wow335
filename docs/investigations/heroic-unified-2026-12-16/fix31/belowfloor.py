# 领队的寻路终点落在路点正下方的次数（floor-guard … path kept），按终点归类；附该场结果
import gzip,glob,re,sys,collections
from multiprocessing import Pool
P=re.compile(r'action=dungeon run advance path ends below floor dest=\(([^)]*)\) z ([\d.-]+) path z ([\d.-]+) -> (.*)')
def one(f):
    C=collections.Counter()
    for l in gzip.open(f,'rt',errors='replace'):
        if l.startswith('floor-guard'):
            m=P.search(l)
            if m: C[(m[1],m[2],m[4].strip())]+=1
    return '/'.join(f.split('/')[-3:-1]),C
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/Playerbots.txt.gz')]
    R=collections.defaultdict(list)
    with Pool(6) as p:
        for r,c in p.imap_unordered(one,fs,2):
            for k,v in c.items(): R[k].append((r,v))
    print(len(fs),'场')
    for k,v in sorted(R.items(),key=lambda x:-len(x[1])): print(k,len(v),'场',sum(x[1] for x in v),'次',sorted(v,key=lambda x:-x[1])[:3])
