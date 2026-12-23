import sys,math,collections,bisect
from concurrent.futures import ProcessPoolExecutor
import h75 as H
from h75 import *
RV=[('old 2.5 lim0',[2.5],0),('2.5 lim2.5',[2.5],2.5),('2.5 lim3',[2.5],3),('4 lim2.5',[4],2.5),('4 lim3',[4],3),('2.5+4 lim2.5',[2.5,4],2.5),('2.5+4 lim3',[2.5,4],3),('3.5 lim2.5',[3.5],2.5),('3.5 lim3',[3.5],3),('2.5+3.5 lim3',[2.5,3.5],3),('2.5+3.5 lim2.5',[2.5,3.5],2.5)]
def job(d):
    g,rg,tk,P,U,cast,hit,spray=load(d);mv,*_=log(d,cast);C=collections.Counter()
    sng=[(t,k) for t,k,v,s in hit if s!='51723' and k in U];es=set()
    def tgt(t):
        i=bisect.bisect(sng,(t,));n=[x for x in sng[max(0,i-1):i+1]]
        if not n or min(abs(x[0]-t) for x in n)>=6000: return None
        aft=[x for x in n if x[0]>=t and x[0]-t<4000];return (aft or [min(n,key=lambda x:abs(x[0]-t))])[0][1]
    dmg=collections.Counter()
    for t,k,v,s in hit: dmg[t//1000]+=v
    hp=0
    for r in P[rg]:
        t=r[0];cl=cleaves(U,P,rg,t)
        if not cl: continue
        C['esc s']+=1;C['esc dmg']+=dmg[t//1000]
        n=min(math.dist(c[1:3],r[1:3]) for c in cl);T=tgt(t);tu=at(U[T],t) if T else None
        if n<=2: C['near dmg']+=dmg[t//1000];C['near s']+=1
        if not tu or tu[6]=='37069' or not infr(cl,*tu[1:3]): continue
        C['ghoul-in-front s']+=1;C['ghoul-in-front dmg']+=dmg[t//1000]
        for nm,rr,lim in RV:
            sp=[(tu[1]+q*math.cos(i*math.pi/6),tu[2]+q*math.sin(i*math.pi/6)) for q in rr for i in range(12)]
            ok=[p for p in sp if not infr(cl,*p) and not any(math.dist(p,s[1:3])<lim for s in cl)]
            C['gif has '+nm]+=bool(ok)
            if n<=2: C['near has '+nm]+=bool(ok)
            C['gif <2 '+nm]+=any(math.dist(p,s[1:3])<2 for p in ok for s in cl)
    # 决策
    for m in mv:
        if m[1] not in('mb-back','mb-out','mb-round','mb-through'): continue
        t=m[0];R=at(P[rg],t);T=tgt(t)
        if not R or not T: continue
        cl=cleaves(U,P,rg,t);tu=at(U[T],t)
        if not cl or not tu: continue
        inF=infr(cl,*R[1:3])
        if not spots(cl,T,tu,R[1:3],inF,0): continue
        C['dec inF' if inF else 'dec notF']+=1
        for lim,ex in((2.5,0),(3,0),(3,4),(2.5,4)):
            if not spots(cl,T,tu,R[1:3],inF,lim,ex): C[f'dec none lim{lim} ex{ex} '+('inF' if inF else 'notF')]+=1
    # 投影 stance 与 4 秒后实际、到位后 5 秒漂移
    for k,S_ in U.items():
        if S_[0][6]!='37069': continue
        for u in S_:
            c=[x for x in cleaves({k:S_},P,rg,u[0])]
            if not c: continue
            for dt in(3000,6000):
                w=at(S_,u[0]+dt)
                if not w or not w[5] or w[4]!=u[4]: continue
                e=math.dist(w[1:3],c[0][1:3]);z=('arrived' if c[0][5] else 'running')+f' +{dt//1000}s'
                C['drift n '+z]+=1
                for q in(.5,1,2): C[f'drift>{q} '+z]+=e>q
    # 喷吐总伤
    return C
if __name__=='__main__':
    T=collections.Counter();n=0
    with ProcessPoolExecutor(8) as e:
        for c in e.map(job,sys.argv[1:]): n+=1;T+=c
    print(n)
    for k,v in sorted(T.items()):
        if k.startswith('drift>'): z=k.split(' ',1)[1];print(f"{v/T['drift n '+z]:8.2f}",k)
        else: print(f'{v/n:8.2f}',k)
