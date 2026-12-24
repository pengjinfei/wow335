# 闷棍“原地等”(stage/hold) 的次数、同时领队在等盗贼归队的行数
import glob,gzip,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
def j(r):
    m=re.search(r'heroic-(\w+)-run',open(r+'request.json').read()); cur=None;c=0;out=[];w=0;p=None
    for l in gzip.open(r+'Playerbots.txt.gz','rt',errors='replace'):
        m2=re.match(r'trash cc sap: (\w+) (\w+) on (.*?) \((\d+)\)',l)
        if m2:
            k=(m2[3],m2[4])
            if k!=cur:
                if cur: out.append((c,w,p,cur[0]))
                cur=k;c=w=0
            c+=m2[2]=='hold'; p=m2[2]
        elif cur and 'waiting: ' in l and 'cnfive' in l and 'hold point' in l: w+=1
    if cur: out.append((c,w,p,cur[0]))
    return m[1],'/'.join(r.rstrip('/').split('/')[-2:]),out
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'Playerbots.txt.gz')]
    A=[]
    with ProcessPoolExecutor(6) as p:
        for d,n,o in p.map(j,rs): A+=[(x[1],x[0],x[2],x[3],d,n) for x in o]
    print('场',len(rs),'闷棍目标',len(A),'其中领队等盗贼归队',sum(1 for a in A if a[0]))
    print('按 hold 行数:',collections.Counter(min(a[1]//10*10,100) for a in A))
    print('最后一步:',collections.Counter(a[2] for a in A))
    for a in sorted(A,key=lambda a:(-a[0],-a[1]))[:14]: print('等归队行',a[0],'hold行',a[1],*a[2:])
