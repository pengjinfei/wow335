# 冠军试炼所有场次的死亡：按阶段（最近一次受击法术）归类；并列第三条死亡的受击来源
import gzip,glob,collections
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
def one(d):
    try:
        toc=False;hit=collections.defaultdict(list);out=[]
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            if '\tdamage\t' in l:
                p=l.split('\t')
                if p[3].isdigit() and int(p[3])>=1000: hit[p[3]].append((int(p[0]),p[5],p[4],int(float(p[6] or 0)))); hit[p[3]]=hit[p[3]][-12:]
                if p[5]=='35451' or p[4]=='35451': toc=True
            elif '\tdeath\t' in l:
                p=l.split('\t')
                if p[1]=='death' and p[2].isdigit() and int(p[2])>=1000:
                    t=int(p[0]); h=[x for x in hit[p[2]] if t-x[0]<=3000]
                    out.append((t//1000,p[2][-1],' '.join('%s/%s:%d@-%.1f'%(x[1],x[2],x[3],(t-x[0])/1000) for x in h)))
        return (d[len(D):],out) if toc else None
    except Exception: return None
if __name__=='__main__':
    ds=glob.glob(D+'*/realm*')
    with ProcessPoolExecutor(10) as ex: R=[r for r in ex.map(one,ds,chunksize=4) if r]
    print(len(R),'场；有死亡',sum(bool(r[1]) for r in R))
    for r in sorted(R):
        for x in r[1]: print(r[0],x[0],'秒 尾号',x[1],x[2][:230])
