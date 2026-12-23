# 实测：盗贼干等段长（日志时间对齐）、憎恶仇恨、盗贼在不同目标时受伤、盗贼打怪仇恨占比
import sys,collections,bisect,math,re
sys.path.append('/private/tmp/claude-501/s/611577654378/scratchpad')
from sim import load,ip,infr,E
import h75
def job(d):
    g,rg,tk,P,U,N,ev=load(d);C=collections.Counter()
    _,_,_,_,_,cast,_,_=h75.load(d);mv,*_=h75.log(d,cast);w=sorted(m[0] for m in mv if m[1]=='waits');C['wait ticks timed']+=len(w)
    e=[]
    for t in w:
        if e and t-e[-1][1]<1200: e[-1][1]=t
        else: e.append([t,t])
    for a,b in e:
        L=(b-a)/1000+.35;C['ep n']+=1;C['ep s']+=L;k='<=1' if L<=1 else '<=3' if L<=3 else '<=6' if L<=6 else '>6';C['ep n '+k]+=1;C['ep s '+k]+=L
    for k,S in U.items():
        for u in S:
            if u[5] and u[6]=='37069':
                C['abom s']+=1;C['abom victim '+('tank' if u[4]==tk else 'rogue' if u[4]==rg else 'other')]+=1
                a,b=u[8].get(rg),u[8].get(tk)
                if b is not None and a is not None: C['abom both top2 s']+=1;C['abom rogue>=80% tank s']+=a>=.8*b;C['abom rogue>=100% s']+=a>=b
    # 威胁增长
    for k,S in U.items():
        S=[u for u in S if u[5] and u[6]=='37069' and tk in u[8]]
        if len(S)>5:
            C['abom n']+=1
            for q in(5,10,15):
                x=[u for u in S if u[0]-S[0][0]>=q*1000][:1]
                if x: C[f'tank threat at {q}s']+=x[0][8][tk];C[f'n {q}s']+=1
    dm=collections.Counter()
    H=[(t,b) for t,k,a,b,sp,en,am,x in ev if k=='damage' and a==rg and b in U];xs=[h[0] for h in H]
    for t,k,a,b,sp,en,am,x in ev:
        if k!='damage': continue
        try: v=int(float(am or 0))
        except: continue
        if a==rg and b in U: C['rogue dmg on '+U[b][0][6]]+=v
        if b==rg and a in U and v>0:
            i=bisect.bisect(xs,t);T=H[i-1][1] if i and t-H[i-1][0]<2500 else None
            z='A' if T and U[T][0][6]=='37069' else 'small' if T else 'idle'
            C[f'rogue taken src {U[a][0][6]} spell {sp} while {z}']+=v
    for r in P[rg]:
        t=r[0]
        if not any((u:=ip(S,t)) and u[5] for S in U.values()): continue
        i=bisect.bisect(xs,t);T=H[i-1][1] if i and t-H[i-1][0]<2500 else None
        C['secs while '+('A' if T and U[T][0][6]=='37069' else 'small' if T else 'idle')]+=1
    for t,k,a,b,sp,en,am,x in ev:
        if a==rg and sp=='1766' and k=='spell': C['kick casts all']+=1
        if k in('interrupt',) or 'interrupt' in x: C['int ev '+('rogue' if a==rg else 'oth')]+=1
    return C
if __name__=='__main__':
    T=collections.Counter()
    for d in sys.argv[1:]: T+=job(d)
    n=len(sys.argv)-1;[print(f'{v/n:10.1f}',k) for k,v in sorted(T.items())]
