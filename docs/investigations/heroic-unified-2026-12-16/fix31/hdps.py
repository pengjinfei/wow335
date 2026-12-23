# 治疗：伤员在射程外的决策周期里，被 dps assist 吃掉的次数；最长连续
import sys,gzip,re,glob,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    try: q=re.search(r'heroic-(\w+)',open(d+'/request.json').read())[1]
    except Exception: return
    H=collections.Counter();st={};run=collections.Counter();mx=0
    try:
        for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace'):
            n,_,r=l.partition(' ')
            if r.startswith('--- AI Tick'):
                s=st.get(n)
                if s and s[0]:
                    k='assist' if s[1] else 'reach' if s[2] else 'other';H[k]+=1;H['crit '+k]+=s[3]
                    run[n]=run[n]+1 if s[1] else 0;mx=max(mx,run[n])
                elif s: run[n]=0
                st[n]=[0,0,0,0]
            elif n in st:
                if r.startswith('T:party member to heal out of spell range'): st[n][0]=1
                elif r.startswith('A:dps assist - OK'): st[n][1]=1
                elif r.startswith('A:reach party member to heal - OK'): st[n][2]=1
                elif r.startswith(('T:party member critical','T:party member low')): st[n][3]=1
    except Exception: return
    return q,H,mx,d[-22:]
if __name__=='__main__':
    T=collections.defaultdict(collections.Counter);N=collections.Counter();M=[]
    with ProcessPoolExecutor(8) as e:
        for r in e.map(job,sys.argv[1:]):
            if r: T[r[0]]+=r[1];N[r[0]]+=1;M.append((r[2],r[0],r[3]))
    for q in sorted(T): print(q,N[q],{k:round(v/N[q],1) for k,v in sorted(T[q].items())})
    M.sort(reverse=True);print(M[:10])
