import sys,glob,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from steam3 import j2
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    ds=[d.rstrip('/') for d in glob.glob(sys.argv[1]+'/*/realm*/')]
    with ProcessPoolExecutor(8) as p: R=[r for r in p.map(j2,ds,chunksize=4) if r and r[5]]
    X=collections.defaultdict(lambda:[0,0,0])
    for r in R:
        k=('坡顶' if r[5][2]>49 else '坡中/下','15秒内撞上' if r[3]<=15 else '更晚');X[k][0]+=1;X[k][1]+=r[1]!='paladin';X[k][2]+=r[2]
    print('627 打完时坦克的位置: 场, 655 先打非坦, 死');[print(k,v) for k,v in X.items()]
    for r in R:
        if r[5][2]>49 and any(x in r[0] for x in('7','80')): print(r[0],r[1],r[3],r[5])
