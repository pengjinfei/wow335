# 每场：627 组打完到 655 接战之间，坦克停在哪、是否喝水；坡顶(z>50) 的队员
import sys,gzip,re,glob,math
sys.path.insert(0,__file__.rsplit('/',1)[0])
from steam import job
from concurrent.futures import ProcessPoolExecutor
def j2(d):
    r=job(d)
    if not r: return
    e=r[1];t0=e[0];g={}
    for f in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(f) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    tk=next(k for k,v in g.items() if v=='paladin');track={};drink=None;f627=None;lastc=None
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if t>t0: break
        if t<t0-150: continue
        if c[7].startswith('pos:') and c[2] in g: track.setdefault(g[c[2]],[]).append((t,)+tuple(map(float,c[7][4:].split(','))))
        if c[7].startswith('resource') and c[2]==tk and 'in_combat=true' in c[7]: lastc=t
        if re.search(r'creature_engage.*spawn_id=1269(53|63|64)\b',c[7]): f627=t
    top={k:sum(1 for p in v if p[3]>49 and p[0]>(lastc or t0)) for k,v in track.items()}
    at=[p for p in track['paladin'] if lastc and p[0]>=lastc-1][:1]
    return r[0],e[1].split('_')[0],r[3],round(t0-(lastc or t0)),top,[round(x) for x in at[0][1:]] if at else None,f627 and round(t0-f627)
if __name__=='__main__':
    ds=[d.rstrip('/') for d in glob.glob(sys.argv[1]+'/*/realm*/')]
    with ProcessPoolExecutor(8) as p: R=[r for r in p.map(j2,ds,chunksize=4) if r]
    new=lambda n: re.match(r'[lhw]\w*?(6|7|8)\d',n)
    hi=[r for r in R if sum(v>3 for k,v in r[4].items() if k!='paladin')>=1]
    print(len(R),'有非坦在坡顶停过 3 秒以上',len(hi),'先打非坦',sum(r[1]!='paladin' for r in hi),'死',sum(r[2] for r in hi))
    lo=[r for r in R if r not in hi];print('其余',len(lo),'先打非坦',sum(r[1]!='paladin' for r in lo),'死',sum(r[2] for r in lo))
    for r in hi: print(r)
