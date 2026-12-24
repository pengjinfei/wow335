# 隧道段(1440-1700)非坦走近未开的怪引战：每次 creature_engage 的受害者是非坦、怪当时未被拉、且该队员前 4 秒移动 >12 码
import gzip,glob,re,os,math,collections
from concurrent.futures import ProcessPoolExecutor
D=os.path.expanduser('~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/')
def f(d):
    try:
        if 'heroic-pos' not in open(d+'/request.json').read(): return
    except OSError: return
    H=collections.defaultdict(list);alo=0;out=[];tank=None;dead=[];last=0
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        p=l.rstrip('\n').split('\t')
        if len(p)<8 or not p[0].isdigit(): continue
        t=int(p[0]);s=p[7]
        if s.startswith('route_progress:'): alo=int(re.search(r'along=(\d+)',s)[1]);tank=p[2]
        elif s.startswith('pos:'): H[p[2]].append((t,*map(float,s[4:].split(','))))
        elif p[1]=='death' and p[2].isdigit() and int(p[2])>=1000: dead.append(t)
        elif 'creature_engage' in s and 1440<=alo<=1700 and p[5] in('36877','37728','36830','37729','36841','36842'):
            v=p[3];h=H.get(v,[]);q=[x for x in h if t-x[0]<=5000]
            if v==tank or len(q)<3 or t-last<8000: continue
            mv=sum(math.dist(a[1:],b[1:]) for a,b in zip(q,q[1:]))
            tk=H[tank][-1];m=re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+)',s);c=tuple(map(float,m.groups()))
            if mv>12 and math.dist(q[-1][1:],c)<math.dist(tk[1:],c)-10: out.append((t,alo,v,round(mv),round(math.dist(q[-1][1:],tk[1:]))));last=t
    return '/'.join(d.split('/')[-2:]),[(o[0]//1000,*o[1:],any(0<x-o[0]<20000 for x in dead)) for o in out]
if __name__=='__main__':
    ds=[os.path.dirname(x) for x in glob.glob(D+'*/realm*/events.tsv.gz')]
    with ProcessPoolExecutor(8) as ex: R=[r for r in ex.map(f,ds) if r]
    h=[(n,o) for n,O in R for o in O];print(len(R),'场矿坑；隧道里非坦先走进怪堆',len(h),'次，20 秒内死人',sum(o[5] for _,o in h))
    for x in h: print(*x)
