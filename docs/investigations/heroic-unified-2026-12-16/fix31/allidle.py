# 全队停手：战斗中有活怪(25 码内)、全队存活、5 秒以上没有任何队员出伤或对怪施法。按副本+怪汇总。参数=批次目录
import glob,gzip,re,sys,math,collections
from concurrent.futures import ProcessPoolExecutor
def j(r):
    m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read()); d=m[1] if m else '?'
    P={};U={};hit=0;out=[];cur=None;last=None;fight=False;al=0
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0]);s=t//1000
        if s!=last and last is not None and P:
            near=sorted({(round(min(math.dist(p,u[0]) for p in P.values())),u[1]) for u in U.values() if u[2] and last-u[3]<=2})
            ok=fight and al==5 and near and near[0][0]<25 and last*1000-hit>1500
            if ok: cur=cur or (last,near[:3])
            elif cur:
                if last-cur[0]>=5: out.append((last-cur[0],cur[0],cur[1]))
                cur=None
        last=s
        if c[7].startswith('pos:') and c[2].isdigit(): P[c[2]]=[float(x) for x in c[7][4:].split(',')[:3]]
        elif c[7].startswith('unit:'):
            m=re.search(r'pos=(\S+) .*?alive=(\w+) combat=(\w+)',c[7])
            if m: U[c[2]]=([float(x) for x in m[1].split(',')],c[5],m[2]=='true' and m[3]=='true',s)
        elif c[7].startswith('team_stage'):
            fight='in_combat=0' not in c[7]; m=re.search(r'alive=(\d)/',c[7]); al=int(m[1]) if m else 0
        elif c[1] in('damage','spell') and c[2] in P and c[3] in U: hit=t
    return d,'/'.join(r.rstrip('/').split('/')[-2:]),out
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    n=collections.Counter();A=[];K=collections.defaultdict(list)
    with ProcessPoolExecutor(6) as p:
        for d,x,o in p.map(j,rs):
            n[d]+=1
            for k,t,w in o: A.append((k,d,x,t,w));K[d,w[0][1]].append(k)
    for k,v in sorted(K.items(),key=lambda z:-sum(z[1]))[:30]: print(k[0],k[1],'段',len(v),'秒',sum(v),'最长',max(v),'/场',n[k[0]])
    for a in sorted(A,reverse=True)[:20]: print(*a)
