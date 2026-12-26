# 抢走前 2.5 秒里抢怪者打在这只怪身上的法术（仇恨贡献最大的）
import glob,gzip,re,sys,collections
from multiprocessing import Pool
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from sdbc import load
S=load()
def one(r):
    T=collections.Counter();U=collections.defaultdict(list);D=collections.defaultdict(list)
    for l in gzip.open(r+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        t=int(c[0])/1000
        if len(c[2])==4 and c[1]=='spell' and c[4] in('48827','48952','53595'): T[c[2]]+=1
        if len(c[2])==4 and len(c[3])!=4 and c[1] in('spell','damage'): D[(c[2],c[3])].append((t,c[4],c[1],int(c[6]) if c[1]=='damage' and c[6].isdigit() else 0))
        elif c[7].startswith('unit:') and 'combat=true' in c[7]:
            m=re.search(r't1=(\d+):(\d+)(?: t2=(\d+):(\d+))?',c[7]); h=re.search(r'hp=(\d+)/(\d+)',c[7])
            if m and m[3]: U[c[2]].append((t,c[3],m[1],int(m[2]),m[3],int(m[4]),int(h[1]),int(h[2])))
    if not T: return []
    tk=T.most_common(1)[0][0]; out=[]
    for g,q in U.items():
        for a,b in zip(q,q[1:]):
            if a[1]==tk and len(b[1])==4 and b[1]!=tk and b[2]==b[1] and b[0]-a[0]<2.5 and b[7]>=40000 and b[4]==tk:
                w=[x for x in D[(b[1],g)] if a[0]-1.5<=x[0]<=b[0]]; s=collections.Counter()
                for x in w: s[x[1]]+=x[3] or 1
                ta=b[5]; mine=[a[3] if a[2]==b[1] else a[5] if a[4]==b[1] else 0][0]
                out.append((s.most_common(1)[0][0] if s else '-',ta>=1000,mine/max(1,a[3] if a[2]==tk else a[5]),b[3]-mine,b[6]/b[7]))
    return out
if __name__=='__main__':
    rs=[r for g in sys.argv[1:] for r in sorted(glob.glob(g+'/realm*'))]
    with Pool(5) as p: Z=[o for q in p.map(one,rs) for o in q]
    C=collections.Counter; print(len(Z),'坦克仇恨≥1000:',sum(o[1] for o in Z))
    print([(k,S[int(k)]['name'] if k.isdigit() and int(k) in S else k,v) for k,v in C(o[0] for o in Z if o[1]).most_common(16)])
    y=[o for o in Z if o[1]]; print('抢前比值',sorted(C(min(int(o[2]*5)/5,1.6) for o in y).items())); print('怪剩血',sorted(C(int(o[4]*5)/5 for o in y).items()))
