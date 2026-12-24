# 坦克有战斗标记却在非战斗引擎、没有目标，同时有怪在打队员（普攻）：每段起止秒、队员挨打量
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try: m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read())
    except OSError: return []
    segs=[];st=None;hit=collections.Counter();n=0;last=0
    try:
        for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
            f=l.rstrip('\n').split('\t')
            if len(f)<8: continue
            t=int(f[0])/1000
            if f[1]=='state' and 'tank_state:' in f[7]:
                bad='engine=1 combat=true alive=true' in f[7] and 'victim=0 ' in f[7]
                if bad:
                    if st is None: st=t;hit.clear();tk=f[2]
                    last=t
                elif st is not None:
                    if last-st>=4: segs.append((round(st),round(last-st),dict(hit)))
                    st=None
            elif st is not None and f[1]=='damage' and f[4]=='0' and f[6].isdigit() and f[2]!=tk and f[3]!=tk and int(f[2])<1000: hit[f[2]+'->'+f[3]]+=int(f[6])
    except EOFError: pass
    return [(m[1],'/'.join(r.split('/')[-3:-1]))+s for s in segs if max(s[2].values(),default=0)>4000]
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/')]
    with ProcessPoolExecutor(6) as p: o=[x for z in p.map(j,rs) for x in z]
    print(len(rs),'场',len(o),'段')
    for x in sorted(o,key=lambda x:-max(x[4].values())): print(x)
