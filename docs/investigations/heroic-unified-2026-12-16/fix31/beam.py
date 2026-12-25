# 噬魂者光束：每次哀嚎之魂读条，被点名者何时起步、读条开始时是否正在施法、吃了几跳、死没死。用法 beam.py <批次>...
import glob,gzip,re,sys,collections,math
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try:
        if 'heroic-fos-run' not in open(r+'request.json').read(): return None
    except OSError: return None
    P=collections.defaultdict(dict);C=[];D=[];K=[];B=[];W={};prev=False
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        t=int(f[0])/1000;s=f[7]
        if f[1]=='state':
            if s.startswith('pos:') and s[4]!='=': P[f[2]][int(t)]=tuple(map(float,s[4:].split()[0].split(',')[:2]))
            elif f[5]=='36502' and s.startswith('unit:'):
                c='casting=68899' in s or 'casting=68912' in s
                if c and not prev: B.append(t)
                prev=c;m=re.search(r'pos=([-\d.]+),([-\d.]+)',s);W[int(t)]=(float(m[1]),float(m[2]))
            elif s.startswith('aura:on') and f[4] in('68939','70735'): pass
        elif f[1]=='spell' and 'cast_ms=' in s: C.append((t,f[2],int(re.search(r'cast_ms=(\d+)',s)[1])/1000))
        elif f[1]=='damage' and f[4] in('70324','68873'): D.append((t,f[3],int(f[6])))
        elif f[1]=='death': K.append((t,f[2]))
    o=[]
    for b in B:
        h=collections.Counter();g=collections.Counter()
        for t,v,a in D:
            if b<=t<=b+20: h[v]+=1;g[v]+=a
        for v,n in h.most_common():
            busy=[round(t-b,1) for t,c,ms in C if c==v and ms>0.5 and t<b+4 and t+0>b-3 and t-0<b+4]
            dd=[round(math.dist(P[v][int(b)+i],W[int(b)+i]),0) if int(b)+i in P[v] and int(b)+i in W else None for i in range(0,6)]
            o.append(('/'.join(r.split('/')[-3:-1]),round(b),v,n,g[v],'死' if any(v==k and b<=t<=b+20 for t,k in K) else '',dd,busy))
        if not h: o.append(('/'.join(r.split('/')[-3:-1]),round(b),'-',0,0,'',[],[]))
    return o
if __name__=='__main__':
    rs=[r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')]
    with ProcessPoolExecutor(8) as p: z=[x for x in p.map(j,rs) if x is not None]
    o=[x for y in z for x in y];n=len({(x[0],x[1]) for x in o})
    print(len(z),'场',n,'次光束 命中人次',sum(x[3]>0 for x in o),'死',sum(x[5]=='死' for x in o),'3跳以上',sum(x[3]>=3 for x in o))
    for x in sorted(o,key=lambda x:-x[4])[:16]: print(x)
