# 倒退着走（flee，4.5 码/秒）的队员惹醒没开的怪：战斗中（全队已打 ≥3 秒）新进战斗的怪第一个目标是非坦克，且他此前 2–3 秒以倒退步速走向它
# 用法：fleewake.py <批次>...
import glob,gzip,re,sys,math,collections
from concurrent.futures import ProcessPoolExecutor
def job(r):
    role={}
    for f in glob.glob(r+'/rosters/*slot-*.tsv'):
        s=open(f).read(); role[re.search(r'Low: (\d+)',s)[1]]=re.search(r'(paladin|priest|rogue|mage|shaman)_\w+',s)[0]
    P=collections.defaultdict(list);U={};dead={};out=[];fight=None
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;d=c[7]
        if c[2] in role and d.startswith('pos:') and (m:=re.match(r'pos:([-\d.]+),([-\d.]+),([-\d.]+)',d)): P[c[2]].append((t,float(m[1]),float(m[2])))
        elif d.startswith('team_stage:'): fight=(fight or t) if 'fighting' in d else None
        elif c[1]=='death' and c[2] in role or 'death' in c[1] and c[3] in role: dead.setdefault(c[3] if c[3] in role else c[2],[]).append(t)
        elif d.startswith('creature_engage') and fight and t-fight>3 and c[3] in role and not role[c[3]].startswith('paladin'):
            m=re.search(r'victim_dist=([\d.]+) pos=([-\d.]+),([-\d.]+)',d); q=[p for p in P[c[3]] if t-4.2<=p[0]<=t]
            if not m or 'spawn_id=0' in d or len(q)<3 or float(m[1])>28: continue
            x=(float(m[2]),float(m[3])); v=[math.dist(a[1:],b[1:])/(b[0]-a[0]) for a,b in zip(q,q[1:]) if b[0]>a[0]]
            back=sum(3.6<=s<=4.9 for s in v); near=math.dist(q[0][1:],x)-math.dist(q[-1][1:],x)
            if back>=1 and near>3: out.append((round(t),role[c[3]],c[5],float(m[1]),round(near,1)))
    e=[]
    for o in out:
        if e and o[0]-e[-1][0]<8 and o[1]==e[-1][1]: continue
        e.append(o)
    k=re.search(r'heroic-(\w+)-run',open(r+'/request.json').read())
    return k[1] if k else '?',r.split('/')[-2]+'/'+r[-6:],e
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    n=0
    with ProcessPoolExecutor(5) as e:
        for k,r,o in sorted(e.map(job,rs)):
            n+=len(o)
            for x in o: print(k,r,*x)
    print(len(rs),'场',n,'次')
