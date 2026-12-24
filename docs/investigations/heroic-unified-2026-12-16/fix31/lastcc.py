# 只剩“无人打、满3秒以上血量不变”的战斗中怪而全队不出伤害：按秒数列出。参数=批次目录
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
CC={'10955':'束缚','12826':'变羊','28271':'变羊','28272':'变羊','61305':'变羊','61025':'变羊','61721':'变羊','51514':'妖术','6770':'闷棍','51724':'闷棍','14311':'冰冻陷阱'}
def j(r):
    m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read()); d=m[1] if m else '?'
    U={};cc={};dmg=0;out=[];cur=None;last=None
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000
        if s!=last and last is not None:
            live=[k for k,u in U.items() if u[1] and last-u[2]<=2]
            ok=live and all(k in cc for k in live) and last-dmg>=2
            if ok: cur=cur or (last,[(U[k][0],cc[k]) for k in live])
            elif cur:
                if last-cur[0]>=2: out.append((last-cur[0],cur[0],cur[1]))
                cur=None
        last=s
        if c[7].startswith('unit:'):
            m=re.search(r'alive=(\w+) combat=(\w+)',c[7]); U[c[2]]=(c[5],m[1]=='true' and m[2]=='true',s)
        elif c[4] in CC and c[7].startswith('aura:on'): cc[c[2]]=CC[c[4]]
        elif c[4] in CC and c[7].startswith('aura:off'): cc.pop(c[2],None)
        elif c[1]=='damage' and c[2] and int(c[2])>1000: dmg=s
    return d,'/'.join(r.rstrip('/').split('/')[-2:]),out
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    n=collections.Counter();A=[]
    with ProcessPoolExecutor(6) as p:
        for d,x,o in p.map(j,rs): n[d]+=1; A+=[(k,d,x,t,w) for k,t,w in o]
    for d in sorted(n): q=[a[0] for a in A if a[1]==d]; print(d,n[d],'场',len(q),'段',sum(q),'秒')
    for a in sorted(A,reverse=True)[:18]: print(*a)
