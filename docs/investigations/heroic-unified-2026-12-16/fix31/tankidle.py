# 坦克站着不动(>=3 秒,移动<1 码)、战斗中、身边 6 码内没有战斗中的怪、但 6-25 码有 -> 一段。参数=批次目录
import glob,gzip,re,sys,math,collections
from concurrent.futures import ProcessPoolExecutor
def j(r):
    m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read()); d=m[1] if m else '?'
    P={};U={};tank=None;out=[];cur=[];last=None;q0=None;dmg=collections.Counter()
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        s=int(c[0])//1000
        if s!=last and last is not None and tank and tank in P:
            q=P[tank]; near=sorted((math.dist(q,u[0]),u[1]) for u in U.values() if u[2] and last-u[3]<=2)
            ok=comb and near and near[0][0]>6.5 and near[0][0]<25 and q0 and math.dist(q,q0)<1
            if ok: cur.append((last,near))
            else:
                if len(cur)>=3: out.append((cur[0][0],len(cur),[(round(a),e) for a,e in cur[0][1][:4]]))
                cur=[]
            q0=q
        last=s
        if c[7].startswith('pos:'): P[c[2]]=[float(x) for x in c[7][4:].split(',')[:3]]
        elif c[7].startswith('unit:'):
            m=re.search(r'pos=(\S+) .*?alive=(\w+) combat=(\w+)',c[7])
            if m: U[c[2]]=([float(x) for x in m[1].split(',')],c[5],m[2]=='true' and m[3]=='true',s)
        elif c[7].startswith('resource:') and 'power_type=0' in c[7]:
            h=int(re.search(r'hp=\d+/(\d+)',c[7])[1])
            if h>25000: tank=c[2]; comb='in_combat=true' in c[7] and 'alive=true' in c[7]
    return d,'/'.join(r.rstrip('/').split('/')[-2:]),out
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    A=collections.defaultdict(lambda:[0,0,0,0]);E=collections.Counter();big=[]
    with ProcessPoolExecutor(6) as p:
        for d,n,o in p.map(j,rs):
            a=A[d];a[0]+=1
            for t,k,w in o:
                a[1]+=1;a[2]+=k
                if len(w)>1: a[3]+=1;E[d,w[0][1]]+=k;big.append((k,d,n,t,w))
    print('副本 场 段 秒 其中多只怪的段')
    for d,a in sorted(A.items()): print(d,*a)
    print('多只怪时最近那只：',E.most_common(25))
    for b in sorted(big,reverse=True)[:30]: print(*b)
