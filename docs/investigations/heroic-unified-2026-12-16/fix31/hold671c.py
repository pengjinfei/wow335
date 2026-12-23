import sys,gzip,re,math,collections,statistics as st
from concurrent.futures import ProcessPoolExecutor
C=[(1350,-184),(1350,-190),(1349.8,-194),(1349.2,-210)]
def job(d):
    try:
        if 'heroic-hol' not in open(d+'/request.json').read(): return
        ev=[];t0=None;sp={}
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)<8 or not c[0].isdigit(): continue
            t=int(c[0])/1000
            if c[7].startswith('unit:') and 'alive=true combat=false hostile=true' in c[7]:
                m=re.match(r'unit:pos=([-\d.]+),([-\d.]+),([-\d.]+)',c[7]);ev.append((t,c[5]+'#'+c[2],float(m[1]),float(m[2]),float(m[3])))
            m=re.search(r'spawn_id=(\d+)',c[7])
            if c[7].startswith('creature_engage') and m:
                sp[c[5]+'#'+c[2]]=m[1]
                if not t0 and m[1] in('126949','126950','126960'): t0=t
        if not t0: return
        return [min(((math.dist(p,e[2:4]),sp.get(e[1],e[1]),round(e[0]-t0)) for e in ev if t0-15<e[0]<t0+25 and abs(e[4]-52)<9),default=(99,'',0)) for p in C]
    except Exception: return
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e: R=[r for r in e.map(job,sys.argv[1:]) if r]
    for i,p in enumerate(C):
        v=sorted(r[i] for r in R);print(p,len(v),[(round(a,1),b,t) for a,b,t in v[:8]],'p10',round(v[len(v)//10][0],1),'med',round(v[len(v)//2][0],1),'<25:',sum(x[0]<25 for x in v),collections.Counter(x[1] for x in v if x[0]<25))
