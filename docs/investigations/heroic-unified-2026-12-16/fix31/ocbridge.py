import gzip,sys,glob,re,math
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(d):
    try:
        r=gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace')
        if not any('map=578' in l or 'Fxnsep' in l for _,l in zip(range(12000),r)): return None
        pos={};stop=[];fell=set()
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            p=l.rstrip('\n').split('\t')
            if len(p)<8 or not p[0].isdigit(): continue
            t=int(p[0])
            if t>90000: break
            if p[7].startswith('pos:'):
                x,y,z=map(float,p[7][4:].split()[0].split(','))
                q=pos.get(p[2]);pos[p[2]]=(t,x,y,z)
                if z<300 and p[2] not in fell: fell.add(p[2])
                if q and z>355 and 1005<x<1050 and 985<y<1020 and math.dist(q[1:],(x,y,z))<.3: stop.append((p[2],t//1000,round(x,1),round(y,1)))
        return d[len(D):],len(stop),sorted({(s[0],s[2],s[3]) for s in stop})[:4],sorted(fell)
    except Exception as e: return d,str(e)
if __name__=='__main__':
    ds=[d for d in glob.glob(D+'*/realm*') if glob.glob(d+'/events.tsv.gz')]
    with ProcessPoolExecutor(8) as ex: R=[r for r in ex.map(one,ds,chunksize=8) if r]
    print(len(R),'场；桥上停过',sum(1 for r in R if r[1]),'；掉过',sum(1 for r in R if len(r)>3 and r[3]))
    for r in R:
        if r[1]: print(r)
