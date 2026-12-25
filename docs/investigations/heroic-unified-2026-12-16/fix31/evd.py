# 每场：连续 >=6 秒对同一只怪的法术全是 miss=6(闪避)、同时它仍在打队员的段。用法 evd.py <批次>...
import glob,gzip,re,sys,collections,json
from concurrent.futures import ProcessPoolExecutor
def j(r):
    M=collections.defaultdict(list);H=collections.defaultdict(list);E={};P={}
    try:
        for l in gzip.open(r+'events.tsv.gz','rt',errors='replace'):
            if 'miss=' not in l and '\tdamage\t' not in l and 'unit:pos' not in l: continue
            f=l.rstrip('\n').split('\t')
            if len(f)<8: continue
            t=int(f[0])/1000
            if f[1]=='spell':
                m=re.search(r'miss=(\d+)',f[7])
                if m and f[3]!='0' and f[2]!=f[3]: M[f[3]].append((t,m[1]=='6'))
            elif f[1]=='damage' and f[4]=='0': H[f[2]].append(t)
            elif f[1]=='state' and f[7].startswith('unit:'): E[f[2]]=f[5];P[f[2]]=f[7][9:36]
    except (OSError,EOFError): return []
    o=[]
    for g,v in M.items():
        s=None
        for t,e in v+[(1e9,False)]:
            if e: s=s or t;last=t
            elif s:
                h=sum(s<=x<=last for x in H[g])
                if last-s>=6 and h>=2: o.append((r.split('/')[-3]+'/'+r.split('/')[-2],E.get(g),g,round(s),round(last-s),'它打中',h,P.get(g)))
                s=None
    return o
if __name__=='__main__':
    rs=sorted({r for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz')})
    with ProcessPoolExecutor(8) as p: z=[x for q in p.map(j,rs) for x in q]
    print(len(rs),'场',len(z),'段');[print(*x) for x in sorted(z,key=lambda x:-x[4])[:40]]
