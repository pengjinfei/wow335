import glob,gzip,re,sys,collections,math,bisect
from concurrent.futures import ProcessPoolExecutor
def j(r):
    try:
        if 'heroic-pos-run' not in open(r+'request.json').read(): return []
    except OSError: return []
    P=collections.defaultdict(list);A=collections.defaultdict(dict);D=[]
    for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
        f=l.rstrip('\n').split('\t')
        if len(f)<8: continue
        t=int(f[0])/1000;s=f[7]
        if s.startswith('pos:') and s[4]!='=': P[f[2]].append((t,)+tuple(map(float,s[4:].split()[0].split(',')[:2])))
        elif s.startswith('aoe:') and f[4]=='69628':
            m=re.search(r'id=(\d+) pos=([-\d.]+),([-\d.]+)',s);a=A[m[1]];a.setdefault('p',(float(m[2]),float(m[3])));a.setdefault('a',t);a['b']=t
        elif f[1]=='damage' and f[4]=='69628': D.append((t,f[3]))
    o=[]
    for t,v in D:
        q=P[v];i=bisect.bisect(q,(t,))
        if i==0 or i>=len(q) or q[i][0]-q[i-1][0]>1.6: continue
        if math.dist(q[i-1][1:],q[i][1:])>0.3: continue   # 只取站着不动的
        x=q[i][1:];d=min((math.dist(a['p'],x) for a in A.values() if a['a']-2<=t<=a['b']+2),default=99);o.append(d)
    return o
if __name__=='__main__':
    rs=sorted({r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')})
    with ProcessPoolExecutor(8) as p: o=sorted(x for z in p.map(j,rs) for x in z)
    c=collections.Counter(int(x) for x in o);print(len(o),'次静止受伤 离最近冰片中心（码→次数）',sorted(c.items()))
