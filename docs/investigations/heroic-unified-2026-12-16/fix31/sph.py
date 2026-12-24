# 每轮火球各人的落点（flame-sphere 日志，按 8000 行内归一轮），列出落点相距 >20 码的轮
import glob,gzip,re,sys,math
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try:
        if 'heroic-ak-run' not in open(r+'request.json').read(): return 0,[]
    except OSError: return 0,[]
    R=[];last=-1e9
    for n,l in enumerate(gzip.open(r+'Playerbots.txt.gz','rt',errors='replace')):
        if not l.startswith('flame-sphere'): continue
        m=re.search(r'bot=(\w+) from=\((-?[\d.]+),(-?[\d.]+)\) to=\((-?[\d.]+),(-?[\d.]+)\) victim=(\S+)',l)
        if not m: continue
        if n-last>1500: R.append([])
        R[-1].append((n,m[1],tuple(map(float,m.groups()[1:3])),tuple(map(float,m.groups()[3:5])),m[6]));last=n
    o=[]
    for e in R:
        f={}
        for x in e: f.setdefault(x[1],x)
        p=[x[3] for x in f.values()]
        if max((math.dist(a,b) for a in p for b in p),default=0)>20: o.append(('/'.join(r.split('/')[-3:-1]),[(x[0],x[1][-6:],x[2],x[3],x[4][-6:]) for x in f.values()]))
    return len(R),o
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'Playerbots.txt.gz')]
    with ProcessPoolExecutor(6) as p: z=list(p.map(j,rs))
    print(sum(a for a,_ in z),'轮',sum(len(b) for _,b in z),'轮分散')
    for _,b in z:
        for r,e in b: print(r);[print('   ',x) for x in e]
