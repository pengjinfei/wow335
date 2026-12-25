# 坦克的 reach melee 被“离治疗太远”拒绝的连续段：tick 数、目标、期间坦克是否有别的动作成功
import gzip,re,sys,glob,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    sc=re.search(r'heroic-(\w+?)5?-run',open(d+'/request.json').read())[1]
    out=[];cur=None;tick=0
    R=re.compile(r'reach-leash bot=(\w+) action=reach melee target=(.*?) refused: anchor=\S+ anchorDist=([\d.]+) leash=\S+ toTarget=([\d.]+)')
    for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace'):
        if 'refused: anchor=' in l:
            m=R.search(l)
            if not m or not m[1].endswith('anfive'): continue
            if cur and tick-cur['last']<=10: cur['n']+=1
            else:
                if cur: out.append(cur)
                cur=dict(n=1,start=tick,ok=0,names=collections.Counter(),tt=float(m[4]))
            cur['last']=tick;cur['names'][m[2]]+=1;tk=m[1]
        elif 'anfive' in l[:14]:
            if 'AI Tick' in l: tick+=1
            elif cur and l.rstrip().endswith('- OK') and tick-cur['last']<=10: cur['ok']+=1
    if cur: out.append(cur)
    return sc,'/'.join(d.split('/')[-2:]),[(c['last']-c['start']+1,c['n'],c['ok'],c['tt'],c['names'].most_common(2)) for c in out]
if __name__=='__main__':
    ds=[d for b in sys.argv[1:] for d in glob.glob(b+'/realm*') if glob.glob(d+'/Playerbots.txt.gz')]
    A=collections.defaultdict(lambda:[0,0,0]);big=[]
    with ProcessPoolExecutor(5) as e:
        for sc,n,o in e.map(job,ds):
            A[sc][0]+=1
            for x in o:
                if x[0]>=40: A[sc][1]+=1;A[sc][2]+=x[0];big.append((x[0],sc,n,*x[1:]))
    for k,v in sorted(A.items()): print(k,*v)
    print(len(ds),'场，>=40 tick 段',len(big))
    for b in sorted(big,key=lambda x:-x[0])[:22]: print(*b)
