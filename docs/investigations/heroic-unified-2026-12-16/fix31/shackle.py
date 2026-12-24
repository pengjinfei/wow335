# 束缚亡灵：每段持续、被什么打破、之后 8 秒怪打谁、牧师读条开销。参数=批次目录
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
SH={'9484','9485','10955'}
def j(r):
    try: m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read())
    except OSError: return None
    casts=0;cms=0;segs=[];on={};dmg=collections.defaultdict(list);names={}
    try:
        for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
            f=l.rstrip('\n').split('\t')
            if len(f)<8: continue
            t=int(f[0]);k=f[1]
            if k=='spell' and f[4] in SH and f[7].startswith('cast:'):
                casts+=1;cms+=int(re.search(r'cast_ms=(\d+)',f[7])[1])
            elif k=='state' and f[4] in SH:
                if 'aura:on' in f[7]: on.setdefault(f[2],[t,int(re.search(r'left=(\d+)',f[7])[1])])
                elif f[2] in on: a=on.pop(f[2]);segs.append((f[2],a[0],t,a[1]))
            elif k=='damage': dmg[f[3]].append((t,f[2],f[4],int(f[6]))); dmg['S'+f[2]].append((t,f[3],f[4],int(f[6])))
    except EOFError: pass
    out=[]
    for g,a,b,left in segs:
        early=b<a+left-3000
        hit=[x for x in dmg[g] if a-1500<=x[0]<=b+1000]
        after=collections.Counter()
        for x in dmg['S'+g]:
            if b<=x[0]<=b+8000: after[x[1]]+=x[3]
        out.append((r.split('/')[-3]+'/'+r.split('/')[-2],g,a,b,early,[(x[2],x[1]) for x in hit][-1:],dict(after)))
    return m[1],casts,cms,out
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    C=collections.defaultdict(lambda:[0,0,0,0,0,[],collections.Counter(),0,0])
    with ProcessPoolExecutor(7) as p:
        for z in p.map(j,rs):
            if not z: continue
            d,c,ms,o=z;x=C[d];x[0]+=1;x[1]+=c;x[2]+=ms
            for r,g,a,b,e,h,af in o:
                x[3]+=1
                if e: x[4]+=1;x[5].append((b-a)/1000);x[6][h[0][0] if h else 'none']+=1;x[7]+=sum(af.values());x[8]+=bool(af)
    for d,x in sorted(C.items()):
        if not x[1]: continue
        q=sorted(x[5]);print(f"{d:6}{x[0]:3}场 每场施放{x[1]/x[0]:.1f} 读条{x[2]/x[0]/1000:.0f}s | 上身{x[3]} 早破{x[4]} 撑中位{q[len(q)//2] if q else 0:.0f}s | 打破 {dict(x[6].most_common(5))} | 破后8s有打人{x[8]} 伤害均{x[7]/max(1,x[4]):.0f}")
