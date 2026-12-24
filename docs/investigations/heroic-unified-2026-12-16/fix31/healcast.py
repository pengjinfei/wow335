# 全副本：治疗给别人读条期间，自己处于危险(有效血<=45%且目标>=75%)的次数；及其后 3 秒内治疗死亡
import gzip,glob,re,collections
from concurrent.futures import ProcessPoolExecutor
D='/Users/nowcoder/IdeaProjects/github/wow335-data/investigations/heroic-unified-2026-12-16/'
CAST={48071,48063,48072,53007}
def one(d):
    hp={};pr=None;out=[];dead=[];mark={}
    try:
        for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
            p=l.rstrip('\n').split('\t')
            if len(p)<8 or not p[0].isdigit(): continue
            t=int(p[0])
            if p[7].startswith('resource:hp='):
                m=re.match(r'resource:hp=(\d+)/(\d+)',p[7]); hp[p[2]]=100*int(m[1])/max(1,int(m[2]))
            elif p[1]=='spell' and p[4]=='48071' and p[2]!=p[3]:
                m=re.search(r'cast_ms=(\d+)',p[7]); c=int(m[1]) if m else 0
                if c>500: out.append((t,p[2],hp.get(p[2],100),hp.get(p[3],100),mark.get(p[2],0)>t))
            elif p[4]=='67882' and 'aura:on' in p[7]:
                m=re.search(r'left=(\d+)',p[7]); mark[p[2]]=t+int(m[1])
            elif p[1]=='death': dead.append((t,p[2]))
    except Exception: return None
    bad=[x for x in out if (x[2]/3 if x[4] and x[2]<95 else x[2])<=45 and x[3]>=75]
    return d[len(D):],len(out),[(x[0]//1000,round(x[2]),round(x[3]),x[4],any(q==x[1] and 0<=s-x[0]<=3000 for s,q in dead)) for x in bad]
if __name__=='__main__':
    ds=[d for d in glob.glob(D+'*full7*/realm*')+glob.glob(D+'*pass7*/realm*')]
    with ProcessPoolExecutor(10) as ex: R=[r for r in ex.map(one,ds,chunksize=2) if r]
    print(len(R),'场；快速治疗给别人',sum(r[1] for r in R),'次；其中自己危险而对方>=75%:',sum(len(r[2]) for r in R),'；3秒内治疗死亡',sum(x[4] for r in R for x in r[2]))
    for r in R:
        for x in r[2]:
            if x[4]: print(r[0],x)
