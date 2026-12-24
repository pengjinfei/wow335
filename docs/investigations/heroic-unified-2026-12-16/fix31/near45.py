# 坡顶脱战那一刻到坦克被撞上之前：离 655 巡逻多远，RestAtHold 的条件哪条不成立
import sys,gzip,re,glob,math;sys.path.insert(0,__file__.rsplit('/',1)[0])
from steam3 import j2
from concurrent.futures import ProcessPoolExecutor
H=(1349.2,-221.0,41.71);I=(1332.8,-160.7)
def job(d):
    r=j2(d)
    if not r or not r[5] or r[5][2]<=49 or r[3]>15: return
    g={}
    for f in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(f) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    tk=next(k for k,v in g.items() if v=='paladin');U={};T=[];mob=None;t1=None
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000;s=c[7]
        if c[2]==tk and s.startswith('pos:'): T.append((t,tuple(map(float,s[4:].split(',')))))
        elif s.startswith('unit:pos') and c[5]=='28583': U.setdefault(c[2],[]).append((t,tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+)',s).groups()))))
        elif s.startswith('creature_engage') and re.search(r'spawn_id=12695[45]\b',s): mob,t1=c[2],t;break
    if not mob or mob not in U: return r[0],r[1],r[3],'无巡逻坐标'
    out=[]
    for t,p in T:
        if t<t1-r[3]-.5 or t>t1: continue
        q=min(U[mob],key=lambda u:abs(u[0]-t))
        out.append((round(t-t1),round(math.dist(p,q[1])),round(math.dist(p,H)),math.dist(p[:2],I)<math.dist(H[:2],I)))
    ok=[o for o in out if o[1]<=45 and 8<o[2]<=40 and o[3]]
    return r[0],r[1],r[2],r[3],'脱战时',out[:1],'首次成立',ok[:1]
if __name__=='__main__':
    ds=[d.rstrip('/') for d in glob.glob(sys.argv[1]+'/*/realm*/')]
    with ProcessPoolExecutor(8) as p: R=[r for r in p.map(job,ds,chunksize=4) if r]
    for r in sorted(R,key=lambda r:r[1]): print(*r)
    print(len(R),'场，条件曾成立',sum(bool(r[-1]) and r[-2]=='首次成立' for r in R))
