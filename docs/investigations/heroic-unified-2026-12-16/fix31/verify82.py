# 第 82 轮判据：`pack not pulled` 拦了谁、连续拦多久（日志无时间戳，按同目标连续条数，战斗 tick 约 0.25 秒）；盗贼每分钟输出
import sys,glob,gzip,re,collections
from concurrent.futures import ProcessPoolExecutor
def job(d):
    sc=re.search(r'heroic-(\w+?)5?-run',open(d+'/request.json').read())[1]
    T=collections.Counter();run=0;best=0;last=None;n=0;ends=[]
    for l in gzip.open(d+'/Playerbots.txt.gz','rt',errors='replace'):
        n+=1
        if 'pack not pulled' in l:
            x=re.search(r'bot=(\w+).*target=(.*?) refused',l);T[x[2]]+=1
            if last and n-last<600: run+=1
            else:
                if run: ends.append(run)
                run=1
            last=n
    if run: ends.append(run)
    g={}
    for r in glob.glob(d+'/rosters/*slot-*.tsv'):
        kv=dict(l.rstrip('\n').split('\t',1) for l in open(r) if '\t' in l);g[re.search(r'Low: (\d+)',kv['guid'])[1]]=kv['spec'].split('_')[0]
    rg=next((k for k,v in g.items() if v=='rogue'),None);dmg=0;S=set();end=0
    for l in gzip.open(d+'/events.tsv.gz','rt',errors='replace'):
        c=l.split('\t',7)
        if len(c)>6 and c[1]=='damage' and c[2]==rg: dmg+=int(c[6] or 0);S.add(int(c[0])//1000)
    return '/'.join(d.split('/')[-2:]),sc,dict(T),sorted(ends)[-4:],len(S),round(dmg/max(1,len(S)))
if __name__=='__main__':
    ds=sorted(r.rstrip('/') for b in sys.argv[1:] for r in glob.glob(b+'/realm*/') if glob.glob(r+'events.tsv.gz'))
    with ProcessPoolExecutor(6) as p: R=list(p.map(job,ds))
    A=collections.defaultdict(list)
    for r in R:
        A[r[1]].append(r)
        if r[2]: print(*r[:4])
    for k,v in A.items(): print(k,len(v),'场，盗贼出伤秒数均值',round(sum(x[4] for x in v)/len(v)),'每出伤秒',round(sum(x[5] for x in v)/len(v)))
