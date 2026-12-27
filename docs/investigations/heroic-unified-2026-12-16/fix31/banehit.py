# 伊米隆灾祸：每次反弹打到谁多少；同一次灾祸里非坦克承伤>=8k 的次数；首领开着灾祸时走了多远
import gzip,glob,re,sys,collections,math
from multiprocessing import Pool
def one(r):
    if 'heroic-up' not in open(r+'/request.json').read(): return None
    H=[];B=[];T=collections.Counter();dead=[];src=[]
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if c[1]=='damage' and c[4]=='59302' and len(c[3])==4: H.append((t,c[3],int(c[6])))
        elif c[1]=='spell' and c[4] in('48827','53595','48952') : T[c[2]]+=1
        elif c[1]=='death' and len(c[2])==4: dead.append((t,c[2]))
        elif c[5]=='26861' and c[7].startswith('unit:pos'): B.append((t,tuple(map(float,c[7][9:].split(',')[:2])),'casting=59301' in c[7]))
    tk=T.most_common(1)[0][0]; casts=[t for i,(t,p,k) in enumerate(B) if k and not B[i-1][2]]; out=[]
    for s in casts:
        q=[p for t,p,k in B if s<=t<=s+9]; w=max(math.dist(q[0],x) for x in q) if q else 0
        d=collections.Counter()
        for t,v,a in H:
            if s<=t<=s+9 and v!=tk: d[v]+=a
        out.append((round(s),round(w,1),dict(d),[v for t,v in dead if s<=t<=s+9]))
    return r[-20:],out
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in glob.glob(g+'/realm*') if glob.glob(r+'/events.tsv.gz')]
    with Pool(5) as p: Z=[z for z in p.map(one,rs) if z]
    O=[(z[0],)+o for z in Z for o in z[1]]
    print(len(Z),'场 灾祸',len(O),'有非坦挨到',sum(bool(o[3]) for o in O),'单人>=8k',sum(any(x>=8000 for x in o[3].values()) for o in O),'走>=6码',sum(o[2]>=6 for o in O),'其中有非坦挨到',sum(o[2]>=6 and bool(o[3]) for o in O))
    for o in O:
        if o[4] or any(x>=8000 for x in o[3].values()): print(o)
