# 控制落地时怪身上有没有持续伤害（前3.5秒挨过DoT/奉献跳）对撑住时间的影响
import glob,gzip,re,sys,collections,statistics
from concurrent.futures import ProcessPoolExecutor
K={'10955':'束缚','12826':'羊','51514':'妖术'}
DOT={'48819','31803','49233','12654','55360','49238x','48160','48300','48125','59159x','42891','42833x','48676','48672','57970','57965x','5019x'}
def j(r):
    on={};segs=[];dmg=[]
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8:continue
        t=int(f[0])
        if f[1]=='state' and f[4] in K:
            if 'aura:on' in f[7]: on.setdefault((f[2],f[4]),t)
            elif (f[2],f[4]) in on: segs.append((f[2],f[4],on.pop((f[2],f[4])),t))
        elif f[1]=='damage': dmg.append((t,f[3],f[4]))
    o=[]
    for g,s,a,b in segs:
        h=[x for x in dmg if x[1]==g and a-3500<=x[0]<=a]
        o.append((K[s],'带持续伤害' if any(x[2] in DOT for x in h) else '只挨过直接伤害' if h else '干净',(b-a)/1000))
    return o
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    c=collections.defaultdict(list)
    with ProcessPoolExecutor(7) as p:
        for z in p.map(j,rs):
            for a,b,s in z:c[a,b].append(s)
    for k,v in sorted(c.items()): print(k,len(v),'次 中位%.0fs'%statistics.median(v),'撑过5秒 %.0f%%'%(100*sum(x>5 for x in v)/len(v)))
