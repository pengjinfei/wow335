# 干等 tick 分类：目标类型 × 不设 3 码/设 3 码时有没有落点；w75.py dirs
import sys,math,collections,bisect
from concurrent.futures import ProcessPoolExecutor
from h75 import *
def ring(cl,tu,r,lim): return any(not infr(cl,x,y) and not any(math.dist((x,y),s[1:3])<lim for s in cl) for x,y in((tu[1]+r*math.cos(i*math.pi/6),tu[2]+r*math.sin(i*math.pi/6)) for i in range(12)))
def job(d):
    g,rg,tk,P,U,cast,hit,spray=load(d);mv,*_=log(d,cast);C=collections.Counter()
    sng=[(t,k) for t,k,v,s in hit if s!='51723' and k in U];secs=set()
    for m in mv:
        if m[1]!='waits': continue
        t=m[0];C['waits']+=1;C['span>5s']+=m[-1]>5000
        i=bisect.bisect(sng,(t,));T=sng[i][1] if i<len(sng) and sng[i][0]-t<15000 else None
        R=at(P[rg],t);tu=at(U[T],t) if T else None;cl=cleaves(U,P,rg,t);secs.add(int(t//1000));C['n_abom %d'%len(cl)]+=1
        if not R or not tu: C['target ?']+=1;continue
        k=tu[6]
        if k=='37069':
            C['abom']+=1;own=[c for c in cl if c[0]==T]
            if not own: C['abom no cleave(on rogue/none)']+=1;continue
            c=own[0];pts=[(c[1]+4.5*math.cos(c[3]+a*math.pi),c[2]+4.5*math.sin(c[3]+a*math.pi)) for a in(.75,1,1.25)]
            a0=any(not infr(cl,*p) for p in pts);a3=any(not infr(cl,*p) and all(math.dist(p,s[1:3])>=3 for s in cl) for p in pts)
            C[f'abom lim0={a0} lim3={a3}']+=1
            if not a0:C['abom none:arrived=%s'%c[5]]+=1
        else:
            C['small']+=1;C[f'small inJump={infr(cl,*tu[1:3])} r2.5lim0={ring(cl,tu,2.5,0)} r4lim0={ring(cl,tu,4,0)} r4lim3={ring(cl,tu,4,3)}']+=1
    C['distinct s']=len(secs);return C
if __name__=='__main__':
    T=collections.Counter();n=0
    with ProcessPoolExecutor(8) as e:
        for c in e.map(job,sys.argv[1:]): n+=1;T+=c
    print(n)
    for k,v in sorted(T.items()): print(f'{v/n:7.1f}',k)
