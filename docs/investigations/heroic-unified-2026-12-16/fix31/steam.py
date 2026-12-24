# 126954/126955 首次接战：先打谁、坦克和首个目标离怪多远、之后 6 秒非坦最低血、死人
import sys,gzip,re,glob,math
from concurrent.futures import ProcessPoolExecutor
def job(d):
    try:
        if 'heroic-hol' not in open(d+'/request.json').read(): return
        g={}
        for r in glob.glob(d+'/rosters/*slot-*.tsv'):
            kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec']
        tk=next(k for k,v in g.items() if v.startswith('paladin'));P={};e=None;low=100;dead=0;cb={};hits={}
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000;s=c[7]
            if c[2] in g and s.startswith('pos:'): P[c[2]]=tuple(map(float,s[4:].split(',')))
            elif s.startswith('creature_engage') and 'spawn_id=12695' in s and re.search(r'spawn_id=12695[45]\b',s) and not e:
                q=tuple(map(float,re.search(r'pos=([-\d.]+),([-\d.]+)',s).groups()))
                e=[t,g.get(c[3],'?'),{g[k].split('_')[0]:round(math.dist(P[k][:2],q)) for k in P},tuple(map(round,P[tk])),q]
            if e and t<=e[0]+6:
                if s.startswith('resource:hp=') and c[2] in g and c[2]!=tk:
                    m=re.match(r'resource:hp=(\d+)/(\d+)',s);low=min(low,100*int(m[1])//int(m[2]))
                if c[1]=='death' and c[2] in g: dead+=1
                if c[1]=='damage' and c[4]=='59141' and c[3] in g: hits[t]=hits.get(t,0)+1
        if e: return "/".join(d.split("/")[-2:]),e,low,dead,sum(hits.values())
    except Exception as x: return
if __name__=='__main__':
    ds=[d.rstrip('/') for d in glob.glob(sys.argv[1]+'/*/realm*/')]
    with ProcessPoolExecutor(8) as p: R=[r for r in p.map(job,ds,chunksize=4) if r]
    n=len(R);nt=[r for r in R if not r[1][1].startswith('paladin')]
    print('场',n,'首个目标非坦',len(nt),'其中死人',sum(r[3]>0 for r in nt),'首个目标是坦克时死人',sum(r[3]>0 for r in R if r not in nt))
    print('最低血 非坦先挨打',sorted(r[2] for r in nt)[:12],'坦克先',sorted(r[2] for r in R if r not in nt)[:12])
    for r in sorted(nt,key=lambda r:r[0]): print(r)
    import collections
    print(collections.Counter(r[1][3] for r in R).most_common(12))
