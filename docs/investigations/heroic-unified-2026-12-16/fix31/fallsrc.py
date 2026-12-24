import gzip,glob,re
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
rx=re.compile(r'gravity bot=(\S+) falls from z=([-\d.]+) (to ground|into water at) z=([-\d.]+) at \(([-\d.]+),([-\d.]+)\) map=(\d+)')
def one(d):
    G=[]
    try:
        for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace'):
            m=rx.search(l) if 'falls from z=' in l else None
            if m: G.append((m[7],float(m[2])-float(m[4]),float(m[5]),float(m[6]),float(m[2]),m[3][:4],m[1]))
        if not G: return []
        # 事件流里坠落前 6 秒的 motion_type
        ev=[]
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            if 'fall_detect:' in l:
                p=l.split('\t');m=re.search(r'pos=([-\d.]+),([-\d.]+),([-\d.]+) prev_z=([-\d.]+).*motion_type=(\d+).*issuer=(.*?) age_ms=(\d+)',p[7])
                if m: ev.append((float(m[1]),float(m[2]),m[5],m[6],int(m[7]),int(p[0])))
        out=[]
        for g in G:
            e=[x for x in ev if abs(x[0]-g[2])<1.5 and abs(x[1]-g[3])<1.5]
            out.append(g[:6]+((e[0][3],e[0][4]) if e else ('-',0),d[len(D):]))
        return out
    except Exception as x: return []
if __name__=='__main__':
    ds=sorted(glob.glob(D+'*/realm*'))
    with ProcessPoolExecutor(10) as ex: R=[r for o in ex.map(one,ds,chunksize=6) for r in o]
    import collections
    print(len(ds),'场；坠落',len(R))
    B=collections.Counter((r[0],'>30' if r[1]>30 else '10-30' if r[1]>10 else '<10',r[5]) for r in R)
    for k,v in sorted(B.items()): print(k,v)
    for r in sorted(R):
        if r[1]>30: print('图%s 落差%.0f 点(%.0f,%.0f,%.0f) %s 发起=%s %s'%(r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7]))
