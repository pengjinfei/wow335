# 坦克脱战且原地（10 秒内移动 <3 码）连续 >=40 秒：副本、起止、位置；按 (副本,位置格) 汇总次数与总秒数
import glob,gzip,re,sys,collections,math,os,json
from multiprocessing import Pool
def one(f):
    r=os.path.dirname(f); q=open(r+'/request.json').read(); m=re.search(r'heroic-(\w+?)-run',q); dg=m[1] if m else '?'
    tb=None;P={};cb={}
    for l in gzip.open(f,'rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])//1000; d=c[7]
        if d.startswith('tank_state:'):
            tb=c[2]; cb[t]='combat=true' in d
        elif d.startswith('pos:') and tb and c[2]==tb: P[t]=tuple(map(float,d[4:].split(',')[:3]))
    S=sorted(P); out=[]; i=0
    while i<len(S):
        j=i
        while j+1<len(S) and not cb.get(S[j+1]) and not cb.get(S[i]) and math.dist(P[S[j+1]][:2],P[S[i]][:2])<4 and S[j+1]-S[j]<15: j+=1
        if S[j]-S[i]>=40: out.append((dg,'/'.join(r.split('/')[-2:]),S[i],S[j]-S[i],tuple(round(x) for x in P[S[i]])))
        i=j+1
    return dg,out
if __name__=='__main__':
    fs=[f for b in sys.argv[1:] for f in glob.glob(b+'/realm*/events.tsv.gz')]
    with Pool(4) as p: R=p.map(one,fs,2)
    A=collections.defaultdict(list); n=collections.Counter(d for d,_ in R)
    for d,o in R:
        for x in o: A[(d,round(x[4][0]/12),round(x[4][1]/12))].append(x)
    print('每副本场数',dict(n)); tot=collections.Counter()
    for d,o in R:
        for x in o: tot[d]+=x[3]
    print('每场原地秒数',{k:round(tot[k]/n[k]) for k in n})
    for k,v in sorted(A.items(),key=lambda z:-sum(x[3] for x in z[1]))[:45]:
        v.sort(key=lambda x:-x[3]); print(k[0],v[0][4],'次',len(v),'/',n[k[0]],'总秒',sum(x[3] for x in v),'最长',v[0][3],v[0][1],v[0][2])
