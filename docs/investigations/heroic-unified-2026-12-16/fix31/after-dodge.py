# 每次躲火球（同一人连续的 flame-sphere 指令，间隔 <40 个本人 tick 算一次）之后：连续 follow FAILED 的 tick 数
import sys,gzip,re,glob
MIN=int(sys.argv[2]) if len(sys.argv)>2 else 10
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def scan(d):
    run={};out=[]
    for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace'):
        if l.startswith('flame-sphere bot='):
            b=l[17:].split()[0]
            if b in run and run[b][1]>=MIN: out.append(run[b][1])
            run[b]=[0,0]
        elif l.startswith('Hpb'):
            b,_,r=l.partition(' ')
            if b not in run: continue
            if r.startswith('--- AI Tick'):
                run[b][0]+=1
                if run[b][0]>60:
                    if run[b][1]>=MIN: out.append(run[b][1])
                    del run[b]
            elif r.startswith('A:follow - FAILED'): run[b][1]+=1
            elif r.startswith('A:') and r.rstrip().endswith(' - OK') and ('follow' in r or 'reach' in r):
                if run[b][1]>=MIN: out.append(run[b][1])
                del run[b]
    return d.split('2026-12-16/')[1],out
if __name__=='__main__':
    ds=[x.strip() for x in open(sys.argv[1])]
    n=m=t=0
    with ProcessPoolExecutor(12) as ex:
        for d,o in ex.map(scan,ds):
            n+=1;m+=bool(o);t+=len(o)
            if o: print(d,o)
    print('runs',n,'with',m,'episodes',t)
