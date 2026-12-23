# 法庭法师每场总伤害按法术拆分 + 逐场总量
import sys,gzip,re,glob,collections,statistics as st
from concurrent.futures import ProcessPoolExecutor
def job(d):
    if 'heroic-hos' not in open(d+'/request.json').read(): return
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    life={};ds=[]
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.rstrip('\n').split('\t')
        if len(c)<8 or not c[0].isdigit(): continue
        if c[5] in('27983','27984','27985') and c[7].startswith('unit:') and 'combat=true' in c[7]: life[c[2]]=c[5]
        if c[1]=='damage' and c[2] in g and c[3] in life: ds.append((g[c[2]],c[4],int(c[6]),life[c[3]]))
    M=collections.Counter();E=collections.Counter();T=collections.Counter()
    for w,s,v,e in ds:
        T[w]+=v
        if w=='mage': M[s]+=v;E[e]+=v
    return d[-14:],T,M,E
if __name__=='__main__':
    R=[]
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(job,[l.strip() for l in open(sys.argv[1])]):
            if r and r[1]: R.append(r)
    n=len(R);m=[r[1]['mage']/1000 for r in R];p=[sum(r[1].values())/1000 for r in R]
    print(n,'mage mean',round(st.mean(m)),'sd',round(st.stdev(m)),sorted(map(round,m)),'party',round(st.mean(p)),'sd',round(st.stdev(p)))
    A=collections.Counter();E=collections.Counter()
    for r in R: A+=r[2];E+=r[3]
    print({k:round(v/n/1000,1) for k,v in A.most_common(9)},{k:round(v/n/1000) for k,v in E.items()})
