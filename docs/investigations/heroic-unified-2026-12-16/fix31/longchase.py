"""Tank approaches made by "reach pull" out of combat: how far from where it stood at the pull, and what followed.
longchase.py <batch glob>...   One row per dungeon and route item, chases over 25 yd only."""
import gzip,glob,os,re,sys,math,collections
from concurrent.futures import ProcessPoolExecutor
D=os.path.expanduser('~/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/')
def f(d):
    try: q=re.search(r'heroic-(\w+)',open(d+'/request.json').read())[1]
    except (OSError,TypeError): return
    pos=None;st=None;alo=None;out=[];n=0;deaths=[]
    try:
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            p=l.rstrip('\n').split('\t')
            if len(p)<8 or not p[0].isdigit(): continue
            t=int(p[0]);s=p[7]
            if s.startswith('route_progress:'):
                m=re.search(r'along=(\d+)',s);alo=int(m[1]);tank=p[2]
            elif s.startswith('pos:') and alo is not None and p[2]==tank:
                pos=tuple(map(float,s[4:].split(',')))
                if st: st[3]=max(st[3],math.dist(pos,st[1]))
                if st and t-st[0]>12000: out.append(st);st=None
            elif s.startswith('tank_actions') and 'reach pull - OK' in s and pos:
                n+=1
                if not st: st=[t,pos,alo,0.0]
            elif p[1]=='death' and p[2].isdigit() and int(p[2])>=1000: deaths.append(t)
    except EOFError: pass
    return q,'/'.join(d.split('/')[-2:]),n,[(a[0]//1000,a[2],round(a[3]),any(0<x-a[0]<90000 for x in deaths)) for a in out]
if __name__=='__main__':
    ds=[os.path.dirname(x) for g in sys.argv[1:] for x in glob.glob(D+g+'/realm*/events.tsv.gz')]
    T=collections.defaultdict(list);runs=collections.Counter();tot=0;hist=collections.Counter()
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(f,ds):
            if not r: continue
            q,name,n,o=r;runs[q]+=1;tot+=len(o)
            for t,a,dist,dead in o:
                hist[min(dist//10*10,60)]+=1
                if dist>25: T[q,a].append((dist,dead,name,t))
    print('场次',sum(runs.values()),'接近次数',tot,'12 秒内离起点最远(码)分布',sorted(hist.items()))
    for (q,a),v in sorted(T.items(),key=lambda x:-len(x[1])): print(f'{q}({runs[q]}场) along={a} 次数={len(v)} 最远={max(v)[0]} 90秒内有人死={sum(x[1] for x in v)}',v[0][2:],v[-1][2:])
